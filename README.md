# Yomitan 词典指南

> 这份指南整理常见 Yomitan 词典的来源、适用场景和推荐组合，「获取」一栏尽量直接链到词典文件。部分商业词典只作为来源线索记录，请在拥有正版内容的前提下使用。

主要整理自 [MarvNC](https://github.com/MarvNC/yomitan-dictionaries)、[Shoui](https://learnjapanese.moe/resources/#dictionaries)、[Kuuuube](https://github.com/Kuuuube/yomitan-dictionaries)、[Wiktionary to Yomitan](https://github.com/yomidevs/wiktionary-to-yomitan) 和 [FreeMdict](https://forum.freemdict.com)。Yomitan 的安装和用法见[官方文档](https://yomitan.wiki/)。

**一次下载全部**：本指南作者转换和修订的词典（英语释义、搭配、近义词、语法、词频分级、英和，以及日语文法）都放在 [Google Drive 合集](https://drive.google.com/drive/folders/1ucvvalYgDn5AegyNVA6SxmdQCInIAYF9)，按用途分好文件夹，整个文件夹可以一键打包下载。每本 zip 里都带 GitHub 更新地址，导入后在 Yomitan 词典列表里点「Check for updates」（Fushi：检查更新）就能直接从 GitHub 拿到新版，不用再回网盘找。

---

## 日语词典

**本指南的物書堂日语版**：[monokakido-yomitan](https://github.com/W1ght/monokakido-yomitan) 从物書堂 App 版数据重新转出 11 本：新明解 8、岩波 8、新選 10、現代新国語 7、精選版 日本国語大辞典、角川類語新辞典、研究社 日本語コロケーション辞典、クラウン日中辞典，以及日本語文法辞典（基本編 / 上級編）和日本語文型辞典（英語版）三本日英语法书。查词形式取自物書堂自己的搜索索引（假名、各种汉字写法、惯用句都能查到），带活用规则（「歩いた」「勉強させられた」还原到辞书形），保留原版排版和振假名，支持检查更新。在 [Releases](https://github.com/W1ght/monokakido-yomitan/releases/latest) 下载。

**另一份日语合集**：[Fushi 日语词典合集（Google Drive）](https://drive.google.com/drive/folders/1gSWXNXX51SkRujbBm0yzFEyFL9LdMbdE)。其中大辞泉 第二版（带插图）、小学館日中辞典 第三版（可检查更新）、研究社 日本語口語表現辞典 第二版、日本国語大辞典 第二版全本（约 900 MB），排版和收录都比其他流传版本完整，推荐用这份；大辞林 第四版、三省堂国語辞典 第八版与常见社区版相同。

### 推荐组合（中文母语者）

在 MarvNC 最小推荐的基础上，把双语部分换成中文释义优先。MarvNC 打包好的 [Starter Pack](https://drive.google.com/drive/folders/16frMMOiqCtO-1cscRdjxuO5gUn_GmqVe)（18 本，文件名带序号，按顺序导入即可；双语部分是日英），条件允许的话他建议全部都装。

| 用途 | 词典 |
|---|---|
| 中文释义 | Jitendex 中文版、wty-ja-zh（见下方「JP-ZH / 日中」） |
| 英文释义（兜底） | Jitendex、研究社 新和英大辞典；中文版是机器翻译后校订的，拿不准时对照英文原版 |
| 专名 | JMnedict |
| 语法 | dojg-consolidated-v1_01 |
| 词频 | JPDB v2.2 Kana Display Only、Jiten Freq、CC100、BCCWJ |
| 单语 | 小学館 例解学習国語辞典 第十二版、大辞泉 第二版、実用日本語表現辞典、PixivLight；中文母语者有汉字基础，可以较早开始看国语辞典 |
| 辨析 | 使い方の分かる 類語例解辞典、漢検漢字辞典 第二版 |
| 汉字 | KANJIDIC English、JPDB Kanji |
| 声调 | NHK 2016 |

### JP-ZH / 日中

| 词典 | 说明 | 获取 |
|---|---|---|
| Jitendex 中文版 | Jitendex 的非官方简体中文版，约 21 万个词条，覆盖与 Jitendex 相同；中文释义由模型翻译、再经模型校订，没有全部人工核验，个别释义需对照英文原版 | <https://github.com/greyindex/jitendex-yomitan-zh/releases/latest> |
| wty-ja-zh | 中文维基词典的日语词条，开源，体量小、覆盖有限，适合作补充 | <https://yomidevs.github.io/wiktionary-to-yomitan/download/>（源语言 Japanese、目标语言 Chinese） |
| 日汉词典（未完成） | Shoui 库里的日→中词典，作者标注未完成，收词不全 | [Shoui](https://drive.google.com/file/d/1Y6A09_V9k1jbGE0TbTyYScUnzeCYIykW/view) |
| [小学館 中日・日中辞典 第3版](https://www.monokakido.jp/ja/dictionaries/cj3/index.html) | 本格日中・中日辞典，正版仅在物书堂；日→中方向见 [Fushi 日语词典合集](https://drive.google.com/drive/folders/1gSWXNXX51SkRujbBm0yzFEyFL9LdMbdE)（`小学館日中辞典 第三版`），中→日方向是社区转换版（`[ZH-JA] 小学館中日辞典 第3版`） | [Monokakido](https://www.monokakido.jp/ja/dictionaries/cj3/index.html) / [MarvNC](https://drive.google.com/file/d/1tDR41hISXA3xQktN1hyONchESc0GXc3_/view) |
| [クラウン日中辞典](https://www.monokakido.jp/ja/dictionaries/crowncn/index.html) | 三省堂的学习型日中辞典，约 3.3 万项，例句都有中文翻译和拼音 | [本指南物書堂版](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/crown-ja-zh.zip) |
| 日汉 MDX 词典 | FreeMdict 论坛有大量日汉、日汉双解 MDX 词典，Yomitan 不能直接导入，可在支持 MDX 的查词工具里用 | <https://forum.freemdict.com> |

### JP-EN / 日英

| 词典 | 说明 | 获取 |
|---|---|---|
| Jitendex | 推荐首选 JP-EN。基于 JMdict 与其他开放数据，格式优于普通 JMdict | <https://jitendex.org> |
| JMdict English | 经典 JP-EN；若用 Jitendex，通常不必再装普通 English JMdict | <https://github.com/yomidevs/jmdict-yomitan/releases/latest> |
| JMdict English with examples | 带 Tatoeba 例句版本 | <https://github.com/yomidevs/jmdict-yomitan/releases/latest/download/JMdict_english_with_examples.zip> |
| JMdict English without proper names | 与 JMnedict 同用时可减少专名重复 | <https://github.com/yomidevs/jmdict-yomitan/releases/latest/download/JMdict_english_without_proper_names.zip> |
| JMdict Forms / JMdict Surface Forms | 只包含变体/写法信息，不含释义；Shoui 版名为 `JMdict Surface Forms (NEW 漢字使い参考)` | <https://github.com/yomidevs/jmdict-yomitan/releases/latest/download/JMdict_forms.zip> / [Shoui](https://drive.google.com/file/d/1YGeV7Vc2zLmug7NRfhX0KDgWBMIqsV4g/view) |
| 研究社 新和英大辞典 第5版 | 高质量 JP-EN，社区常推荐 Bint 版与 epistularum 版互补 | [MarvNC](https://drive.google.com/file/d/12ygDc0cd1JazPxD_t86Er8U0bmOrzQvv/view) / [Shoui](https://drive.google.com/file/d/1fZCWwK_H5DJfnpyiDGfRaUhdQzgIDh0H/view) / [FreeMdict](https://forum.freemdict.com) |
| NEW 斎藤和英大辞典 | 大量例句的 JP-EN 词典 | [MarvNC](https://drive.google.com/file/d/12kH_D0beYXSORkYvHDHTz6LmlEFerqCz/view) / [Shoui](https://drive.google.com/file/d/1kNHidqUpxx_veAIp2pZZjW7h2uCtMKnU/view) |
| Babylon Japanese-English | 收录组合词变体较多，格式可能不如 Jitendex | <https://github.com/peldas/yomitan-dicts> |
| Onomatoproject | 日英拟声/拟态词资料 | [MarvNC](https://drive.google.com/file/d/15bI1-H4tnFXaAbi0mz_CE7dYjKRoSkej/view) / [Shoui](https://drive.google.com/file/d/1HSVGisU697vsXUxdaLJ_UP_IRJB8BUJZ/view) |
| プログレッシブ和英中辞典 | JP-EN，Kotobank/MDX/LogoVista 来源转换 | Discord / [FreeMdict](https://forum.freemdict.com) |
| 研究社 新英和中辞典 第6版 | EN-JA | <https://forum.freemdict.com/t/topic/7919> |
| プログレッシブ英和中辞典 第5版 | EN-JA，LogoVista 来源转换 | Discord |
| Apple EN-JA | Apple Dictionary 转换 | Discord / 社区转换 |
| 研究社露和辞典 | 日俄词典 | [Shoui](https://drive.google.com/file/d/1Ly56xU24WfgsVutf1UMFlX3XvgWjwu2f/view) |

### JMdict 多语言 / 专名 / 汉字

| 词典 | 说明 | 获取 |
|---|---|---|
| JMnedict | 日语人名、地名、作品名等专名词典；MarvNC 推荐新版本 | <https://github.com/yomidevs/jmdict-yomitan/releases/latest/download/JMnedict.zip> / [MarvNC](https://drive.google.com/file/d/1YWCJRtYk5N0LOyczYIZ4LYz9QRz96rKy/view) / [Shoui](https://drive.google.com/file/d/1WGr3KO3sCc7ZpPKWe-1hHG9ZcNxXnGed/view) |
| KANJIDIC English | 日语汉字信息 | <https://github.com/yomidevs/jmdict-yomitan/releases/latest/download/KANJIDIC_english.zip> |
| KANJIDIC French / Portuguese / Spanish | 多语言汉字词典 | <https://github.com/yomidevs/jmdict-yomitan/releases/latest> |
| JMdict Dutch / French / German / Hungarian / Russian / Slovenian / Spanish / Swedish | JP 到多语言释义；当前官方 JMdict 多语言列表不含 Portuguese | <https://github.com/yomidevs/jmdict-yomitan/releases/latest> |

### 日日 / 国語 / 专题

| 词典 | 说明 | 获取 |
|---|---|---|
| [小学館 例解学習国語辞典 第十二版](https://www.monokakido.jp/ja/dictionaries/rgko12/index.html) | 小学生・初学者向けの学習国語辞典；MarvNC 也有学習国語旧版 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/rgko12/index.html) / [MarvNC](https://drive.google.com/file/d/1rxwU3y3uV3e_Dfv2m3LpM514tHiyc1dx/view) / [Shoui](https://drive.google.com/file/d/1_dppeXueEkE4A7ugqQMkfF2KzmgbTvNW/view)（第十一版） |
| [大辞泉](https://www.monokakido.jp/ja/dictionaries/daijisen2/index.html) | 中型国語辞典。物书堂版约 30.3 万项，另含大辞泉プラス与アクセント音声；社区版需区分第二版、デジタル大辞泉及是否含 pitch / 類語 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/daijisen2/index.html) / [MarvNC](https://drive.google.com/file/d/1LvuE1SDJSW_biPVnezbxpF2BTt7Vi-sD/view) |
| デジタル大辞泉 | 小学館大辞泉的数字版国語辞典；与物书堂“大辞泉”及社区“大辞泉 第二版”转换版需区分 | Shoui（[有图版](https://drive.google.com/file/d/1Mmr7IIy9CWv9YlCezrOE7JK-7PBV_CyI/view)、[无图版](https://drive.google.com/file/d/1UW4Ba-r50K7WMt2D6SAwBDy7UCDmJyQD/view)） / [uchagikun](https://drive.google.com/file/d/1aABiDbB70Rb_cx80xDYnjGohgj_YLsPe/view)（无图版） |
| [大辞林 第三/四版](https://www.monokakido.jp/ja/dictionaries/daijirin2/index.html) | 中型国語辞典。第四版书籍约 25.1 万项，物书堂“大辞林 4.0”约 26.96 万项 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/daijirin2/index.html) / [MarvNC](https://drive.google.com/file/d/13C1OX9ZvdJieFm9KT8xDRbbgWK29U4oT/view)（第四版） / Shoui（[第四版](https://drive.google.com/file/d/12t4MxKOVa79m5Q2RNwDYY-ZUzfG-b69A/view)、[第三版](https://drive.google.com/file/d/1Mds3bW-vIpInkmGgdjGrgqPmorlsoU-k/view)） |
| 広辞苑 第六/七版 | 中型国語辞典。百科项与古语覆盖强，适合查现代语、古典语和百科性词条 | [MarvNC](https://drive.google.com/file/d/12doiUHzMSJsTfmriHwNCzEGyLVd9d3EV/view)（第七版） / Shoui（[第七版](https://drive.google.com/file/d/1I_sp-HgXWr7eCP1D0yTLSE4JXULc7WI4/view)、[第六版](https://drive.google.com/file/d/1m4NmL7F02nKG-FBTDrevJ7meeMjkcOVF/view)） |
| [新選国語辞典 第十版](https://www.monokakido.jp/ja/dictionaries/ssko10/index.html) | 小型国語辞典。面向中学生到社会人，适合基础查词和学习过渡 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/ssko10/index.html) / [Shoui](https://drive.google.com/file/d/1e2eN8HhWedlvY1aCtQtPIWnr91G5DS09/view) / [MarvNC](https://drive.google.com/file/d/14ZQpPVymuNe511_QhGNLub15akbSjf2a/view) / [本指南物書堂版](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/shinsen-kokugo-10.zip) |
| [岩波 国語辞典 第八版](https://www.monokakido.jp/ja/dictionaries/ik8/index.html) | 小型国語辞典。重视现代日语的规范性和语义说明 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/ik8/index.html) / Shoui（[第八版](https://drive.google.com/file/d/1A7ZH_TSypg21IZuas0cxkOgrs-47EYbF/view)、[第六版](https://drive.google.com/file/d/1rq5zavHRk9H10sh3nUBqx5aiCiP9j2IT/view)） / [MarvNC](https://drive.google.com/file/d/12ue3lWEJIqozA0BsQuOieffoh2eSzjNt/view) / [本指南物書堂版](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/iwanami-kokugo-8.zip) |
| [三省堂国語辞典 第七/八版](https://www.monokakido.jp/ja/dictionaries/sankoku8/index.html) | 小型国語辞典。第八版约 8.4 万项，新语、现代用法和アクセント标示较强 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/sankoku8/index.html) / [MarvNC](https://drive.google.com/file/d/13A5Es8kjAV6FvDx8zu4Nz5cAZgHn604c/view)（第八版） / Shoui（[第八版](https://drive.google.com/file/d/169tv6bKqqGuv8Y5Wj9f8SpP3IGxYZUKD/view)、[第七版](https://drive.google.com/file/d/1MyW05c24EeWmJfJzp_HPwVs3p_zepK9r/view)） |
| [新明解国語辞典 第五/七/八版](https://www.monokakido.jp/ja/dictionaries/smk8/index.html) | 小型国語辞典。第八版约 7.9 万项，语释风格鲜明，全部见出带アクセント；部分社区版本含声调 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/smk8/index.html) / [MarvNC](https://drive.google.com/file/d/12cCED4Rczh17nKkRO9NeKD-UKmi3VHK6/view)（第八版） / Shoui（[第八版](https://drive.google.com/file/d/1M9qlt0hKVwyiyM7rqRPfi3nB_HTj2dOO/view)、[第七版](https://drive.google.com/file/d/1FDBTlX46gWrPSdi-esJtrBjzzC1M8cCC/view)、[第五版](https://drive.google.com/file/d/1yPaJU_w5Ea6IpM96eYbWOxPllEa--glG/view)） / [本指南物書堂版](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/shinmeikai-8.zip) |
| [明鏡国語辞典 第二/三版](https://www.monokakido.jp/ja/dictionaries/mk3/index.html) | 小型国語辞典。第三版约 7.3 万项，重视误用、用法、语感和言い換え | [Monokakido](https://www.monokakido.jp/ja/dictionaries/mk3/index.html) / [MarvNC](https://drive.google.com/file/d/1nBCMiDlIHgU0UK8pedHvdlrvR1LG9SY1/view)（第三版） / [Caoimhe](https://drive.proton.me/urls/GH0GV6DMEC#RP55zc2DL8vD) / Shoui（[第三版](https://drive.google.com/file/d/1eCG-VLK6Vuh7L9CF-LsId7mHd9zMHi9z/view)、[第二版](https://drive.google.com/file/d/1touXH6uNsq41bYGU1xnB_lTFfrynerBU/view)） / [uchagikun](https://drive.google.com/file/d/1Al4sCNxp5-SP-vfZH6ChUkxMfteHxD0I/view)（第二版） |
| [旺文社国語辞典 第十一/十二版](https://www.monokakido.jp/ja/dictionaries/oko12/index.html) | 小型国語辞典。第十二版约 8.5 万项，用例、汉字项、古语・和歌・俳句等学习资料较充实 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/oko12/index.html) / [MarvNC](https://drive.google.com/file/d/1t2GoE9Xy8W7nzAuI2oRf-lzB6OFvBRGv/view)（第十二版） / [Caoimhe](https://drive.proton.me/urls/GH0GV6DMEC#RP55zc2DL8vD) / [Shoui](https://drive.google.com/file/d/1x-lQ5lSVcyH_Nnh_NZyRVpkINg2Ez-PB/view)（第十一版） |
| [精選版 日本国語大辞典](https://www.monokakido.jp/ja/dictionaries/nds/index.html) | 大型国語辞典。约 30 万项、约 30 万用例，重视文献实例和语史 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/nds/index.html) / [MarvNC](https://drive.google.com/file/d/12d4nzMQ4pIEFpU3mFuCovej-T6m8m1do/view) / [FreeMdict](https://forum.freemdict.com) / Shoui（[精選版](https://drive.google.com/file/d/1rGlPAy1p-lT-nmTNUuFL1qWy0QlNU5r_/view)、[第二版](https://drive.google.com/file/d/1LL971HvaLvnjSyfVGsUKAo1LCEUcyfaU/view)） / [本指南物書堂版](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/nihon-kokugo-daijiten-seisen.zip) |
| 実用日本語表現辞典 | 网络用语、新词、惯用表达，强烈推荐 | [MarvNC](https://drive.google.com/file/d/13BH7EG-8iuUfbRwS6M6L9fV7uDykgMsL/view) / Shoui（[标准版](https://drive.google.com/file/d/1vsko6-vDDMDC2zp_BD0o99SHc0WoOR5U/view)、[Extended](https://drive.google.com/file/d/1Szy4XWC6KEa2w7rVyjuJqxXuOfEnsjpr/view)） |
| Pixiv / PixivLight | 同人、网络流行语、百科词条；PixivLight 更轻 | <https://github.com/MarvNC/pixiv-yomitan/releases> / [MarvNC](https://drive.google.com/file/d/19a6ito4wBVeSzsjHhrcLkVhxNG-T545_/view)（PixivLight） / Shoui（[Pixiv](https://drive.google.com/file/d/1racVrOpG87gYAztFiKOOaYSe9mldF2oX/view)、[PixivLight](https://drive.google.com/file/d/1JxV-_VWphxapk7DPFgn52H--PYfaMS06/view)） |
| niconico-pixiv Terms | niconico / Pixiv 相关词条 | [MarvNC](https://github.com/MarvNC/yomichan-dictionaries/raw/master/dl/%5BOther%5D%20Nico-Pixiv.zip) |
| JA Wikipedia | 日语维基百科条目词典 | [MarvNC](https://drive.google.com/file/d/14aNH8TeVDIk_EeW1zh4Os8VN7smK4vPd/view) / [uchagikun](https://drive.google.com/file/d/1H2kRSoDW6Y2h0FqVQxwsjSre_zDo-C0H/view) |
| JA Wikipedia Proper Nouns | 日语维基专名 | [MarvNC](https://drive.google.com/file/d/1wutXNjnUsmGWh-CFffOONQG6-UoHqMZs/view) |
| 日本語俗語辞書 / Living Japanese Slang / ネット用語辞典「ネット王子」 | 俗语、口语与网络用语 | MarvNC（[俗語辞書](https://drive.google.com/file/d/13avBBS6xo6lampZsAq7UZO4-_6pV9C6I/view)、[Living Slang](https://drive.google.com/file/d/15Cf_CzA9eQGZ5m2Mn0OxYKbwfym6Gnub/view)、[ネット王子](https://drive.google.com/file/d/1V0LcvwZRZyqzUnI-4l_FYsUECKLmIw_E/view)） / [uchagikun](https://drive.google.com/file/d/1OU5-3A4YD6YsDI5EwZyQudUcG0mSlehU/view)（ネット王子） |
| surasura Onomatopoeia | 拟声/拟态词，含解释与例句 | [MarvNC](https://drive.google.com/file/d/133KUU7ZsXdAX1_Vl1KZxsB_X-6i-8iY8/view) / [Shoui](https://drive.google.com/file/d/1ivhrb9gFlZLUgHxLT6chMOM-Gg3jQGMO/view) |
| OnoMangaStrip | 漫画语境的拟声/拟态词资料 | [uchagikun](https://drive.google.com/file/d/15zZrvZyFvP2bjF0HOG-dC_cBmHuz99Hu/view) |
| 擬音語・擬態語辞典 | 拟声/拟态词专项 | [MarvNC](https://drive.google.com/file/d/1aO04WwJLkykTMlqCjuvS55Bchc-gUQ5W/view) / [uchagikun](https://drive.google.com/file/d/1ZHxSBL0Ft-DN1AEQ2BABxk49hyx54Pr2/view) |
| [旺文社 古語辞典 第十一版](https://www.monokakido.jp/ja/dictionaries/okg11/index.html) / [三省堂 全訳読解古語辞典 第五版](https://www.monokakido.jp/ja/dictionaries/skogo/index.html) / [旺文社 全訳古語辞典 第五版](https://www.monokakido.jp/ja/dictionaries/kogo3/index.html) / Weblio 古語辞典 | 古語辞典。高校古文、入试、授课和全译读解用途 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/index.html) / MarvNC（[全訳読解](https://drive.google.com/file/d/1rHrB21WpeYjAGSrJShk1_d_wYera4i77/view)、[旺文社全訳](https://drive.google.com/file/d/1u-w8mtxWSN3iRf2tuXMq5Xift9q1bzyo/view)、[Weblio](https://drive.google.com/file/d/139ACDxOYfIre_paP_UG8QhPuVgjvpnTG/view)） / [Shoui](https://drive.google.com/file/d/1Y1Q9j5JN5NPonVOG9DYfCvB4PREPQAQQ/view)（Weblio） |
| 故事ことわざの辞典 / 故事・ことわざ・慣用句オンライン | 谚语、典故、惯用句 | MarvNC（[故事ことわざの辞典](https://drive.google.com/file/d/135SOAjh8tjHCPfRzSukU8FSCpuj443TK/view)、[オンライン](https://drive.google.com/file/d/13BcEMvouPRixqiEgnPgUrshxyqvYrXBz/view)） / [uchagikun](https://drive.google.com/file/d/1gKYouAqNmpZvK0TDAMB2NBhDtcwmbyfu/view)（オンライン） / [Shoui](https://drive.google.com/file/d/19yQvcspfBe4flZBmCr8nDOoOkKYPNS4h/view)（オンライン） |
| 新明解四字熟語辞典 / 学研四字熟語辞典 / 漢検四字熟語辞典 / 四字熟語データバンク / 四字熟語の百科事典 / 福島みんなの四字熟語・故事成語 | 四字熟语、故事成语 | MarvNC（[新明解](https://drive.google.com/file/d/12j3w15hTwdMrdLn8Ozhjlix5IhNYIkfq/view)、[学研](https://drive.google.com/file/d/12rPBQKFo0SRiCjPw8YvOibCp4JuQMrkP/view)、[百科事典](https://drive.google.com/file/d/15Z2yW4E5cI7MBht3uBVtrue-bH0wdtGh/view)、[辞典オンライン](https://drive.google.com/file/d/12fU_6JXxRfPStpcGRE5oS4Wu_GK2WtUG/view)） / uchagikun（[データバンク](https://drive.google.com/file/d/1ZiAQNwPYuZmyJxdTNs4Podlf4mQ4O658/view)、[福島](https://drive.google.com/file/d/19D-5YmIC_RJV6XEnMGVr5wEyQ-5fr7UN/view)、[百科事典](https://drive.google.com/file/d/1VTb-U1pwbHPxyxUTT55Ko4a-TuGXyzmX/view)） / Discord / [FreeMdict](https://forum.freemdict.com) |
| 使い方の分かる 類語例解辞典 | 用法/近义词辨析，MarvNC 推荐给初学者；即 goo 辞書的类语辞典（Goo Thesaurus） | [MarvNC](https://drive.google.com/file/d/15IjlE0IZMEPUlZJt_aCZJI9dnb0m0X3f/view) / [Shoui](https://drive.google.com/file/d/1fVeyyYButz0W85UUVowAzff6kRm3Pebm/view) / [uchagikun](https://drive.google.com/file/d/18vDX4xPmaWNNiTBXPWSpQ3E9nWibgyZd/view) |
| [角川類語新辞典](https://www.monokakido.jp/ja/dictionaries/ruigo/index.html) | 類語辞典。用于近义词辨析和文章表达 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/ruigo/index.html) / [本指南物書堂版](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/kadokawa-ruigo.zip) |
| [日本語シソーラス 類語検索辞典](https://www.monokakido.jp/ja/dictionaries/the2/index.html) | 類語検索辞典。约 33 万语句，适合“找词” | [Monokakido](https://www.monokakido.jp/ja/dictionaries/the2/index.html) |
| [品格語辞典](https://www.monokakido.jp/ja/dictionaries/hinkaku/index.html) / [無礼語辞典](https://www.monokakido.jp/ja/dictionaries/bureigo/index.html) / [絶賛語辞典](https://www.monokakido.jp/ja/dictionaries/zessango/index.html) | 言いかえ与表达辅助；分别面向得体表达、失礼表达提醒和赞美表达 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/index.html) |
| [研究社 日本語コロケーション辞典](https://www.monokakido.jp/ja/dictionaries/kjcl/index.html) | 日语搭配词典，查自然共起和惯用组合 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/kjcl/index.html) / [本指南物書堂版](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/kenkyusha-ja-collocation.zip) |
| [使える！ 用字用語辞典 第2版](https://www.monokakido.jp/ja/dictionaries/youjiyougo2/index.html) | 用字用语词典，面向媒体写作和标准表记 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/youjiyougo2/index.html) |
| [合本俳句歳時記 第五版](https://www.monokakido.jp/ja/dictionaries/ghs5/index.html) | 俳句歳時記，查季语和例句 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/ghs5/index.html) |
| 全国方言辞典 / Weblio大阪弁 | 方言；全国方言辞典即 goo 辞書的方言辞典 | [MarvNC](https://drive.google.com/file/d/12uesH655LV_iEmIG9bqfOI49GHu34wZs/view)（全国方言） / [Shoui](https://drive.google.com/file/d/1K8FTlJ8c-sNtTpk6RDiW0VRp5_vZnk6j/view)（全国方言） / [uchagikun](https://drive.google.com/file/d/1iW72b8mMAtRxXfdg7GZMYd9mvE5r-owG/view)（大阪弁） |
| 新語時事用語辞典 | 新词、时事词 | [MarvNC](https://drive.google.com/file/d/12q6AMfnIfo_j7Tl_9XhwXsGI0Ok9FTug/view) / [Shoui](https://drive.google.com/file/d/1Jn91S3vtJFz1eQkVTHGhPttGiszhYMaP/view) |
| IMIDASの日本語辞典 | 时事/现代词语资料 | [uchagikun](https://drive.google.com/file/d/1nceThhVI3ownVLjJkRG4smQ2qhWz455p/view) |
| コトバの意味辞典 / gimon-sukkiri.jp | 轻量解释类网站资料 | uchagikun（[コトバの意味](https://drive.google.com/file/d/139MmIcved5-zOkv4zfmSpBwW_wjfTvu1/view)、[gimon-sukkiri](https://drive.google.com/file/d/1loRy0cBb2RCM1C2D0HGD3EuZRctFXI4R/view)） |
| Kanjipedia 同訓異義 | 同训异义辨析 | [MediaFire](https://www.mediafire.com/file/ltnvo3f5ipmr289/%E6%BC%A2%E5%AD%97%E3%83%9A%E3%83%87%E3%82%A3%E3%82%A2%E5%90%8C%E8%A8%93%E7%95%B0%E7%BE%A9.zip/file) |
| Gogen Yurai | 语源资料 | [MarvNC](https://drive.google.com/file/d/12e6z5ydWDadYiXkqJqufft6ov6-T3TK6/view) / [Shoui](https://drive.google.com/file/d/1Ybqd3is9ol75dioaldVI93-p0puX9bY0/view) |
| 複合語起源 / 違い・語源辞典オンライン | 复合词起源、差异与语源资料 | [MarvNC](https://drive.google.com/file/d/13IFpjR80_ifYWWglNaqQ9i7Y7YiHCsXo/view)（複合語起源） / uchagikun（[違い・語源](https://drive.google.com/file/d/1O4d47oNSiPkdFTkLzDfwmGtqMBBPLRYX/view)、[複合語起源](https://drive.google.com/file/d/1zln0XGuyzXfAHIxb8nAfnA7imL85Bu7R/view)） / [Shoui](https://drive.google.com/file/d/1SqAIcrtOX3lqbXDm9LZs2i426y_IYrcF/view)（複合語起源） |
| 対義語辞典オンライン / 類語辞典オンライン / 数え方辞典オンライン | 反义词、近义词、计数方式 | MarvNC（[対義語](https://drive.google.com/file/d/15O0xQ4IqkX02FVf9y8FjAZlxdj-szRDH/view)、[類語](https://drive.google.com/file/d/14lStH2mXL6QHohdZvie9rBM5T-V2BTSd/view)、[数え方](https://drive.google.com/file/d/14shkemwXLV29qW37rGPMvmeCgtLrtWe8/view)） |
| Jitenon 系列 | 四字熟语、故事/谚语/惯用句、国語在线资料 | <https://yoji.jitenon.jp/> / <https://kotowaza.jitenon.jp/> / <https://kokugo.jitenon.jp/> |
| 現代国語例解辞典 第五版 | 用例、表格和语境说明丰富 | [MarvNC](https://drive.google.com/file/d/14vt4fWxL4m1NTubsYWR3O-N3-XSG_qke/view) |
| [三省堂 現代新国語辞典 第七版](https://www.monokakido.jp/ja/dictionaries/gskok7/index.html) | 小型国語辞典。高校教科书密着型，适合高中学习场景；uchagikun 覆盖补充库中可见 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/gskok7/index.html) / [uchagikun](https://drive.google.com/file/d/1K6HB4kDg6ws8Qf1LY7QDnCHlm_g91eF6/view) / [本指南物書堂版](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/gendai-shin-kokugo-7.zip) |
| [漢検漢字辞典 第二版](https://www.monokakido.jp/ja/dictionaries/kankenkj2/index.html) | 汉检官方汉字辞典，带检定级数 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/kankenkj2/index.html) / [MarvNC](https://drive.google.com/file/d/14x2eu7BRWhM6j2Vun_o25Y59cl6m8WkP/view) |
| [旺文社漢字典 第四版](https://www.monokakido.jp/ja/dictionaries/kjt/index.html) / [角川新字源 改訂新版](https://www.monokakido.jp/ja/dictionaries/shinjigen2/index.html) / 漢字源 | 汉和・汉字词典。旺文社偏漢文学習，角川新字源偏权威汉和；漢字源见社区库 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/index.html) / MarvNC（[旺文社漢字典](https://drive.google.com/file/d/1h63AK5OTmnyeKrOUTzahUbJYnrwxvFj-/view)、[新字源](https://drive.google.com/file/d/1ph1JLy-OsdPnilbfEH-zsR-bbFvAvkqi/view)、[漢字源](https://drive.google.com/file/d/12hYTwdRVVK95dWNFxCJWd1Ph1CuqpW6S/view)） / [Shoui](https://drive.google.com/file/d/1NkGQFIP5rgS7ClLjU-4dK2kswJnHkgW5/view)（漢字源） |
| [有斐閣法律学小辞典](https://www.monokakido.jp/ja/dictionaries/ydls6/index.html) / [有斐閣法律用語辞典](https://www.monokakido.jp/ja/dictionaries/ydl/index.html) / 南山堂医学大辞典 / [有斐閣現代心理学辞典](https://www.monokakido.jp/ja/dictionaries/ydp/index.html) | 法律、医学、心理学专业词典 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/index.html) / MarvNC（[法律用語](https://drive.google.com/file/d/1H_IaYeww20CdIbxKfvlhcGqk-Z5V6f2e/view)、[南山堂](https://drive.google.com/file/d/1C5ZzVlGKP_3PnFzFXQ5n2TqflwXRCemH/view)、[心理学](https://drive.google.com/file/d/1do3edYIy-vWVlxvC2JvdPyx-GlUm1-_2/view)） |
| きっずジャポニカ 新版 | 儿童/百科类资料 | [MarvNC](https://drive.google.com/file/d/15YbUgdQMl6wDd_ij_ojjaHn3HPAFAYac/view) / [uchagikun](https://drive.google.com/file/d/1ECdKYZv5cZrPgexlWO9XagoW-IcHdWqw/view) |
| TMW Club v2 / ポケモン図鑑 / 全市区町村辞典 / ウェブ検索_Light | 图片/百科/检索辅助类词典 | MarvNC（[TMW Club](https://drive.google.com/file/d/15UPFLkHb6UysqlsHVotyG-DuP5mN7Nkk/view)、[ポケモン](https://drive.google.com/file/d/15Wq0Q4vJBbFxNANlu0CMD_DlpYAWuTGA/view)、[全市区町村](https://drive.google.com/file/d/15GoX6Q7d1y9JWPceQCbZvpj4iy_F51mi/view)） / uchagikun（[TMW Club](https://drive.google.com/file/d/1E-SLhGTg_O0D2OQ0Gxzq-Dqvg_eclGnS/view)、[ポケモン](https://drive.google.com/file/d/1Tjz5P1_L5NX1FsqUgYE-vY5qIj_HkXgM/view)、[全市区町村](https://drive.google.com/file/d/1_wbic1PQ33G3vtvPCebYyvDPLxwsXQ9J/view)、[ウェブ検索](https://drive.google.com/file/d/1tdXSjBHl2pmvKx17MD5yUGpw-soWnoRu/view)） |

### 语法

| 词典 | 说明 | 获取 |
|---|---|---|
| DoJG / 日本語文法辞典全集 | 经典日语语法词典。网站 rip 版可能缺图，MDX / Monokakido 来源可能更完整 | [aiko-tanaka](https://github.com/aiko-tanaka/Grammar-Dictionaries) / [FreeMdict](https://forum.freemdict.com) / [Shoui](https://drive.google.com/file/d/1DRFhsmAr6wVs1SG9MRNvgkEvs6Yrpgig/view) |
| dojg-consolidated-v1_01 | MarvNC starter pack 推荐语法词典 | [MarvNC](https://drive.google.com/file/d/13p-VS0T15WE8_2OAurkU6khKdF6lNvMw/view) |
| 日本語文法辞典（基本編 / 上級編）物書堂版 | A Dictionary of Basic / Advanced Japanese Grammar 原书的物書堂版转换，按语法项（〜ばかり、〜うちに）查，日英 | [基本編](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/dictionary-of-basic-japanese-grammar.zip) / [上級編](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/dictionary-of-advanced-japanese-grammar.zip) |
| 日本語文型辞典（英語版）物書堂版 | 句型词典英语版，约 1100 个句型 | [本指南物書堂版](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/japanese-sentence-patterns.zip) |
| 日本語文型辞典 | Antimony 制作的 jp-only 文型词典；日本語文型辞典（英語版）は日本語教育向け | <https://github.com/HuangAntimony/Nihongo-Bunkei-Jiten> / [Monokakido](https://www.monokakido.jp/ja/dictionaries/index.html) |
| [日本語文法辞典（基本編）改訂第2版](https://www.monokakido.jp/ja/dictionaries/jgdb/index.html) / [日本語文法辞典（上級編）](https://www.monokakido.jp/ja/dictionaries/jgda/index.html) | 日本语学习文法书；基本編讲初级文法，上級編讲高级文法 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/index.html) / [Shoui](https://drive.google.com/file/d/1DRFhsmAr6wVs1SG9MRNvgkEvs6Yrpgig/view) |
| [KANJI IN CONTEXT](https://www.monokakido.jp/ja/dictionaries/kic/index.html) | 中上级日语学习者用汉字・词汇资料 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/kic/index.html) |
| Handbook of Japanese Grammar | 英文的日语语法手册 | [Shoui](https://drive.google.com/file/d/1s0kyOcGb4RFoa-1aRuGiTeKtDKx4hET6/view) |
| どんなときどう使う 日本語表現文型辞典 | aiko-tanaka Grammar Dictionaries 中列出 | [MarvNC](https://drive.google.com/file/d/13pTJrkKKKDIiofIPlpvWjQWKDfwdB1_J/view) / [aiko-tanaka](https://github.com/aiko-tanaka/Grammar-Dictionaries) / [Shoui](https://drive.google.com/file/d/1VHcsiio8LPUot2HexUBLLBcJCKoPRPZx/view) |
| 毎日のんびり日本語教師 | 语法解释资料 | [MarvNC](https://drive.google.com/file/d/13uFUv-P6NPC9Js1TXD0DbKaUNidtkaNw/view) / [aiko-tanaka](https://github.com/aiko-tanaka/Grammar-Dictionaries) / [Shoui](https://drive.google.com/file/d/10QMon1TSq0HE8-XHle4Jc5wuPopBEWgd/view) |
| 絵でわかる日本語 | 语法解释资料 | [MarvNC](https://drive.google.com/file/d/15YM67i9qAjO3NPjhzJP6Yvxfr7JMVLcI/view) / [aiko-tanaka](https://github.com/aiko-tanaka/Grammar-Dictionaries) / [Shoui](https://drive.google.com/file/d/1SnmGPLRyrA7Gadlq5K8th2-z8VK1J6F3/view) / [uchagikun](https://drive.google.com/file/d/1rtfXyyN8AQ4EfxT-ojVDqCBYhFLXIX5x/view) |
| JLPT 文法解説まとめ | JLPT 语法资料 | [MarvNC](https://drive.google.com/file/d/13oOk65T8rUkd2mydvj926RLv0FkIxV5N/view) / [aiko-tanaka](https://github.com/aiko-tanaka/Grammar-Dictionaries) / [Shoui](https://drive.google.com/file/d/1RW9R3vNxMbHRkQhfgPj6V0U8z3PXNwDh/view) |
| Bunpro Grammar | 从 Bunpro 整理的语法词典 | Discord / [MarvNC](https://drive.google.com/file/d/1y_MAi2IDr-aoH-_ECNcWSw-evBYeKXMR/view) / [Shoui](https://drive.google.com/file/d/1beCUaLQ3MvUoWIrpqKqY-KP6fyCrFxFW/view) |

### Pitch Accent

| 词典 | 说明 | 获取 |
|---|---|---|
| [NHK 日本語発音アクセント新辞典](https://www.monokakido.jp/ja/dictionaries/nhkaccent2/index.html) / NHK 2016 | 标准发音・アクセント辞典；社区常推荐 NHK 2016 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/nhkaccent2/index.html) / MarvNC（[新辞典](https://drive.google.com/file/d/1aS33wPWFHXUrGLNwsHzw6Plpvpeu_xLU/view)、[2016](https://drive.google.com/file/d/13VbYqUgTaVadYUvUvuVhs61mNoLjVyue/view)） / Google Drive / Shoui（[新辞典](https://drive.google.com/file/d/1yK1yn_RdeBjsc8OAR8OQX8Q4RaFrAoVU/view)、[2016](https://drive.google.com/file/d/1UZl02OwY3n2D1FSvmq7Bwf59GwAaxMW0/view)） |
| アクセント辞典 v2 | NHK + 新明解混合数据 | [Shoui](https://drive.google.com/file/d/1lypBucHQJGNeTAOgEiR2he799iyOBiFl/view) |
| 大辞泉 第二版 / Daijisen Pitch | 大辞泉数据中的声调信息，可用独立 pitch dict 或集成版 | [MarvNC](https://drive.google.com/file/d/13NvR5uQ1zAIpvAcSee0bEEvENILbFGbL/view) / [Shoui](https://drive.google.com/file/d/16aw1tMDMw_ZZI-D9h7_zqrpFSAt9ZOLM/view) |
| 新明解 第七/八版 Pitch | 新明解声调数据 | [MarvNC](https://drive.google.com/file/d/13vIfU5YWvMI9TWub2uKe_oUqjC3nbsp9/view)（第八版） / Shoui（[第八版](https://drive.google.com/file/d/1K26AaePl0N35NIFeGYQSm9eYV6kkb6JM/view)、[第七版](https://drive.google.com/file/d/15eSg75U95V2VLvhXxqdy6eixb3sEUDGB/view)） |
| 三省堂第八版 Pitch / 大辞林第四版 Pitch | 三省堂、大辞林的独立声调词典 | Shoui（[三省堂](https://drive.google.com/file/d/1eIO_ywHktIVmttwVDk3aLDyQuMxUwcQe/view)、[大辞林](https://drive.google.com/file/d/1uW1J4UPtlhSJezYaJL7uQ8RLb9TnsRPf/view)） / MarvNC（[三省堂](https://drive.google.com/file/d/13NgDnTyVxCUFlbvVaPux4Di6KrK6Jf_D/view)、[大辞林](https://drive.google.com/file/d/13k9ULY7lQ5t-WQBTiYeGSlTfGtQojCRq/view)） |
| Counters & Suffixes / Kanjium 2 / kotu_pitch | 计数词后缀、Kanjium、kotu 声调资料 | Shoui（[Counters](https://drive.google.com/file/d/1gvAAHuyOuMsAlBMNcxh57On2RkMcwRDK/view)、[Kanjium 2](https://drive.google.com/file/d/1Bdk0mf9BEezTVYymT9LjoZDzaKltOIjx/view)、[kotu](https://drive.google.com/file/d/1ZX46VdQksXMs3zyKyZHxTTlKk07bFMbF/view)） |
| Wadoku Pitch | 从 Wadoku 提取的声调资料 | Discord |
| Kansai Pitch | 关西方言声调 | Discord / MediaFire |
| NHK 1998 | 较旧，社区常建议优先 2016 | [Shoui](https://drive.google.com/file/d/1Bb0VErUBUShrCnWiP6QtYT9g1lGZjcM6/view) |

### 日语词频

| 词典 | 说明 | 获取 |
|---|---|---|
| JPDB v2.2 Frequency Kana | Kuuuube 推荐版，显示词频与假名写法频率 | <https://github.com/Kuuuube/yomitan-dictionaries> / [MarvNC](https://drive.google.com/file/d/1-x9IYhKU-zCS_Uj31XgGjWp5YYtOX4s0/view) |
| JPDB v2.2 Kana Display Only | 适合作为排序词频，假名频率只显示不参与内部排序 | <https://github.com/Kuuuube/yomitan-dictionaries> |
| BCCWJ SUW LUW Combined | Kuuuube 组合版，节省弹窗空间 | <https://github.com/Kuuuube/yomitan-dictionaries> |
| H Frequency | 13,000 个语音作品脚本语料，成人向作品偏置，小语料 | <https://github.com/Kuuuube/yomitan-dictionaries> |
| JMdict Frequency | 基于 JMdict news tags，Kuuuube 明确不推荐，仅作参考 | <https://github.com/Kuuuube/yomitan-dictionaries> |
| Jiten Freq | jiten.moe 词频，覆盖大；有 Global 总表和动画、日剧、漫画、电影等分媒体词频，另有汉字词频 | <https://jiten.moe/frequency-dictionaries> / [MarvNC](https://drive.google.com/file/d/18i5NeS-wWJTFcNSj5RwIlxQ7Sr93lzXd/view) |
| Jiten Anime | 动画向 Jiten 词频，官网分媒体词频中也有 | [jiten.moe](https://jiten.moe/frequency-dictionaries) / [Shoui](https://drive.google.com/file/d/1wMWXVjLrRmgbf_fKpDn0B8N9Sxc3EQJw/view) |
| CC100 | 网页语料词频 | [MarvNC](https://drive.google.com/file/d/13KVdN6EN4EmWTLjlJA-qFZzHf_O0yDep/view) / [Shoui](https://drive.google.com/file/d/1_AYh1VtCq0cj1hXtFO15zRuPUUhUCSHD/view) |
| BCCWJ | 均衡语料库词频 | [MarvNC](https://drive.google.com/file/d/15dtB25UU5S4Dch3qErEO_iwPF0PnuvsU/view)（SUW LUW） / [Shoui](https://drive.google.com/file/d/1uNIwZmEv_q3eC6GyIiDDnzccUPCrZNg3/view) |
| Innocent Ranked | Innocent corpus 词频 | [MarvNC](https://drive.google.com/file/d/13XkuIF8PvURW8AjTUDzRFZ1iZ1RD_nkF/view) / [Shoui](https://drive.google.com/file/d/1vnhmBH8t_8CdIJrOXJYtqZ5wjUCFh5KB/view) |
| Innocent Corpus | 显示出现次数的 Innocent corpus 版本 | [Shoui](https://drive.google.com/file/d/1kMR3kCDsLVgR71xcAZVMbEU6OBMdzGmq/view) |
| Aozora Bunko Jukugo Frequency | 青空文库熟语词频 | [MarvNC](https://drive.google.com/file/d/13oU6zd7F8meQfixYZ_41AmPDMKZ2iBAr/view) / [Shoui](https://drive.google.com/file/d/1uIaBp9wkw6W3VLREyeH0xl0vMsmEP7B2/view) |
| Monodicts 206k | 单语词典覆盖/词频资料 | [Shoui](https://drive.google.com/file/d/1Yq09SuitwyOm-Upe7a8u6JNCrYd92IVX/view) |
| TMW Discord Ranks | TheMoeWay Discord 排名资料 | [Shoui](https://drive.google.com/file/d/1dd4jIg_9g82FyJQ9BnhWBZcXYJekfdNG/view) |
| jpDicts Frequencies | 从多部词典抽出的词频/覆盖资料 | [catbox](https://files.catbox.moe/1nip86.zip) |
| YouTube Frequency Dictionaries | 按频道类别分组，如 News、Gaming、Education、Comedy 等 | [MarvNC](https://drive.google.com/file/d/13Xpvunopm0FRZtte-ZflIoqApxyNSDpF/view) / [Shoui](https://drive.google.com/file/d/1fxeJ5jBgUNkJ59jsWjMiEamCcjHHJFDE/view) |
| Corpus of Everyday Japanese Conversation | 日常会话语料 | [forsakeninfinity](https://github.com/forsakeninfinity/CEJC_yomichan_freq_dict) |
| Corpus of Spontaneous Japanese | 自发话语语料 | [Maltesaa](https://github.com/Maltesaa/CSJ_and_NWJC_yomitan_freq_dict) |
| NINJAL Web Japanese Corpus | 国研网页语料 | [Maltesaa](https://github.com/Maltesaa/CSJ_and_NWJC_yomitan_freq_dict) |
| Shoui Misc Frequency | Anime & J-drama、Narou、Novels、VN v2、Wikipedia v2 等 | Shoui（[Anime & J-drama](https://drive.google.com/file/d/1Zw5n-ThkHbUh_dt02TN2Rg2lF8kXjBNW/view)、[Narou](https://drive.google.com/file/d/1dg2ZpecHgnUukHewyE5jtQkQnONCLl_Q/view)、[Novels](https://drive.google.com/file/d/1aCV0hPUA7F7-xCzNrvUAPc9maEptp-0W/view)、[VN v2](https://drive.google.com/file/d/11W4fm7FIG6iexst_sIKeejv2F66i21EJ/view)、[Wikipedia v2](https://drive.google.com/file/d/1r-bkmkB_e7xwyqaQulnmXCJBt_D7Dm_p/view)） |
| OhTalkWho Frequency | Netflix、Top 100 Shonen、Novel 5k、Visual Novels、JLPT tags 等 | [Google 文档](https://docs.google.com/document/d/1IUWkvBxhoazBSTyRbdyRVk7hfKE51yorE86DCRNQVuw/edit) |
| Anacreon Frequency | VN、Narou、BCCWJ2 等 | [Anacreon](https://anacreondjt.gitlab.io/docs/freq/) |
| Leipzig Corpora | 多语言新闻/网页语料词频 | <https://github.com/StefanVukovic99/leipzig-to-yomitan> |

### Kanji / 字形 / 汉字信息

| 词典 | 说明 | 获取 |
|---|---|---|
| KANJIDIC | EDRDG 汉字信息，多语言版本见 jmdict-yomitan | <https://github.com/yomidevs/jmdict-yomitan> |
| Wiktionary Kanji | 日语维基词典汉字资料：音读类别、字源、异体字等 | [MarvNC](https://drive.google.com/file/d/13YIWCwRux6Cr_OXegF-l1rDhu4MgQ95B/view) / [Shoui](https://drive.google.com/file/d/1pSl3Hxa-K0Lg_usHiutvHxikalWzT3oZ/view) |
| JPDB Kanji | 常见词例、分解、汉检级别、旧字体/新字体等 | [MarvNC](https://drive.google.com/file/d/13ae1CfPd28t6L5dhbafhRsGYuvmtw8vE/view) / [Shoui](https://drive.google.com/file/d/1B28KizH99U-1mOP1FAYP6fUbq0mPs81a/view) |
| TheKanjiMap | 部首、分解、包含关系、音符提示；MarvNC README 评价分解比 JPDB 更准确 | [MarvNC](https://drive.google.com/file/d/13VjJGb4O5XEdSEtTaG4VGiE1cr78rACV/view) |
| Kanji Jitenon Online | 在线汉字资料转换 | [MarvNC](https://drive.google.com/file/d/13hdW7Bno6Ahn-_7xiwmsK_LDB7KO-dC8/view) |
| [全訳 漢辞海 第五版](https://www.monokakido.jp/ja/dictionaries/kanjikai5/index.html) | 汉和辞典，面向高中生到中国研究者 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/kanjikai5/index.html) / [MarvNC](https://drive.google.com/file/d/14KlwuP5RGEbBwIPOlWgZmo0_dFJ-cO3f/view) |
| [漢詩創作のための詩語集](https://www.monokakido.jp/ja/dictionaries/shigoshu/index.html) | 汉诗创作用詩語集 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/shigoshu/index.html) |
| TISMKANJI / TENKANJI | 汉字资料 | [MarvNC](https://drive.google.com/file/d/11-jCAT81sN4R0WAF5Z3HRznmBL_ys8VJ/view)（TISMKANJI） / [Shoui](https://drive.google.com/file/d/1ILaeoUGJfaovCqwTDTez5ip3Tw22oqwY/view)（TISMKANJI） / [uchagikun](https://drive.google.com/file/d/1uGZTPu6DGqMizuJ9iCNSBRQa_hRO-7Kq/view)（TENKANJI） |
| 漢字林 / kanjiDictCOPE | 汉字资料 | [Shoui](https://drive.google.com/file/d/1MDvstl2DC0qqfiWHNNpUIr5oTunkx7qo/view)（kanjiDictCOPE） / [MarvNC](https://drive.google.com/file/d/14EDBgJp-dm_zs5QbMqbMbx94_2TnvALZ/view)（漢字林） |
| mozc Kanji Variants | 异体字、旧字体、俗字、正字等 | [MarvNC](https://drive.google.com/file/d/13jkl2aYOsfYkp2eeGP1vsgHIBcOuxFti/view) / [Shoui](https://drive.google.com/file/d/1MRh9L1vOvU4cGGqTsqpTdU0qIsf9v4vg/view) |
| jitai | 字体/异体字相关 | [MarvNC](https://drive.google.com/file/d/13eYupcpAik2U7I9--ZNit3_gjW8of1BL/view) / [Shoui](https://drive.google.com/file/d/18zNPB2tRzilqngZn_IJfwtYr0LynV62w/view) |
| Aozora / Innocent / Wikipedia / JPDB Kanji Frequency | 汉字频率 | MarvNC（[Aozora](https://drive.google.com/file/d/13cN8-dCPKNm-CrR9qFOfD5xmlYq2UNyr/view)、[Innocent](https://drive.google.com/file/d/13kE6p-TrnPWX3gSlDthQUDP_U1iudI46/view)、[Wikipedia](https://drive.google.com/file/d/13TGC_yMnQ2-ebjh9hItJlODEOJWEpEYv/view)、[JPDB](https://drive.google.com/file/d/13ey69X6Kj3VDG9c1dSkgs8UaPFwJd95i/view)） |

---

## 英语

### 开源词典包（推荐起步）

[English Yomitan 词典包](https://github.com/W1ght/english-yomitan)：面向中文母语者整理的开源英语词典，Yomitan 和 Fushi 都能直接导入，在 [Releases](https://github.com/W1ght/english-yomitan/releases/latest) 下载 zip，不用解压。下面两张表里 W1ght 制作的词典也可以从 [Google Drive 合集](https://drive.google.com/drive/folders/1ucvvalYgDn5AegyNVA6SxmdQCInIAYF9) 一次下载全部。

| 文件 | 类型 | 说明 |
|---|---|---|
| `ecdict-en-zh.zip` | 英汉 | ECDICT 简明英汉，约 78 万条；音标、分词性中文释义、词形变化，柯林斯星级、牛津 3000、考试范围做成标签 |
| `wty-en-zh-cleaned.zip` / `wty-en-en-cleaned.zip` | 英汉 / 英英 | 维基词典清理版，删掉 running → rin、better → bettor 这类噪声跳转，常规屈折形保留 |
| `freq-wordfreq.zip` | 词频 | 多源合成的综合常用度，只装一本词频就选它 |
| `freq-opensubtitles2018.zip` / `freq-subtlexuk.zip` / `freq-subtlexus.zip` | 词频 | 影视字幕口语词频（综合 / 英式 / 美式） |
| `freq-bnc.zip` / `freq-google-books.zip` / `freq-google-web.zip` / `freq-brown.zip` | 词频 | 书面、网页语料词频；Ken 版几本修掉了 Excel 日期、残片和噪声词 |
| `freq-phrases.zip` | 短语词频 | 8.7 万个习语、固定搭配、短语动词在 Google 图书中的频率 |
| `level-exam.zip` | 分级 | 中考、高考、四六级、考研、雅思、托福、GRE 词表标签 |
| `level-ngsl.zip` | 分级 | NGSL 核心词及 NAWL、TSL、BSL 词表 |
| `ipa-en.zip` | 读音 | 英音 / 美音 IPA，英美不同时都列出 |

推荐组合：词频各取一本（综合 wordfreq、口语 OpenSubtitles2018、书面 BNC 或 Google 图书、短语 Ngram 短语）＋考试分级；释义按「LDOCE5++（下表，首选）→ OALD10 → ECDICT / wty-en-zh → wty-en-en」排列，wty-en-en 收词最全但最啰嗦，放最后兜底。想要第二本英汉双解，加柯林斯高阶英汉双解（下表，释义用完整句子写成，带 CEFR 和句型）；写作时加 Oxford Collocations Dictionary 查搭配、Oxford Learner's Thesaurus 辨近义词，语法拿不准查 Practical English Usage。短语查得多的话，加牛津短语动词词典（下表，专查短语动词）和韦氏完整版（Merriam-Webster Unabridged）或 Collins English Dictionary 兜底；偏美式可以再加韦氏高阶英汉双解；韦氏大学词典目前只有 MDX，见下表说明。英语短语较长，建议把扫描长度从默认 16 调到 32。

### 英英 / 英汉 / 其他来源

| 词典 | 类型 | 说明 | 获取 |
|---|---|---|---|
| **LDOCE5++（首选）** | 英汉 / 英英 | 朗文当代高级英语辞典第 5 版增强版（FreeMdict 的 LDOCE5++ V2.15 En-Cn），zitons 转换。释义用词限定在 2000 词以内，最好懂；带音标（英美差异）、●●● 核心词等级、S/W 口语 / 书面频次标记、语法框和词形变化，词条内交叉引用都能点击，自带词频元数据可按词频排序；义项和例句用原生列表，导进 Anki 不带样式表也保留层级。分**英汉双解**和**纯英文**两版，各有标准 / 紧凑排版（紧凑版例句译文同行），选一本装即可 | zitons（[英汉双解](https://github.com/zitons/LDOCE5pp-EnCn-for-Yomitan/releases/download/v2026.10.19/LDOCE5pp_Yomitan_2026.10.19.zip)、[双解紧凑](https://github.com/zitons/LDOCE5pp-EnCn-for-Yomitan/releases/download/v2026.10.19/LDOCE5pp_Yomitan_2026.10.19_compact.zip)、[纯英文](https://github.com/zitons/LDOCE5pp-EnCn-for-Yomitan/releases/download/v2026.10.19/LDOCE5pp_Yomitan_2026.10.19_EN.zip)、[纯英文紧凑](https://github.com/zitons/LDOCE5pp-EnCn-for-Yomitan/releases/download/v2026.10.19/LDOCE5pp_Yomitan_2026.10.19_compact_EN.zip)；v2026.10.19，新版本见 [Releases](https://github.com/zitons/LDOCE5pp-EnCn-for-Yomitan/releases/latest)） |
| **OALD10** | 英汉 / 英英 | 牛津高阶第 10 版，由 [shoujocyber 的转换脚本](https://github.com/shoujocyber/OALD10-Yomitan-Converter)从 FreeMdict 的 OALDPEX 转出，保留搭配、词源、近义辨析等专栏，交叉引用可点击继续查词。分三版：**标准双解**（英文释义加中文翻译）、**沉浸版**（正文纯英文，语法标签和导航保留中文提示）、**全英版**（不含任何中文），选一本装即可；和 LDOCE5++ 搭配做第二本释义，例句和专栏更丰富。成品只发在谷歌云盘（GitHub Releases 页没有附件），zip 不用解压直接导入 | shoujocyber（[标准双解](https://drive.google.com/file/d/1NhRrMl398okQ3wBm8hHp_CFWdYZIlSqM/view)、[沉浸版](https://drive.google.com/file/d/138zjDLrFKuhTSTZx-iNBM2zho3Hs0ZGt/view)、[全英版](https://drive.google.com/file/d/1mLyzyAzlAQ_wBVM3QzWN2-nI-e1hGXy7/view)；V3.3.0，新版本见 [Releases](https://github.com/shoujocyber/OALD10-Yomitan-Converter/releases/latest)） |
| OALD（Seth 版） | 英英 | 较早的牛津高阶转换，Seth 制作；已有上面的 OALD10 就不用装 | [MarvNC](https://github.com/MarvNC/yomichan-dictionaries/files/14957647/oald-release-yomitan.zip) |
| Merriam-Webster Unabridged | 英英 | 韦氏完整版（网页版 2024.07 MDX 转换），美式英语，收词和短语、习语远多于学习型词典，LDOCE5++ / OALD10 查不到的词和短语可以拿它兜底。一个同形词一个词条，保留义项层级、尖括号例句和引文出处；词源、相关词默认折叠；去掉了网页标签页、发音按钮、押韵词等残留，并把原 MDX 每页附带的重复词条去重。`takes`、`gave` 等变形和词条内部的派生短语（`beat about the bush`）都能直接查到。约 53 MB，深浅主题自适应 | W1ght（[下载](https://github.com/W1ght/mw-unabridged-yomitan/releases/latest/download/mw-unabridged-yomitan.zip)；新版本见 [Releases](https://github.com/W1ght/mw-unabridged-yomitan/releases/latest)） |
| **韦氏高阶英汉双解** | 英汉 | 韦氏高阶学习词典（*Merriam-Webster's Advanced Learner's English Dictionary*）英汉双解，由 FreeMdict 的 v3.1.3 MDX 转换，释义浅，偏美式。去掉了原网页的导航、手机版重复内容、收藏和发音按钮；短语动词和习语单独成条，词头里换成可点击的短语目录；`give up`、`gave it up`、`beating around the bush` 都能直接查到。沿用韦氏官网配色，深浅主题自适应 | W1ght（[下载](https://github.com/W1ght/mw-advanced-learners-yomitan/releases/latest/download/mw-advanced-learners-en-zh-yomitan.zip)；新版本见 [Releases](https://github.com/W1ght/mw-advanced-learners-yomitan/releases/latest)）；另有 MDX 版 [MALDPE](https://forum.freemdict.com/t/topic/25795)（约 9.1 万词头，作者在欧路词典上测试） |
| 韦氏大学词典 第 11 版（Collegiate） | 英英 MDX | 面向母语者的韦氏大学词典，比学习型词典难、比完整版精简，短语和习语覆盖好。只有 MDX，用法同上；有普通版和带图片发音的 Pic&Sound 版（mdd 约 214 MB） | [FreeMdict 下载目录](https://downloads.freemdict.com/Recommend/Collections/Merriam-Webster/) |
| **牛津短语动词词典 第 2 版** | 英汉 | *Oxford Phrasal Verbs Dictionary* 英汉双解第 2 版，专查短语动词，由 FreeMdict 重构版 MDX 转换。一个短语动词一个词条，划 `put up with` 直接出对应释义；sb / sth 占位、斜杠和括号写法都展开成原文能查到的形式，`putting it off`、`came across`、`gave up` 这类变形也能命中；`put`、`get` 等动词词头只保留音标、习语和可点击的短语目录。保留双语例句、同义词、语法框和 KEY（最常用）标记，深浅主题自适应 | W1ght（[下载](https://github.com/W1ght/oxford-phrasal-verbs-yomitan/releases/latest/download/oxford-phrasal-verbs-2nd-yomitan.zip)；新版本见 [Releases](https://github.com/W1ght/oxford-phrasal-verbs-yomitan/releases/latest)；源 MDX 见 [FreeMdict 帖子](https://forum.freemdict.com/t/topic/44856)） |
| **柯林斯高阶英汉双解** | 英汉 | *Collins COBUILD Advanced Learner's English-Chinese Dictionary*，从物書堂 App 版数据重新转换，比网上流传的第 8 版双解新：多了 CEFR 等级、句型（`[V n]`）和同类词框，例句全部带中文翻译。释义用完整句子写成（If you abandon a place…），读起来就是用法说明。`abandon ship` 这类 PHRASE 义项、派生词按物書堂自己的搜索索引单独成条。沿用物書堂原版排版，深浅主题自适应，约 15 MB | W1ght（[下载](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/cobuild-advanced-en-zh.zip)；说明见 [monokakido-yomitan](https://github.com/W1ght/monokakido-yomitan)） |
| Collins English Dictionary 2024 | 英英 / 同义词 | *Collins English Dictionary with Thesaurus* 2024，英式英语大词典，20 万以上词条，附同义词词库；物書堂 App 版重新转换。`abandonment` 这类词条内的派生词、`abandon ship` 这类习语都能直接查到所在段落。和韦氏完整版一样适合兜底，偏英式，约 33 MB | W1ght（[下载](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/collins-english-dictionary-2024.zip)） |
| **Oxford Collocations Dictionary** | 英英搭配 | 牛津搭配词典，按词性和搭配类型分组列出「什么词常和它一起用」并配例句（`make / reach / take a decision`），写作和口语造句时查。物書堂 App 版重新转换，约 5 MB | W1ght（[下载](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/oxford-collocations-dictionary.zip)） |
| Oxford Learner's Thesaurus | 近义词辨析 | 牛津学习者近义词词典，每组近义词一个词条（如 `stop¹ verb`），有共同释义、句型搭配和组内逐词辨析；查组内任一成员（`abandon`、`a bit much`）会列出它所在的全部组。物書堂 App 版重新转换，约 4 MB | W1ght（[下载](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/oxford-learners-thesaurus.zip)） |
| Practical English Usage（第 4 版） | 语法 / 用法 | Michael Swan 的语法和易错用法参考书。按书后索引查词，`since`、`used to`、`each` 直接跳到讲它的小节，带小节标题和回到主题的链接。物書堂 App 版重新转换，约 2 MB | W1ght（[下载](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/practical-english-usage-4.zip)） |
| LDOCE5++ / OALD10 等修订版 | 英汉 / 英英 / 英和 / 分级 | 上面 LDOCE5++、OALD10（双解 / 沉浸版）以及 ライトハウス英和第 7 版、研究社新英和大辞典第 6 版的 Fushi 修订版：补全词性 rules（`abandoned`、`took off` 等变形能还原到词头）、修坏词头、清理残留 HTML；另有 OALD 分级（Oxford 3000/5000、CEFR、OPAL）和 COCA 6 万词词频 | W1ght（[Releases](https://github.com/W1ght/english-yomitan-commercial/releases/latest)；文件说明见 [README](https://github.com/W1ght/english-yomitan-commercial)） |
| Umbrella 英英合集 | 英英 / 词频 | Macmillan、New Oxford American、Cambridge、Longman、Wordset 及 FLT 词频 | [Umbrella](https://drive.google.com/drive/folders/1APj14ap2yMv0WZvSCEGJq9jfMUpZy6Ao) |
| Kaikki / Wiktionary English | 英英 / 英汉 | wty 原版，覆盖词形、词源、派生和多义项；噪声跳转较多，可改用上面的清理版 | <https://yomidevs.github.io/wiktionary-to-yomitan/download/> |
| ejdict | EN-JA | 轻量 EN-JA 开源词典 | 社区转换 |
| Apple EN-JA / EN-PT / EN-RU | 双语 | Apple Dictionary 来源转换，双语方向按文件名区分 | Discord / [Proton](https://drive.proton.me/urls/XZRWCKDM54#Bnq28tvMixEm) / 社区转换 |
| 其他英语词频 | 词频 | COCA、CC100、Leipzig 等英文语料 | Umbrella（[FLT](https://drive.google.com/file/d/1hpeA4Q-XKC6gcr_ovtMTlLn4ZjMbWVj3/view)、[yzk](https://drive.google.com/file/d/1ZStlY35mi3hq9yd-iS2WFLeXGbRo5A8W/view)） / [Proton](https://drive.proton.me/urls/X00PZRWG0R#O4eczudoY4Rn)（OpenSubtitles） / [Kuuuube](https://github.com/Kuuuube/yomitan-dictionaries) / [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) |

### 英和 / 物书堂

| 词典 | 类型 | 说明 | 获取 |
|---|---|---|---|
| [ウィズダム英和・和英辞典（第4版／第3版）](https://www.monokakido.jp/ja/dictionaries/wisdom3/index.html) | 英和・和英 | 学习型英和・和英，重视语法、语法搭配和自然表达 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/wisdom3/index.html) |
| [ジーニアス英和・和英辞典（第6版／第3版）](https://www.monokakido.jp/ja/dictionaries/g6/index.html) | 英和・和英 | 经典学习英和・和英，适合日语母语者系统查英语 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/g6/index.html) |
| [オーレックス英和・和英辞典（第3版／第2版）](https://www.monokakido.jp/ja/dictionaries/olex3/index.html) | 英和・和英 | 高中到大学入试、写作和发信用学习辞典 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/olex3/index.html) |
| [ライトハウス英和辞典（第7版）](https://www.monokakido.jp/ja/dictionaries/lh7/index.html) | 英和 | 学习英和，强调发信、语法和语法搭配 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/lh7/index.html) / [Caoimhe](https://drive.proton.me/urls/GH0GV6DMEC#RP55zc2DL8vD) / [W1ght 修订版](https://github.com/W1ght/english-yomitan-commercial/releases/latest) |
| [コンパスローズ英和辞典](https://www.monokakido.jp/ja/dictionaries/kcej/index.html) | 英和 | 面向阅读和用法理解的学习英和 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/kcej/index.html) |
| [コンパスローズ和英ライティング辞典](https://www.monokakido.jp/ja/dictionaries/crje/index.html) | 和英写作 | 和英写作・表达模板辞典，适合造句和英文写作 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/crje/index.html) |
| [ベーシックジーニアス英和辞典（第3版）](https://www.monokakido.jp/ja/dictionaries/bg3/index.html) | 英和 | 基础学习英和，适合初中级英语学习者 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/bg3/index.html) |
| [エースクラウン英和辞典（第4版）](https://www.monokakido.jp/ja/dictionaries/ace4/index.html) | 英和 | 面向读、听、说、写的基础学习英和 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/ace4/index.html) |
| [ジーニアス英和大辞典](https://www.monokakido.jp/ja/dictionaries/gdai/index.html) | 英和大辞典 | 大型英和，适合深入查义、例证和专业词 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/gdai/index.html) |
| [研究社 新英和大辞典 第6版](https://www.monokakido.jp/ja/dictionaries/knej/index.html) | 英和大辞典 | 大型英和，语义和用例覆盖广 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/knej/index.html) / [Caoimhe](https://drive.proton.me/urls/GH0GV6DMEC#RP55zc2DL8vD) / [W1ght 修订版](https://github.com/W1ght/english-yomitan-commercial/releases/latest) |
| [研究社 新和英大辞典](https://www.monokakido.jp/ja/dictionaries/knje/index.html) | 和英大辞典 | 大型和英，适合日英翻译和写作 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/knje/index.html) / [MarvNC](https://drive.google.com/file/d/12ygDc0cd1JazPxD_t86Er8U0bmOrzQvv/view) / [Shoui](https://drive.google.com/file/d/1fZCWwK_H5DJfnpyiDGfRaUhdQzgIDh0H/view) |
| [研究社 リーダーズ英和辞典 + リーダーズ・プラス](https://www.monokakido.jp/ja/dictionaries/readers/index.html) | 英和 | 阅读向英和，覆盖新闻、文学、专业和固有名词 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/readers/index.html) |
| [小学館 ランダムハウス英和大辞典（第2版）](https://www.monokakido.jp/ja/dictionaries/rhej/index.html) | 英和大辞典 | 大型英和，约 32.4 万项 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/rhej/index.html) |
| [オックスフォード現代英英辞典（第10版）](https://www.monokakido.jp/ja/dictionaries/oald10/index.html) | 英英 | OALD 学习英英，适合中高级英语学习者 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/oald10/index.html) |
| [オックスフォード現代英英和辞典（第10版）](https://www.monokakido.jp/ja/dictionaries/oalejd/index.html) | 英英和 | OALD 加日语译文，适合从英和过渡到英英 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/oalejd/index.html) |
| [オックスフォード アカデミック英英辞典](https://www.monokakido.jp/ja/dictionaries/oldae/index.html) | 学术英英 | 学术英语阅读和写作向英英 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/oldae/index.html) |
| [Oxford Learner’s Thesaurus](https://www.monokakido.jp/ja/dictionaries/olt/index.html) | 英英類語 | 学习者用英英类语，适合辨析近义词 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/olt/index.html) / [W1ght Yomitan 版](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/oxford-learners-thesaurus.zip) |
| [Oxford Collocations Dictionary](https://www.monokakido.jp/ja/dictionaries/ocd/index.html) | 英英搭配 | 英语搭配词典，查自然共起和写作搭配 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/ocd/index.html) / [W1ght Yomitan 版](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/oxford-collocations-dictionary.zip) |
| [Practical English Usage](https://www.monokakido.jp/ja/dictionaries/peu4/index.html) | 英文法・用法 | 英语语法和易错用法参考 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/peu4/index.html) / [W1ght Yomitan 版](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/practical-english-usage-4.zip) |
| [Collins English Dictionary with Thesaurus 2024](https://www.monokakido.jp/ja/dictionaries/ced24/index.html) | 英英・類語 | 本格英英加 thesaurus，20 万以上见出 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/ced24/index.html) / [W1ght Yomitan 版](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/collins-english-dictionary-2024.zip) |
| [コウビルド英英辞典（第10版）](https://www.monokakido.jp/ja/dictionaries/ccab23/index.html) | 英英 | COBUILD 上级学习英英，释义句式自然 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/ccab23/index.html) |
| [コウビルド英英辞典（米語版 第3版）](https://www.monokakido.jp/ja/dictionaries/ccaa23/index.html) | 英英 | COBUILD 美语版上级学习英英 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/ccaa23/index.html) |
| [コウビルド英英和辞典（米語版 2023）](https://www.monokakido.jp/ja/dictionaries/ccaj23/index.html) | 英英和 | 面向日语使用者的 COBUILD 学习英英 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/ccaj23/index.html) |
| [コウビルド中級英英辞典（第5版）](https://www.monokakido.jp/ja/dictionaries/ccib23/index.html) / [初級英英辞典（第4版）](https://www.monokakido.jp/ja/dictionaries/ccpb23/index.html) | 英英 | 中级、初级学习英英 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/index.html) |
| [研究社 新編英和活用大辞典](https://www.monokakido.jp/ja/dictionaries/kec/index.html) | 英语活用・搭配 | 38 万用例，按搭配和句型查自然表达 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/kec/index.html) |
| [三省堂 クラウン英語イディオム辞典](https://www.monokakido.jp/ja/dictionaries/scid/index.html) / [句動詞辞典](https://www.monokakido.jp/ja/dictionaries/scpv/index.html) | idiom / phrasal verb | 查英语习语和短语动词 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/index.html) |
| [小学館 オックスフォード 英語類語辞典](https://www.monokakido.jp/ja/dictionaries/soejt/index.html) | 類語 | 日语说明的 Oxford 英语类语资料 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/soejt/index.html) / [Caoimhe](https://drive.proton.me/urls/GH0GV6DMEC#RP55zc2DL8vD) |
| [小学館 オックスフォード 英語コロケーション辞典](https://www.monokakido.jp/ja/dictionaries/soejcd/index.html) | 搭配 | 日语说明的 Oxford 英语搭配资料 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/soejcd/index.html) |
| [研究社 英語の数量表現辞典](https://www.monokakido.jp/ja/dictionaries/gqe/index.html) | 用法・表达 | 数量表达主题辞典，可从日语或主题查英语表达 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/gqe/index.html) |

---

## 韩语

### KO-ZH / 韩中

| 词典 | 说明 | 获取 |
|---|---|---|
| KRDICT 韩中（KO-ZH KRDICT） | 推荐首选。韩国国立国语院《한국어기초사전》（韩国语学习词典）的简体中文版，55,135 个词头，中文释义由国立国语院官方提供；分带例句和不带例句（`no examples`）两个包。v2（2026-12-03）新增的「名词 + 助词缩约」还原要等 Yomitan 后续版本才生效 | [Lyroxide](https://github.com/Lyroxide/yomitan-ko-dic/releases/latest)（文件名 `KO-ZH.KRDICT`） |
| kty-ko-zh | 中文维基词典的韩语词条，开源，体量小、覆盖有限，适合作补充 | <https://yomidevs.github.io/wiktionary-to-yomitan/download/>（源语言 Korean、目标语言 Chinese） |

### 其他韩语词典

| 词典 | 说明 | 获取 |
|---|---|---|
| kty-ko-en | Wiktionary 转换（韩英） | <https://yomidevs.github.io/wiktionary-to-yomitan/download/> |
| Lyroxide 韩语词典 | 韩语多方向词典 | <https://github.com/Lyroxide/yomitan-ko-dic> |
| OPENDICT | 韩语单语 | [Lyroxide](https://github.com/Lyroxide/yomitan-ko-dic/releases) |
| STDICT / 표준국어대사전 | 韩语单语 | [Lyroxide](https://github.com/Lyroxide/yomitan-ko-dic/releases) |
| KRDICT / 한국어기초사전 | 单语/双语基础韩语词典；Lyroxide 版有单语和中、英、日等 11 种外语释义版本 | [Lyroxide](https://github.com/Lyroxide/yomitan-ko-dic/releases) / [jarjumarvin](https://github.com/jarjumarvin/yomichan_krdict) / Shoui（[KO-KO](https://drive.google.com/file/d/1LTP_p0s6z4qxlLk6tfKMkYvJn4E9aZbe/view)、[KO-EN](https://drive.google.com/file/d/1M-opD4HupRENzO_sbTJPsBnqAwV8jRAE/view)） |
| Hanja Dictionary | 韩语汉字词典 | [jarjumarvin](https://github.com/jarjumarvin/yomichan_krdict) / [peldas](https://github.com/peldas/yomitan-dicts#korean-english) |
| Conjugation Dictionary | 韩语活用词典 | [jarjumarvin](https://github.com/jarjumarvin/yomichan_krdict) |
| CC100 Korean | 韩语词频 | [Lyroxide](https://github.com/Lyroxide/yomitan-ko-dic/releases) / [Kuuuube](https://github.com/Kuuuube/yomitan-dictionaries) |
| JP-KR / KR-JP | 社区从 FreeMdict 等来源转换 | [FreeMdict](https://forum.freemdict.com) / Discord / Shoui（[KRDICT KR-JP](https://drive.google.com/file/d/1SHha65hWxuKnOIkA8iCQyZf9Ty2-ngJu/view)、[NAVER KR-JP](https://drive.google.com/file/d/1WPv__l--9_0_byqbE211ZRWcIpHvOVlA/view)） |
| [小学館 韓日・日韓辞典（改訂版）](https://www.monokakido.jp/ja/dictionaries/skj2/index.html) | 韩日・日韩辞典，《朝鮮語辞典》改订新版 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/skj2/index.html) |

---

## 物书堂词典索引

物书堂官网入口：<https://www.monokakido.jp/ja/dictionaries/app/index.html>。下表按内容类型归纳，具体词典请以对应资源页为准。

| 分类 | 词典 | 官网详情页说明 | 获取 |
|---|---|---|---|
| 国語 | [精選版 日本国語大辞典](https://www.monokakido.jp/ja/dictionaries/nds/index.html) / [大辞林４](https://www.monokakido.jp/ja/dictionaries/daijirin2/index.html) / [大辞泉](https://www.monokakido.jp/ja/dictionaries/daijisen2/index.html) | 精選版是大型国語；大辞林、大辞泉是中型国語 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/index.html) |
| 国語 | [旺文社国語辞典 第十二版](https://www.monokakido.jp/ja/dictionaries/oko12/index.html) / [新選国語辞典 第十版](https://www.monokakido.jp/ja/dictionaries/ssko10/index.html) / [岩波 国語辞典 第八版](https://www.monokakido.jp/ja/dictionaries/ik8/index.html) / [明鏡国語辞典 第三版](https://www.monokakido.jp/ja/dictionaries/mk3/index.html) | 小型国語；适合学习、现代语规范、用法和语感查询 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/index.html) |
| 国語 | [三省堂 現代新国語辞典 第七版](https://www.monokakido.jp/ja/dictionaries/gskok7/index.html) / [新明解国語辞典 第八版](https://www.monokakido.jp/ja/dictionaries/smk8/index.html) / [三省堂国語辞典 第八版](https://www.monokakido.jp/ja/dictionaries/sankoku8/index.html) / [使える！ 用字用語辞典 第2版](https://www.monokakido.jp/ja/dictionaries/youjiyougo2/index.html) | 高校教科书密着、畅销国語、时代语、媒体用字用语 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/index.html) |
| アクセント | [NHK 日本語発音アクセント新辞典](https://www.monokakido.jp/ja/dictionaries/nhkaccent2/index.html) | 现代日语发音与声调资料 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/nhkaccent2/index.html) |
| 類語・表現 | [角川類語新辞典](https://www.monokakido.jp/ja/dictionaries/ruigo/index.html) / [日本語シソーラス 類語検索辞典](https://www.monokakido.jp/ja/dictionaries/the2/index.html) / [品格語辞典](https://www.monokakido.jp/ja/dictionaries/hinkaku/index.html) / [無礼語辞典](https://www.monokakido.jp/ja/dictionaries/bureigo/index.html) / [絶賛語辞典](https://www.monokakido.jp/ja/dictionaries/zessango/index.html) / [研究社 日本語コロケーション辞典](https://www.monokakido.jp/ja/dictionaries/kjcl/index.html) | 近义词、言いかえ、褒贬表达、搭配关系 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/index.html) |
| 古語 | [旺文社 古語辞典 第十一版](https://www.monokakido.jp/ja/dictionaries/okg11/index.html) / [三省堂 全訳読解古語辞典 第五版](https://www.monokakido.jp/ja/dictionaries/skogo/index.html) / [旺文社 全訳古語辞典 第五版](https://www.monokakido.jp/ja/dictionaries/kogo3/index.html) | 高校古文、入试与授课、全译古语 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/index.html) |
| 漢和・漢字 | [全訳 漢辞海 第五版](https://www.monokakido.jp/ja/dictionaries/kanjikai5/index.html) / [旺文社漢字典 第四版](https://www.monokakido.jp/ja/dictionaries/kjt/index.html) / [角川新字源 改訂新版](https://www.monokakido.jp/ja/dictionaries/shinjigen2/index.html) / [漢検漢字辞典 第二版](https://www.monokakido.jp/ja/dictionaries/kankenkj2/index.html) / [漢詩創作のための詩語集](https://www.monokakido.jp/ja/dictionaries/shigoshu/index.html) | 汉和、漢文学習、漢検、汉诗创作 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/index.html) |
| 専門用語 | [有斐閣法律学小辞典](https://www.monokakido.jp/ja/dictionaries/ydls6/index.html) / [有斐閣法律用語辞典](https://www.monokakido.jp/ja/dictionaries/ydl/index.html) / [有斐閣 現代心理学辞典](https://www.monokakido.jp/ja/dictionaries/ydp/index.html) | 法律学、法律术语、心理学 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/index.html) |
| 日本語学習 | [日本語文型辞典（英語版）](https://www.monokakido.jp/ja/dictionaries/jgp/index.html) / [日本語文法辞典（基本編）改訂第2版](https://www.monokakido.jp/ja/dictionaries/jgdb/index.html) / [日本語文法辞典（上級編）](https://www.monokakido.jp/ja/dictionaries/jgda/index.html) / [KANJI IN CONTEXT](https://www.monokakido.jp/ja/dictionaries/kic/index.html) | 日本語教育、初级/上级语法、中上级汉字与词汇 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/index.html) |
| 英語 | [研究社 新英和大辞典 第6版](https://www.monokakido.jp/ja/dictionaries/knej/index.html) / [オックスフォード英語類語辞典](https://www.monokakido.jp/ja/dictionaries/soejt/index.html) / [ライトハウス英和辞典 第7版](https://www.monokakido.jp/ja/dictionaries/lh7/index.html) | 英和、類語等；详见上方“英语”专栏 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/index.html) / [Caoimhe](https://drive.proton.me/urls/GH0GV6DMEC#RP55zc2DL8vD) |
| 韓国語 | [小学館 韓日・日韓辞典（改訂版）](https://www.monokakido.jp/ja/dictionaries/skj2/index.html) | 韩日・日韩辞典 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/skj2/index.html) |
| その他 | [プログレッシブ タイ語辞典](https://www.monokakido.jp/ja/dictionaries/thai/index.html) / [研究社 羅和辞典](https://www.monokakido.jp/ja/dictionaries/kelj/index.html) / 仏独伊西葡露各辞典 | 泰语、拉丁语、法德意西葡俄等双语辞典 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/index.html) |

---

## 其他语言

### Wiktionary / Kaikki 通用词典

`wiktionary-to-yomitan` 当前下载页支持非常多源语言，并支持一批目标语言。常见可用方向包括 English、Japanese、Chinese、Korean、German、Spanish、French、Portuguese、Russian、Italian、Indonesian、Thai、Vietnamese、Turkish、Polish、Greek、Dutch 等；也包含大量小语种、古语种与方言。下载入口：<https://yomidevs.github.io/wiktionary-to-yomitan/download/>。

### 欧洲语言

| 语言 | 词典 | 获取 |
|---|---|---|
| 德语 | Wadoku Jiten / Wadoku Daijiten、Duden、PONS、kty-de-en、kty-de-de、JMdict German | [MEGA](https://mega.nz/file/XV5iDYBK#bzfCYOyrPS_c0BgvyFA2ISKpuYg5Iv9ACfKg6pfZCaU)（和独辞典） / [Proton](https://drive.proton.me/urls/15W1X5MVRW#4IxSXZfT8fmN)（Duden・PONS） / [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / [jmdict-yomitan](https://github.com/yomidevs/jmdict-yomitan) / Shoui（[Wadoku 和独大辞典](https://drive.google.com/file/d/1DIFD5bd_ZGURvmq5ZfVluJH6U6gUahOx/view)、[和独辞典](https://drive.google.com/file/d/1H8O_lpUCTvofC_1ISAmYkVE6fpj4CPcq/view)） |
| 西班牙语 | kty-es-en、kty-es-es、DLE/RAE、Oxford Spanish-English、Spanish-English、JMdict Spanish、Spanish Wiktionary Freq、OpenSubs ES Freq | [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / Proton（[RAE・Oxford 等](https://drive.proton.me/urls/15W1X5MVRW#4IxSXZfT8fmN)、[OpenSubs 词频](https://drive.proton.me/urls/X00PZRWG0R#O4eczudoY4Rn)） / <https://github.com/jamesmaa/spanish-wikitionary-freq-dict> |
| 法语 | kty-fr-en、fr-fr、ポケットプログレッシブ仏和・和仏辞典 第3版、和仏辞典オフライン、JP-FR Kotobank/FreeMdict 转换 | [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / uchagikun（[ポケットプログレッシブ](https://drive.google.com/file/d/1Vp1a0p3v2M-xH5McYspIQ3p9zWT9ENwp/view)、[和仏辞典オフライン](https://drive.google.com/file/d/1tt7Rawd_4MVkUeyWFurtBCbslp3tppqz/view)） / [FreeMdict](https://forum.freemdict.com) |
| 葡萄牙语 | kty-pt-en、Priberam、Vicon、OpenSubs PT Freq、現代日葡辞典、プログレッシブ ポルトガル語辞典 | [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / MarvNC（[現代日葡辞典](https://github.com/user-attachments/files/17180970/default.zip)、[プログレッシブ](https://github.com/user-attachments/files/17180971/default.zip)） / Proton（[Priberam](https://drive.proton.me/urls/15W1X5MVRW#4IxSXZfT8fmN)、[Vicon](https://drive.proton.me/urls/3RY82EBQ2M#s7QNTK6lZKtZ)、[OpenSubs 词频](https://drive.proton.me/urls/X00PZRWG0R#O4eczudoY4Rn)） / [FreeMdict](https://forum.freemdict.com) / [Shoui](https://drive.google.com/file/d/1XZEm77qIpWYAHmhYLCv1IZpBWMGGCY_s/view)（現代日葡辞典） |
| 意大利语 | kty-it、JP-IT Kotobank 转换 | [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / Discord |
| 俄语 | OpenRussian、研究社露和辞典、kty-en-ru、kty-ru-ru、Apple EN-RU、JMdict Russian | [ImenaOphelia](https://github.com/ImenaOphelia/openrussian-to-yomitan)（OpenRussian） / [Proton](https://drive.proton.me/urls/XZRWCKDM54#Bnq28tvMixEm)（Apple EN-RU） / [Shoui](https://drive.google.com/file/d/1Ly56xU24WfgsVutf1UMFlX3XvgWjwu2f/view)（研究社露和辞典） / [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / [jmdict-yomitan](https://github.com/yomidevs/jmdict-yomitan) |
| 瑞典语 | kty-sv-en、JMdict Swedish | [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / [jmdict-yomitan](https://github.com/yomidevs/jmdict-yomitan) |
| 荷兰语 | kty-nl、JMdict Dutch | [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / [jmdict-yomitan](https://github.com/yomidevs/jmdict-yomitan) |
| 芬兰语 | wty 支持 Finnish 作为源语言 | [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) |
| 波兰语 / 希腊语 / 土耳其语 / 罗马尼亚语等 | wty 多语言；Migaku 转换中也有 Dexonline、PONS 等 | [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / [Proton](https://drive.proton.me/urls/15W1X5MVRW#4IxSXZfT8fmN)（Migaku 转换） |

### 亚洲 / 中东 / 其他

| 语言 | 词典 | 获取 |
|---|---|---|
| 阿拉伯语 | kty-ar-en；Egyptian/Gulf/MSA/Levantine 等 wty 源语言；深辞海 日本語アラビア語大辞典；Various Language Dictionaries to Arabic | [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / [kaihouguide](https://drive.google.com/drive/folders/1xe0wTHq9BI08lQdouOBLUrKML1abemB5)（各语言→阿拉伯语） / [Shoui](https://drive.google.com/file/d/1GmyTBNknfaM7H4aPafLsphCZYEvCWq50/view)（深辞海） |
| 波斯语 | kty-fa-en、Babylon Farsi、Dehkhoda/Moein | [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / Google Drive |
| 泰语 | kty-th-en、Thai-Thai、Thai-English、JTDIC Thai-Japanese、Mandarin-Thai、Lexitron | [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / [Proton](https://drive.proton.me/urls/E4AW4RQY1C#1vVfvTgN5kBi) / Discord |
| 越南语 | kty-vi-en、stardict-vi、star_nhatviet、JaViDic | <https://github.com/dynamotn/stardict-vi> / [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / Discord |
| 老挝语 | Lao-Lao、Lao-English | [Proton](https://drive.proton.me/urls/MN8VFEQPEM#bRKnaefged8i) |
| 印尼语 | Indonesian-English；wty 支持 Indonesian | [Kamata954](https://github.com/Kamata954/indonesian-yomichan-dictionary) / [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) |
| 蒙古语 | Japanese-Mongolian 日・モ辞典、有无例句两个版本 | [MarvNC](https://github.com/MarvNC/yomichan-dictionaries/raw/master/dl/%5BJP-Mongolian%5D%20Japanese-Mongolian%20%E6%97%A5%E3%83%BB%E3%83%A2%E8%BE%9E%E5%85%B8.zip) |

---
