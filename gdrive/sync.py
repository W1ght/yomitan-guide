"""Mirror the latest GitHub release files listed in plan.txt to the shared Google Drive folder.

Usage: python gdrive/sync.py [--remote "gdrive:W1ght Yomitan Dictionaries"] [--rclone rclone]

Needs `gh` (logged in) and an rclone remote with drive.file scope. rclone copyto skips files
whose size/hash already match, so only changed dictionaries are uploaded; for versioned file
names (pattern with *), older versions in the same Drive folder are removed.
"""
import argparse
import fnmatch
import json
import os
import subprocess
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument("--remote", default="gdrive:W1ght Yomitan Dictionaries")
ap.add_argument("--rclone", default="rclone")
a = ap.parse_args()


def run(*cmd, capture=False, tries=4):
    for i in range(tries):
        try:
            r = subprocess.run(cmd, check=True, text=True, encoding="utf-8", capture_output=capture)
            return r.stdout if capture else None
        except subprocess.CalledProcessError:
            if i == tries - 1:
                raise
            time.sleep(10 * (i + 1))  # network hiccups (TLS timeouts, EOF) are common


tmp = tempfile.mkdtemp(prefix="gdsync-")
run(a.rclone, "copyto", os.path.join(HERE, "README.txt"), f"{a.remote}/README.txt")
for line in open(os.path.join(HERE, "plan.txt"), encoding="utf-8"):
    line = line.strip()
    if not line or line.startswith("#"):
        continue
    folder, repo, pattern = line.split("|")
    dest = os.path.join(tmp, repo.replace("/", "_"))
    os.makedirs(dest, exist_ok=True)
    run("gh", "release", "download", "-R", repo, "-p", pattern, "-D", dest, "--clobber")
    names = [n for n in os.listdir(dest) if fnmatch.fnmatch(n, pattern)]
    for n in names:
        run(a.rclone, "copyto", os.path.join(dest, n), f"{a.remote}/{folder}/{n}")
        print("ok", folder, n)
    if "*" in pattern:
        listed = json.loads(run(a.rclone, "lsjson", f"{a.remote}/{folder}", capture=True) or "[]")
        for o in listed:
            if fnmatch.fnmatch(o["Name"], pattern) and o["Name"] not in names:
                run(a.rclone, "deletefile", f"{a.remote}/{folder}/{o['Name']}")
                print("removed old", folder, o["Name"])
