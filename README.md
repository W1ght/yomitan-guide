# Yomitan 词典指南

> 这份指南整理常见 Yomitan 词典来源、适用场景和推荐组合。部分商业词典只作为来源线索记录，请在拥有正版内容的前提下使用。

---

## 核心入口

| 资源 | 用途 | 链接 |
|---|---|---|
| MarvNC Yomitan Dictionaries | 最重要的综合目录，日语、英语、韩语、其他语言、工具与推荐组合 | <https://github.com/MarvNC/yomitan-dictionaries> |
| MarvNC 字典 Google Drive | MarvNC 当前日语词典实物目录 | <https://drive.google.com/drive/folders/1xURpMJN7HTtSLuVs9ZtIbE7MDRCdoU29> |
| Shoui 词典库 | MarvNC 推荐的旧版、替代版和社区词典入口 | <https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH> |
| uchagikun 词典库 | 图片词典、百科/表现类、覆盖补充词典 | <https://drive.google.com/drive/folders/1CPPAgKzz_PDEb7JUPHGioONTEQg0aCHW> |
| 基于物书堂数据制作的词典库（Caoimhe） | Caoimhe 的物书堂数据转换库，内含可导入 Yomitan 的词典目录；下文「Caoimhe」「Proton」均指此库 | <https://drive.proton.me/urls/GH0GV6DMEC#RP55zc2DL8vD> |
| Shoui 资源页 | 文字版资源入口 | <https://learnjapanese.moe/resources/#dictionaries> |
| Kuuuube Yomitan Dictionaries | JPDB、BCCWJ、H Frequency、JMdict Frequency 等词频 | <https://github.com/Kuuuube/yomitan-dictionaries> |
| Jitendex | 推荐的免费 JP-EN 词典，基于 JMdict 等资料 | <https://jitendex.org> |
| JMdict / JMnedict / KANJIDIC for Yomitan | JMdict 多语言、专名词典、汉字词典，每日构建 | <https://github.com/yomidevs/jmdict-yomitan> |
| Wiktionary to Yomitan / wty | 从 Kaikki/Wiktionary 自动转换多语言词典（原 kaikki-to-yomitan） | <https://github.com/yomidevs/wiktionary-to-yomitan> |
| wty 下载页 | 多语言 Wiktionary 词典下载入口 | <https://yomidevs.github.io/wiktionary-to-yomitan/download/> |
| FreeMdict 论坛 | 词库资源与讨论 | <https://forum.freemdict.com> |
| FreeMdict 云盘 | 词库资源 | <https://cloud.freemdict.com/index.php/s/pgKcDcbSDTCzXCs> |
| Kotobank Dumps | 日语词典资料来源之一 | <https://cloud.freemdict.com/index.php/s/wG4ALG6pyCYb4mo> |
| Yomitan 官方文档 | 使用与格式说明 | <https://yomitan.wiki/> |

---

## 日语词典

### 推荐组合（中文母语者）

在 MarvNC 最小推荐的基础上，把双语部分换成中文释义优先。MarvNC 整理好的 Starter Pack（双语部分是日英）见 [MarvNC 字典目录](https://drive.google.com/drive/folders/1LXMIOoaWASIntlx1w08njNU005lS5lez)，条件允许的话他建议全部都装。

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
| [小学館 中日・日中辞典 第3版](https://www.monokakido.jp/ja/dictionaries/cj3/index.html) | 本格日中・中日辞典，正版仅在物书堂；社区转换版只有中→日方向（`[ZH-JA] 小学館中日辞典 第3版`） | [Monokakido](https://www.monokakido.jp/ja/dictionaries/cj3/index.html) / [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#zh-ja-term-dictionaries) |
| 日汉 MDX 词典 | FreeMdict 论坛有大量日汉、日汉双解 MDX 词典，Yomitan 不能直接导入，可在支持 MDX 的查词工具里用 | <https://forum.freemdict.com> |

### JP-EN / 日英

| 词典 | 说明 | 获取 |
|---|---|---|
| Jitendex | 推荐首选 JP-EN。基于 JMdict 与其他开放数据，格式优于普通 JMdict | <https://jitendex.org> |
| JMdict English | 经典 JP-EN；若用 Jitendex，通常不必再装普通 English JMdict | <https://github.com/yomidevs/jmdict-yomitan/releases/latest> |
| JMdict English with examples | 带 Tatoeba 例句版本 | <https://github.com/yomidevs/jmdict-yomitan/releases/latest/download/JMdict_english_with_examples.zip> |
| JMdict English without proper names | 与 JMnedict 同用时可减少专名重复 | <https://github.com/yomidevs/jmdict-yomitan/releases/latest/download/JMdict_english_without_proper_names.zip> |
| JMdict Forms / JMdict Surface Forms | 只包含变体/写法信息，不含释义；Shoui 库中名为 `JMdict Surface Forms (NEW 漢字使い参考)` | <https://github.com/yomidevs/jmdict-yomitan/releases/latest/download/JMdict_forms.zip> / [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) |
| 研究社 新和英大辞典 第5版 | 高质量 JP-EN，社区常推荐 Bint 版与 epistularum 版互补 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#jp-en-term-dictionaries) / [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) / [FreeMdict](https://forum.freemdict.com) |
| NEW 斎藤和英大辞典 | 大量例句的 JP-EN 词典 | [MarvNC 字典目录](https://drive.google.com/drive/folders/1xURpMJN7HTtSLuVs9ZtIbE7MDRCdoU29) |
| Babylon Japanese-English | 收录组合词变体较多，格式可能不如 Jitendex | <https://github.com/peldas/yomitan-dicts> |
| Onomatoproject | 日英拟声/拟态词资料 | [MarvNC 字典目录](https://drive.google.com/drive/folders/1xURpMJN7HTtSLuVs9ZtIbE7MDRCdoU29) |
| プログレッシブ和英中辞典 | JP-EN，Kotobank/MDX/LogoVista 来源转换 | [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) / Discord / [FreeMdict](https://forum.freemdict.com) |
| 研究社 新英和中辞典 第6版 | EN-JA | <https://forum.freemdict.com/t/topic/7919> |
| プログレッシブ英和中辞典 第5版 | EN-JA，LogoVista 来源转换 | [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) / Discord |
| Apple EN-JA | Apple Dictionary 转换 | Discord / 社区转换 |
| 研究社露和辞典 | Shoui 库中有 `ja-ru` 日俄词典 | [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) |

### JMdict 多语言 / 专名 / 汉字

| 词典 | 说明 | 获取 |
|---|---|---|
| JMnedict | 日语人名、地名、作品名等专名词典；MarvNC 推荐新版本 | <https://github.com/yomidevs/jmdict-yomitan/releases/latest/download/JMnedict.zip> |
| KANJIDIC English | 日语汉字信息 | <https://github.com/yomidevs/jmdict-yomitan/releases/latest/download/KANJIDIC_english.zip> |
| KANJIDIC French / Portuguese / Spanish | 多语言汉字词典 | <https://github.com/yomidevs/jmdict-yomitan/releases/latest> |
| JMdict Dutch / French / German / Hungarian / Russian / Slovenian / Spanish / Swedish | JP 到多语言释义；当前官方 JMdict 多语言列表不含 Portuguese | <https://github.com/yomidevs/jmdict-yomitan/releases/latest> |

### 日日 / 国語 / 专题

| 词典 | 说明 | 获取 |
|---|---|---|
| [小学館 例解学習国語辞典 第十二版](https://www.monokakido.jp/ja/dictionaries/rgko12/index.html) | 小学生・初学者向けの学習国語辞典；MarvNC 也有学習国語旧版 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/rgko12/index.html) / [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) |
| [大辞泉](https://www.monokakido.jp/ja/dictionaries/daijisen2/index.html) | 中型国語辞典。物书堂版约 30.3 万项，另含大辞泉プラス与アクセント音声；社区版需区分第二版、デジタル大辞泉及是否含 pitch / 類語 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/daijisen2/index.html) / [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) / [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) |
| デジタル大辞泉 | 小学館大辞泉的数字版国語辞典；与物书堂“大辞泉”及社区“大辞泉 第二版”转换版需区分 | [MarvNC 字典目录](https://drive.google.com/drive/folders/1xURpMJN7HTtSLuVs9ZtIbE7MDRCdoU29) |
| [大辞林 第三/四版](https://www.monokakido.jp/ja/dictionaries/daijirin2/index.html) | 中型国語辞典。第四版书籍约 25.1 万项，物书堂“大辞林 4.0”约 26.96 万项 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/daijirin2/index.html) / [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) / [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) |
| 広辞苑 第六/七版 | 中型国語辞典。百科项与古语覆盖强，适合查现代语、古典语和百科性词条 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) / [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) |
| [新選国語辞典 第十版](https://www.monokakido.jp/ja/dictionaries/ssko10/index.html) | 小型国語辞典。面向中学生到社会人，适合基础查词和学习过渡 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/ssko10/index.html) / [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) |
| [岩波 国語辞典 第八版](https://www.monokakido.jp/ja/dictionaries/ik8/index.html) | 小型国語辞典。重视现代日语的规范性和语义说明 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/ik8/index.html) / [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) |
| [三省堂国語辞典 第七/八版](https://www.monokakido.jp/ja/dictionaries/sankoku8/index.html) | 小型国語辞典。第八版约 8.4 万项，新语、现代用法和アクセント标示较强 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/sankoku8/index.html) / [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) / [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) |
| [新明解国語辞典 第五/七/八版](https://www.monokakido.jp/ja/dictionaries/smk8/index.html) | 小型国語辞典。第八版约 7.9 万项，语释风格鲜明，全部见出带アクセント；部分社区版本含声调 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/smk8/index.html) / [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) / [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) |
| [明鏡国語辞典 第二/三版](https://www.monokakido.jp/ja/dictionaries/mk3/index.html) | 小型国語辞典。第三版约 7.3 万项，重视误用、用法、语感和言い換え | [Monokakido](https://www.monokakido.jp/ja/dictionaries/mk3/index.html) / [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) / [Caoimhe](https://drive.proton.me/urls/GH0GV6DMEC#RP55zc2DL8vD) |
| [旺文社国語辞典 第十一/十二版](https://www.monokakido.jp/ja/dictionaries/oko12/index.html) | 小型国語辞典。第十二版约 8.5 万项，用例、汉字项、古语・和歌・俳句等学习资料较充实 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/oko12/index.html) / [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) / [Caoimhe](https://drive.proton.me/urls/GH0GV6DMEC#RP55zc2DL8vD) |
| [精選版 日本国語大辞典](https://www.monokakido.jp/ja/dictionaries/nds/index.html) | 大型国語辞典。约 30 万项、约 30 万用例，重视文献实例和语史 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/nds/index.html) / [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) / [FreeMdict](https://forum.freemdict.com) |
| 実用日本語表現辞典 | 网络用语、新词、惯用表达，强烈推荐 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) |
| Pixiv / PixivLight | 同人、网络流行语、百科词条；PixivLight 更轻 | <https://github.com/MarvNC/pixiv-yomitan/releases> |
| niconico-pixiv Terms | niconico / Pixiv 相关词条 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) |
| JA Wikipedia | 日语维基百科条目词典 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) |
| JA Wikipedia Proper Nouns | 日语维基专名 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) |
| 日本語俗語辞書 / Living Japanese Slang / ネット用語辞典「ネット王子」 | 俗语、口语与网络用语 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) / [uchagikun](https://drive.google.com/drive/folders/1CPPAgKzz_PDEb7JUPHGioONTEQg0aCHW) |
| surasura Onomatopoeia | 拟声/拟态词，含解释与例句 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) |
| OnoMangaStrip | 漫画语境的拟声/拟态词资料；uchagikun 库中可见 | [uchagikun](https://drive.google.com/drive/folders/1CPPAgKzz_PDEb7JUPHGioONTEQg0aCHW) |
| 擬音語・擬態語辞典 | 拟声/拟态词专项 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) |
| [旺文社 古語辞典 第十一版](https://www.monokakido.jp/ja/dictionaries/okg11/index.html) / [三省堂 全訳読解古語辞典 第五版](https://www.monokakido.jp/ja/dictionaries/skogo/index.html) / [旺文社 全訳古語辞典 第五版](https://www.monokakido.jp/ja/dictionaries/kogo3/index.html) / Weblio 古語辞典 | 古語辞典。高校古文、入试、授课和全译读解用途 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/index.html) / [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) |
| 故事ことわざの辞典 / 故事・ことわざ・慣用句オンライン | 谚语、典故、惯用句 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) / [uchagikun](https://drive.google.com/drive/folders/1CPPAgKzz_PDEb7JUPHGioONTEQg0aCHW) |
| 新明解四字熟語辞典 / 学研四字熟語辞典 / 漢検四字熟語辞典 / 四字熟語データバンク / 四字熟語の百科事典 / 福島みんなの四字熟語・故事成語 | 四字熟语、故事成语 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) / [uchagikun](https://drive.google.com/drive/folders/1CPPAgKzz_PDEb7JUPHGioONTEQg0aCHW) / Discord / [FreeMdict](https://forum.freemdict.com) |
| 使い方の分かる 類語例解辞典 | 用法/近义词辨析，MarvNC 推荐给初学者 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) |
| [角川類語新辞典](https://www.monokakido.jp/ja/dictionaries/ruigo/index.html) | 類語辞典。用于近义词辨析和文章表达 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/ruigo/index.html) |
| [日本語シソーラス 類語検索辞典](https://www.monokakido.jp/ja/dictionaries/the2/index.html) | 類語検索辞典。约 33 万语句，适合“找词” | [Monokakido](https://www.monokakido.jp/ja/dictionaries/the2/index.html) |
| [品格語辞典](https://www.monokakido.jp/ja/dictionaries/hinkaku/index.html) / [無礼語辞典](https://www.monokakido.jp/ja/dictionaries/bureigo/index.html) / [絶賛語辞典](https://www.monokakido.jp/ja/dictionaries/zessango/index.html) | 言いかえ与表达辅助；分别面向得体表达、失礼表达提醒和赞美表达 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/index.html) |
| [研究社 日本語コロケーション辞典](https://www.monokakido.jp/ja/dictionaries/kjcl/index.html) | 日语搭配词典，查自然共起和惯用组合 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/kjcl/index.html) |
| [使える！ 用字用語辞典 第2版](https://www.monokakido.jp/ja/dictionaries/youjiyougo2/index.html) | 用字用语词典，面向媒体写作和标准表记 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/youjiyougo2/index.html) |
| [合本俳句歳時記 第五版](https://www.monokakido.jp/ja/dictionaries/ghs5/index.html) | 俳句歳時記，查季语和例句 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/ghs5/index.html) |
| Goo Thesaurus / Goo Dialect Dictionary | 类语与方言 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) |
| 全国方言辞典 / Weblio大阪弁 | 方言 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) / [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) / [uchagikun](https://drive.google.com/drive/folders/1CPPAgKzz_PDEb7JUPHGioONTEQg0aCHW) |
| 新語時事用語辞典 | 新词、时事词 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) |
| IMIDASの日本語辞典 | 时事/现代词语资料 | [uchagikun](https://drive.google.com/drive/folders/1CPPAgKzz_PDEb7JUPHGioONTEQg0aCHW) |
| コトバの意味辞典 / gimon-sukkiri.jp | 轻量解释类网站资料 | [uchagikun](https://drive.google.com/drive/folders/1CPPAgKzz_PDEb7JUPHGioONTEQg0aCHW) |
| Kanjipedia 同訓異義 | 同训异义辨析 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) |
| Gogen Yurai | 语源资料 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) |
| 複合語起源 / 違い・語源辞典オンライン | 复合词起源、差异与语源资料 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) / [uchagikun](https://drive.google.com/drive/folders/1CPPAgKzz_PDEb7JUPHGioONTEQg0aCHW) |
| 対義語辞典オンライン / 類語辞典オンライン / 数え方辞典オンライン | 反义词、近义词、计数方式 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) |
| Jitenon 系列 | 四字熟语、故事/谚语/惯用句、国語在线资料 | <https://yoji.jitenon.jp/> / <https://kotowaza.jitenon.jp/> / <https://kokugo.jitenon.jp/> |
| 現代国語例解辞典 第五版 | 用例、表格和语境说明丰富 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) |
| [三省堂 現代新国語辞典 第七版](https://www.monokakido.jp/ja/dictionaries/gskok7/index.html) | 小型国語辞典。高校教科书密着型，适合高中学习场景；uchagikun 覆盖补充库中可见 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/gskok7/index.html) / [uchagikun](https://drive.google.com/drive/folders/1CPPAgKzz_PDEb7JUPHGioONTEQg0aCHW) |
| [漢検漢字辞典 第二版](https://www.monokakido.jp/ja/dictionaries/kankenkj2/index.html) | 汉检官方汉字辞典，带检定级数 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/kankenkj2/index.html) / [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) |
| [旺文社漢字典 第四版](https://www.monokakido.jp/ja/dictionaries/kjt/index.html) / [角川新字源 改訂新版](https://www.monokakido.jp/ja/dictionaries/shinjigen2/index.html) / 漢字源 | 汉和・汉字词典。旺文社偏漢文学習，角川新字源偏权威汉和；漢字源见社区库 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/index.html) / [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) |
| [有斐閣法律学小辞典](https://www.monokakido.jp/ja/dictionaries/ydls6/index.html) / [有斐閣法律用語辞典](https://www.monokakido.jp/ja/dictionaries/ydl/index.html) / 南山堂医学大辞典 / [有斐閣現代心理学辞典](https://www.monokakido.jp/ja/dictionaries/ydp/index.html) | 法律、医学、心理学专业词典 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/index.html) / [MarvNC Drive](https://drive.google.com/drive/folders/1xURpMJN7HTtSLuVs9ZtIbE7MDRCdoU29) |
| きっずジャポニカ 新版 | 儿童/百科类资料 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) / [uchagikun](https://drive.google.com/drive/folders/1CPPAgKzz_PDEb7JUPHGioONTEQg0aCHW) |
| TMW Club v2 / ポケモン図鑑 / 全市区町村辞典 / ウェブ検索_Light | 图片/百科/检索辅助类词典 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#japanese-monolingual-dictionaries) / [uchagikun](https://drive.google.com/drive/folders/1CPPAgKzz_PDEb7JUPHGioONTEQg0aCHW) |

### 语法

| 词典 | 说明 | 获取 |
|---|---|---|
| DoJG / 日本語文法辞典全集 | 经典日语语法词典。网站 rip 版可能缺图，MDX / Monokakido 来源可能更完整 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#grammar-dictionaries) / [FreeMdict](https://forum.freemdict.com) |
| dojg-consolidated-v1_01 | MarvNC starter pack 推荐语法词典 | [MarvNC 字典目录](https://drive.google.com/drive/folders/1xURpMJN7HTtSLuVs9ZtIbE7MDRCdoU29) |
| 日本語文型辞典 | Antimony 制作的 jp-only 文型词典；日本語文型辞典（英語版）は日本語教育向け | <https://github.com/HuangAntimony/Nihongo-Bunkei-Jiten> / [Monokakido](https://www.monokakido.jp/ja/dictionaries/index.html) |
| [日本語文法辞典（基本編）改訂第2版](https://www.monokakido.jp/ja/dictionaries/jgdb/index.html) / [日本語文法辞典（上級編）](https://www.monokakido.jp/ja/dictionaries/jgda/index.html) | 日本语学习文法书；基本編讲初级文法，上級編讲高级文法 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/index.html) / [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) |
| [KANJI IN CONTEXT](https://www.monokakido.jp/ja/dictionaries/kic/index.html) | 中上级日语学习者用汉字・词汇资料 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/kic/index.html) |
| Handbook of Japanese Grammar | Shoui 语法目录中可见 | [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) |
| どんなときどう使う 日本語表現文型辞典 | aiko-tanaka Grammar Dictionaries 中列出 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#grammar-dictionaries) / [aiko-tanaka](https://github.com/aiko-tanaka/Grammar-Dictionaries) |
| 毎日のんびり日本語教師 | 语法解释资料 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#grammar-dictionaries) / [aiko-tanaka](https://github.com/aiko-tanaka/Grammar-Dictionaries) |
| 絵でわかる日本語 | 语法解释资料 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#grammar-dictionaries) / [aiko-tanaka](https://github.com/aiko-tanaka/Grammar-Dictionaries) |
| JLPT 文法解説まとめ | JLPT 语法资料 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#grammar-dictionaries) / [aiko-tanaka](https://github.com/aiko-tanaka/Grammar-Dictionaries) |
| Bunpro Grammar | 从 Bunpro 整理的语法词典 | Discord / [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#grammar-dictionaries) |

### Pitch Accent

| 词典 | 说明 | 获取 |
|---|---|---|
| [NHK 日本語発音アクセント新辞典](https://www.monokakido.jp/ja/dictionaries/nhkaccent2/index.html) / NHK 2016 | 标准发音・アクセント辞典；社区常推荐 NHK 2016 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/nhkaccent2/index.html) / [MarvNC](https://github.com/MarvNC/yomitan-dictionaries) / Google Drive |
| アクセント辞典 v2 | NHK + 新明解混合数据 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries) |
| 大辞泉 第二版 / Daijisen Pitch | 大辞泉数据中的声调信息，可用独立 pitch dict 或集成版 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries) |
| 新明解 第七/八版 Pitch | 新明解声调数据 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries) / [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) |
| 三省堂第八版 Pitch / 大辞林第四版 Pitch | Shoui pitch 目录中可见的独立声调词典 | [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) |
| Counters & Suffixes / Kanjium 2 / kotu_pitch | 计数词后缀、Kanjium、kotu 声调资料 | [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) |
| Wadoku Pitch | 从 Wadoku 提取的声调资料 | Discord |
| Kansai Pitch | 关西方言声调 | Discord / MediaFire |
| NHK 1998 | 较旧，社区常建议优先 2016 | 旧资源 |

### 日语词频

| 词典 | 说明 | 获取 |
|---|---|---|
| JPDB v2.2 Frequency Kana | Kuuuube 推荐版，显示词频与假名写法频率 | <https://github.com/Kuuuube/yomitan-dictionaries> |
| JPDB v2.2 Kana Display Only | 适合作为排序词频，假名频率只显示不参与内部排序 | <https://github.com/Kuuuube/yomitan-dictionaries> |
| BCCWJ SUW LUW Combined | Kuuuube 组合版，节省弹窗空间 | <https://github.com/Kuuuube/yomitan-dictionaries> |
| H Frequency | 13,000 个语音作品脚本语料，成人向作品偏置，小语料 | <https://github.com/Kuuuube/yomitan-dictionaries> |
| JMdict Frequency | 基于 JMdict news tags，Kuuuube 明确不推荐，仅作参考 | <https://github.com/Kuuuube/yomitan-dictionaries> |
| Jiten Freq | jiten.moe 词频，覆盖大；有 Global 总表和动画、日剧、漫画、电影等分媒体词频，另有汉字词频 | <https://jiten.moe/frequency-dictionaries> |
| Jiten Anime | 动画向 Jiten 词频，官网分媒体词频中也有 | [jiten.moe](https://jiten.moe/frequency-dictionaries) / [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) |
| CC100 | 网页语料词频 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#term-frequency) / [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) |
| BCCWJ | 均衡语料库词频 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#term-frequency) |
| Innocent Ranked | Innocent corpus 词频 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#term-frequency) |
| Innocent Corpus | 显示出现次数的 Innocent corpus 版本 | [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) |
| Aozora Bunko Jukugo Frequency | 青空文库熟语词频 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#term-frequency) |
| Monodicts 206k | 单语词典覆盖/词频资料 | [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) |
| TMW Discord Ranks | TheMoeWay Discord 排名资料 | [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) |
| jpDicts Frequencies | 从多部词典抽出的词频/覆盖资料 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#term-frequency) |
| YouTube Frequency Dictionaries | 按频道类别分组，如 News、Gaming、Education、Comedy 等 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#term-frequency) |
| Corpus of Everyday Japanese Conversation | 日常会话语料 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#term-frequency) |
| Corpus of Spontaneous Japanese | 自发话语语料 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#term-frequency) |
| NINJAL Web Japanese Corpus | 国研网页语料 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#term-frequency) |
| Shoui Misc Frequency | Anime & J-drama、Narou、Novels、VN v2、Wikipedia v2 等 | [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) |
| OhTalkWho Frequency | Netflix、Top 100 Shonen、Novel 5k、Visual Novels、JLPT tags 等 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#term-frequency) |
| Anacreon Frequency | VN、Narou、BCCWJ2 等 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#term-frequency) |
| Leipzig Corpora | 多语言新闻/网页语料词频 | <https://github.com/StefanVukovic99/leipzig-to-yomitan> |

### Kanji / 字形 / 汉字信息

| 词典 | 说明 | 获取 |
|---|---|---|
| KANJIDIC | EDRDG 汉字信息，多语言版本见 jmdict-yomitan | <https://github.com/yomidevs/jmdict-yomitan> |
| Wiktionary Kanji | 日语维基词典汉字资料：音读类别、字源、异体字等 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#kanji) |
| JPDB Kanji | 常见词例、分解、汉检级别、旧字体/新字体等 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#kanji) |
| TheKanjiMap | 部首、分解、包含关系、音符提示；MarvNC README 评价分解比 JPDB 更准确 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#kanji) |
| Kanji Jitenon Online | 在线汉字资料转换 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#kanji) |
| [全訳 漢辞海 第五版](https://www.monokakido.jp/ja/dictionaries/kanjikai5/index.html) | 汉和辞典，面向高中生到中国研究者 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/kanjikai5/index.html) |
| [漢詩創作のための詩語集](https://www.monokakido.jp/ja/dictionaries/shigoshu/index.html) | 汉诗创作用詩語集 | [Monokakido](https://www.monokakido.jp/ja/dictionaries/shigoshu/index.html) |
| TISMKANJI / TENKANJI | MarvNC / Shoui / uchagikun 库中可见的汉字资料 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#kanji) / [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) / [uchagikun](https://drive.google.com/drive/folders/1CPPAgKzz_PDEb7JUPHGioONTEQg0aCHW) |
| 漢字林 / kanjiDictCOPE | Shoui / MarvNC Drive 中可见的汉字资料 | [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) / [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#kanji) |
| mozc Kanji Variants | 异体字、旧字体、俗字、正字等 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#kanji) |
| jitai | 字体/异体字相关 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#kanji) |
| Aozora / Innocent / Wikipedia / JPDB Kanji Frequency | 汉字频率 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#kanji) |

---

## 英语

### 开源词典包（推荐起步）

[English Yomitan 词典包](https://github.com/W1ght/english-yomitan)：面向中文母语者整理的开源英语词典，Yomitan 和 Fushi 都能直接导入，在 [Releases](https://github.com/W1ght/english-yomitan/releases/latest) 下载 zip，不用解压。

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

推荐组合：词频各取一本（综合 wordfreq、口语 OpenSubtitles2018、书面 BNC 或 Google 图书、短语 Ngram 短语）＋考试分级；释义按「英英学习型 → ECDICT / wty-en-zh → wty-en-en」排列，wty-en-en 收词最全但最啰嗦，放最后兜底。英语短语较长，建议把扫描长度从默认 16 调到 32。

### 英英 / 英汉 / 其他来源

| 词典 | 类型 | 说明 | 获取 |
|---|---|---|---|
| OALD（Seth 版） | 英英 | 牛津高阶，Seth 制作；解压后按说明使用 | [MarvNC English-English](https://github.com/MarvNC/yomitan-dictionaries#english-english) |
| OALD10 | 英英 / 英汉 | 牛津高阶第 10 版转换脚本，需自备原词典 | <https://github.com/shoujocyber/OALD10-Yomitan-Converter> |
| LDOCE5++ | 英英 / 英汉 | 朗文当代第 5 版增强版转换 | <https://github.com/zitons/LDOCE5pp-EnCn-for-Yomitan> |
| Umbrella 英英合集 | 英英 / 词频 | Macmillan、New Oxford American、Cambridge、Longman、Wordset 及 FLT 词频 | [MarvNC Google Drive](https://drive.google.com/drive/folders/1APj14ap2yMv0WZvSCEGJq9jfMUpZy6Ao) |
| Kaikki / Wiktionary English | 英英 / 英汉 | wty 原版，覆盖词形、词源、派生和多义项；噪声跳转较多，可改用上面的清理版 | <https://yomidevs.github.io/wiktionary-to-yomitan/download/> |
| ejdict | EN-JA | 轻量 EN-JA 开源词典 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#english-english) / 社区转换 |
| Apple EN-JA / EN-PT / EN-RU | 双语 | Apple Dictionary 来源转换，双语方向按文件名区分 | Discord / [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#english-english) / 社区转换 |
| 其他英语词频 | 词频 | COCA、CC100、Leipzig 等英文语料 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#english-english) / [Kuuuube](https://github.com/Kuuuube/yomitan-dictionaries) / [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) |

### 英和 / 物书堂

| 词典 | 类型 | 说明 | 获取 |
|---|---|---|---|
| [ウィズダム英和・和英辞典（第4版／第3版）](https://www.monokakido.jp/ja/dictionaries/wisdom3/index.html) | 英和・和英 | 学习型英和・和英，重视语法、语法搭配和自然表达 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/wisdom3/index.html) |
| [ジーニアス英和・和英辞典（第6版／第3版）](https://www.monokakido.jp/ja/dictionaries/g6/index.html) | 英和・和英 | 经典学习英和・和英，适合日语母语者系统查英语 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/g6/index.html) |
| [オーレックス英和・和英辞典（第3版／第2版）](https://www.monokakido.jp/ja/dictionaries/olex3/index.html) | 英和・和英 | 高中到大学入试、写作和发信用学习辞典 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/olex3/index.html) |
| [ライトハウス英和辞典（第7版）](https://www.monokakido.jp/ja/dictionaries/lh7/index.html) | 英和 | 学习英和，强调发信、语法和语法搭配 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/lh7/index.html) / [Proton](https://drive.proton.me/urls/GH0GV6DMEC#RP55zc2DL8vD) |
| [コンパスローズ英和辞典](https://www.monokakido.jp/ja/dictionaries/kcej/index.html) | 英和 | 面向阅读和用法理解的学习英和 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/kcej/index.html) |
| [コンパスローズ和英ライティング辞典](https://www.monokakido.jp/ja/dictionaries/crje/index.html) | 和英写作 | 和英写作・表达模板辞典，适合造句和英文写作 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/crje/index.html) |
| [ベーシックジーニアス英和辞典（第3版）](https://www.monokakido.jp/ja/dictionaries/bg3/index.html) | 英和 | 基础学习英和，适合初中级英语学习者 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/bg3/index.html) |
| [エースクラウン英和辞典（第4版）](https://www.monokakido.jp/ja/dictionaries/ace4/index.html) | 英和 | 面向读、听、说、写的基础学习英和 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/ace4/index.html) |
| [ジーニアス英和大辞典](https://www.monokakido.jp/ja/dictionaries/gdai/index.html) | 英和大辞典 | 大型英和，适合深入查义、例证和专业词 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/gdai/index.html) |
| [研究社 新英和大辞典 第6版](https://www.monokakido.jp/ja/dictionaries/knej/index.html) | 英和大辞典 | 大型英和，语义和用例覆盖广 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/knej/index.html) / [Proton](https://drive.proton.me/urls/GH0GV6DMEC#RP55zc2DL8vD) |
| [研究社 新和英大辞典](https://www.monokakido.jp/ja/dictionaries/knje/index.html) | 和英大辞典 | 大型和英，适合日英翻译和写作 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/knje/index.html) / [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#english-japanese) / [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) |
| [研究社 リーダーズ英和辞典 + リーダーズ・プラス](https://www.monokakido.jp/ja/dictionaries/readers/index.html) | 英和 | 阅读向英和，覆盖新闻、文学、专业和固有名词 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/readers/index.html) |
| [小学館 ランダムハウス英和大辞典（第2版）](https://www.monokakido.jp/ja/dictionaries/rhej/index.html) | 英和大辞典 | 大型英和，约 32.4 万项 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/rhej/index.html) |
| [オックスフォード現代英英辞典（第10版）](https://www.monokakido.jp/ja/dictionaries/oald10/index.html) | 英英 | OALD 学习英英，适合中高级英语学习者 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/oald10/index.html) |
| [オックスフォード現代英英和辞典（第10版）](https://www.monokakido.jp/ja/dictionaries/oalejd/index.html) | 英英和 | OALD 加日语译文，适合从英和过渡到英英 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/oalejd/index.html) |
| [オックスフォード アカデミック英英辞典](https://www.monokakido.jp/ja/dictionaries/oldae/index.html) | 学术英英 | 学术英语阅读和写作向英英 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/oldae/index.html) |
| [Oxford Learner’s Thesaurus](https://www.monokakido.jp/ja/dictionaries/olt/index.html) | 英英類語 | 学习者用英英类语，适合辨析近义词 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/olt/index.html) |
| [Oxford Collocations Dictionary](https://www.monokakido.jp/ja/dictionaries/ocd/index.html) | 英英搭配 | 英语搭配词典，查自然共起和写作搭配 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/ocd/index.html) |
| [Practical English Usage](https://www.monokakido.jp/ja/dictionaries/peu4/index.html) | 英文法・用法 | 英语语法和易错用法参考 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/peu4/index.html) |
| [Collins English Dictionary with Thesaurus 2024](https://www.monokakido.jp/ja/dictionaries/ced24/index.html) | 英英・類語 | 本格英英加 thesaurus，20 万以上见出 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/ced24/index.html) |
| [コウビルド英英辞典（第10版）](https://www.monokakido.jp/ja/dictionaries/ccab23/index.html) | 英英 | COBUILD 上级学习英英，释义句式自然 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/ccab23/index.html) |
| [コウビルド英英辞典（米語版 第3版）](https://www.monokakido.jp/ja/dictionaries/ccaa23/index.html) | 英英 | COBUILD 美语版上级学习英英 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/ccaa23/index.html) |
| [コウビルド英英和辞典（米語版 2023）](https://www.monokakido.jp/ja/dictionaries/ccaj23/index.html) | 英英和 | 面向日语使用者的 COBUILD 学习英英 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/ccaj23/index.html) |
| [コウビルド中級英英辞典（第5版）](https://www.monokakido.jp/ja/dictionaries/ccib23/index.html) / [初級英英辞典（第4版）](https://www.monokakido.jp/ja/dictionaries/ccpb23/index.html) | 英英 | 中级、初级学习英英 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/index.html) |
| [研究社 新編英和活用大辞典](https://www.monokakido.jp/ja/dictionaries/kec/index.html) | 英语活用・搭配 | 38 万用例，按搭配和句型查自然表达 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/kec/index.html) |
| [三省堂 クラウン英語イディオム辞典](https://www.monokakido.jp/ja/dictionaries/scid/index.html) / [句動詞辞典](https://www.monokakido.jp/ja/dictionaries/scpv/index.html) | idiom / phrasal verb | 查英语习语和短语动词 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/index.html) |
| [小学館 オックスフォード 英語類語辞典](https://www.monokakido.jp/ja/dictionaries/soejt/index.html) | 類語 | 日语说明的 Oxford 英语类语资料 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/soejt/index.html) / [Proton](https://drive.proton.me/urls/GH0GV6DMEC#RP55zc2DL8vD) |
| [小学館 オックスフォード 英語コロケーション辞典](https://www.monokakido.jp/ja/dictionaries/soejcd/index.html) | 搭配 | 日语说明的 Oxford 英语搭配资料 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/soejcd/index.html) |
| [研究社 英語の数量表現辞典](https://www.monokakido.jp/ja/dictionaries/gqe/index.html) | 用法・表达 | 数量表达主题辞典，可从日语或主题查英语表达 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/gqe/index.html) |

---

## 韩语

| 词典 | 说明 | 获取 |
|---|---|---|
| kty-ko-en / kty-ko-zh | Wiktionary 转换 | <https://yomidevs.github.io/wiktionary-to-yomitan/download/> |
| Lyroxide 韩语词典 | 韩语多方向词典 | <https://github.com/Lyroxide/yomitan-ko-dic> |
| OPENDICT | 韩语单语 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#korean) |
| STDICT / 표준국어대사전 | 韩语单语 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#korean) |
| KRDICT / 한국어기초사전 | 单语/双语基础韩语词典 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#korean) |
| Hanja Dictionary | 韩语汉字词典 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#korean) |
| Conjugation Dictionary | 韩语活用词典 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#korean) |
| CC100 Korean | 韩语词频 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#korean) / [Kuuuube](https://github.com/Kuuuube/yomitan-dictionaries) |
| JP-KR / KR-JP | 社区从 FreeMdict 等来源转换 | [FreeMdict](https://forum.freemdict.com) / Discord |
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
| 英語 | [研究社 新英和大辞典 第6版](https://www.monokakido.jp/ja/dictionaries/knej/index.html) / [オックスフォード英語類語辞典](https://www.monokakido.jp/ja/dictionaries/soejt/index.html) / [ライトハウス英和辞典 第7版](https://www.monokakido.jp/ja/dictionaries/lh7/index.html) | 英和、類語等；详见上方“英语”专栏 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/index.html) / [Proton](https://drive.proton.me/urls/GH0GV6DMEC#RP55zc2DL8vD) |
| 韓国語 | [小学館 韓日・日韓辞典（改訂版）](https://www.monokakido.jp/ja/dictionaries/skj2/index.html) | 韩日・日韩辞典 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/skj2/index.html) |
| その他 | [プログレッシブ タイ語辞典](https://www.monokakido.jp/ja/dictionaries/thai/index.html) / [研究社 羅和辞典](https://www.monokakido.jp/ja/dictionaries/kelj/index.html) / 仏独伊西葡露各辞典 | 泰语、拉丁语、法德意西葡俄等双语辞典 | [Monokakido 官网详情](https://www.monokakido.jp/ja/dictionaries/index.html) |

---

## 其他语言

### Wiktionary / Kaikki 通用词典

`wiktionary-to-yomitan` 当前下载页支持非常多源语言，并支持一批目标语言。常见可用方向包括 English、Japanese、Chinese、Korean、German、Spanish、French、Portuguese、Russian、Italian、Indonesian、Thai、Vietnamese、Turkish、Polish、Greek、Dutch 等；也包含大量小语种、古语种与方言。下载入口：<https://yomidevs.github.io/wiktionary-to-yomitan/download/>。

### 欧洲语言

| 语言 | 词典 | 获取 |
|---|---|---|
| 德语 | Wadoku Jiten / Wadoku Daijiten、Duden、PONS、kty-de-en、kty-de-de、JMdict German | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#other) / [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / [jmdict-yomitan](https://github.com/yomidevs/jmdict-yomitan) |
| 西班牙语 | kty-es-en、kty-es-es、DLE/RAE、Oxford Spanish-English、Spanish-English、JMdict Spanish、Spanish Wiktionary Freq、OpenSubs ES Freq | [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#other) / <https://github.com/jamesmaa/spanish-wikitionary-freq-dict> |
| 法语 | kty-fr-en、fr-fr、ポケットプログレッシブ仏和・和仏辞典 第3版、和仏辞典オフライン、JP-FR Kotobank/FreeMdict 转换 | [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#french-japanese) / [uchagikun](https://drive.google.com/drive/folders/1CPPAgKzz_PDEb7JUPHGioONTEQg0aCHW) / [FreeMdict](https://forum.freemdict.com) |
| 葡萄牙语 | kty-pt-en、Priberam、Vicon、OpenSubs PT Freq、現代日葡辞典、プログレッシブ ポルトガル語辞典 | [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#other) / [FreeMdict](https://forum.freemdict.com) |
| 意大利语 | kty-it、JP-IT Kotobank 转换 | [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / Discord |
| 俄语 | OpenRussian、研究社露和辞典、kty-en-ru、kty-ru-ru、Apple EN-RU、JMdict Russian | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#russian) / [Shoui](https://drive.google.com/drive/folders/1tTdLppnqMfVC5otPlX_cs4ixlIgjv_lH) / [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / [jmdict-yomitan](https://github.com/yomidevs/jmdict-yomitan) |
| 瑞典语 | kty-sv-en、JMdict Swedish | [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / [jmdict-yomitan](https://github.com/yomidevs/jmdict-yomitan) |
| 荷兰语 | kty-nl、JMdict Dutch | [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / [jmdict-yomitan](https://github.com/yomidevs/jmdict-yomitan) |
| 芬兰语 | wty 支持 Finnish 作为源语言 | [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) |
| 波兰语 / 希腊语 / 土耳其语 / 罗马尼亚语等 | wty 多语言；Migaku 转换中也有 Dexonline、PONS 等 | [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#other) |

### 亚洲 / 中东 / 其他

| 语言 | 词典 | 获取 |
|---|---|---|
| 阿拉伯语 | kty-ar-en；Egyptian/Gulf/MSA/Levantine 等 wty 源语言；深辞海 日本語アラビア語大辞典；Various Language Dictionaries to Arabic | [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#arabic) |
| 波斯语 | kty-fa-en、Babylon Farsi、Dehkhoda/Moein | [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#other) / Google Drive |
| 泰语 | kty-th-en、Thai-Thai、Thai-English、JTDIC Thai-Japanese、Mandarin-Thai、Lexitron | [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#thai) / Discord |
| 越南语 | kty-vi-en、stardict-vi、star_nhatviet、JaViDic | <https://github.com/dynamotn/stardict-vi> / [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / Discord |
| 老挝语 | Lao-Lao、Lao-English | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#lao) |
| 印尼语 | Indonesian-English；wty 支持 Indonesian | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#indonesian-english) / [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) |
| 蒙古语 | Japanese-Mongolian 日・モ辞典、有无例句两个版本 | [MarvNC](https://github.com/MarvNC/yomitan-dictionaries#other) |

---
