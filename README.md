# Yomitan 词典指南

> 这份指南整理了常见 Yomitan 词典的来源与特性，「获取」一栏尽量直接链接至词典文件。部分商业词典仅记录来源线索，请在拥有正版内容的前提下使用。

内容主要整理自 [MarvNC](https://github.com/MarvNC/yomitan-dictionaries)、[Shoui](https://learnjapanese.moe/resources/#dictionaries)、[Kuuuube](https://github.com/Kuuuube/yomitan-dictionaries)、[Wiktionary to Yomitan](https://github.com/yomidevs/wiktionary-to-yomitan) 和 [FreeMdict](https://forum.freemdict.com)。Yomitan 的安装与用法见[官方文档](https://yomitan.wiki/)。

**一次下载全部**：本指南作者转换与修订的词典（英语释义、搭配、近义词、语法、词频分级、英和、离线发音库，以及日语国语辞典、类语搭配、语法与离线发音库）均收录在 [Google Drive 合集](https://drive.google.com/drive/folders/1ucvvalYgDn5AegyNVA6SxmdQCInIAYF9)，按用途分好文件夹，支持整夹一键打包下载。每个 zip 包均内置 GitHub 更新地址，导入后在 Yomitan 词典列表中点击「Check for updates」（Fushi 中为「检查更新」）即可直接从 GitHub 获取新版，无需再返回网盘查找。

---

## 日语词典

**本指南的物书堂日语版**：[monokakido-yomitan](https://github.com/W1ght/monokakido-yomitan) 从物书堂（Monokakido）App 数据重新转换了 11 本词典，涵盖新明解第 8 版、岩波第 8 版、新選第 10 版、現代新国語第 7 版、精選版 日本国語大辞典、角川類語新辞典、研究社 日本語コロケーション辞典、クラウン日中辞典，以及日本語文法辞典（基本編 / 上級編）和日本語文型辞典（英語版）三本英文讲解的日语语法书。词头索引取自物书堂原生搜索索引，支持假名、不同汉字写法及惯用句查询，内置活用规则（可将「歩いた」「勉強させられた」还原为辞书形），保留原版排版与振假名，并支持检查更新；可在 [Releases](https://github.com/W1ght/monokakido-yomitan/releases/latest) 下载。

**Fushi 日语词典合集**（[Google Drive](https://drive.google.com/drive/folders/1gSWXNXX51SkRujbBm0yzFEyFL9LdMbdE) · [合集说明](https://github.com/1XINGCHEN111/fushi-jp-dictionaries)）按 13 类用途整理，共 **56 本词典**。每套包含 58 个 Yomitan 格式的 ZIP。《日本語文型バンク》和《明鏡国語辞典 第3版》各有带振假名和无振假名两版，同一本选一版导入即可。

| 版本 | 下载合集 | 离线预览（每本 10 个例词） |
| --- | --- | --- |
| 普通版 | [打开文件夹](https://drive.google.com/drive/folders/1oYQpYCTKLtBfF36YYKAhiuXAXxs8mRKQ) | [普通版词典实例展示.html](https://drive.google.com/file/d/1AG3pQpfJip8AMs4ecIInY6zs9J_vs1Ed/view) |
| 墨水屏版 | [打开文件夹](https://drive.google.com/drive/folders/1htLDZEo8U68nIaOzfa6CGSvbdxJ4hek0) | [墨水屏版词典实例展示.html](https://drive.google.com/file/d/1l28r32GoYEHtuoHMErY3rFJAY7T8bZgE/view) |

下载 HTML 后用浏览器打开，可切换例词、字号和预览宽度。只想下载单本时，在下方「获取」栏选 **Fushi** 一行的「普通版」或「墨水屏」。

- **排版**　合集针对横排和手机窄屏调整了义项编号、例句缩进和振假名位置。部分长词条会折叠补充内容，点开即可查看。
- **版本**　普通版保留各词典的配色。墨水屏版用黑白、字重和边框区分内容层次，两套选一套即可。
- **兼容性**　这套合集**仅在 Fushi 和 Hoshi Android 上测试过**。Yomitan 浏览器扩展及其他阅读器未经测试，图片、折叠和排版效果可能不同。

### 日中（JP-ZH）

| 词典 | 说明 | 获取 |
|---|---|---|
| Jitendex 中文版 | Jitendex 的非官方简体中文版，约 21 万词条，收录范围与原版一致；中文释义经模型翻译并校订，未经全量人工核验，存疑处可对照英文原版 | <https://github.com/greyindex/jitendex-yomitan-zh/releases/latest> |
| wty-ja-zh | 来自中文维基词典的日语词条；体量较小、覆盖有限 | <https://yomidevs.github.io/wiktionary-to-yomitan/download/>（源语言 Japanese、目标语言 Chinese） |
| 日汉词典（未完成） | Shoui 词典库收录的日中词典；作者标注尚未完成，收词不全，仅作补充参考 | [Shoui](https://drive.google.com/file/d/1Y6A09_V9k1jbGE0TbTyYScUnzeCYIykW/view) |
| [小学館 中日・日中辞典 第3版](https://www.monokakido.jp/ja/dictionaries/cj3/index.html) | 日中方向查日语词义、搭配和例句的中文译法。反过来从中文查日语，请选 MarvNC 的中日版。 | Fushi：日中 [普通版](https://drive.google.com/file/d/1U9Ue5jZcof4tjVbgVq_GTHFJxFssByXj/view) [墨水屏](https://drive.google.com/file/d/13ZkEgs94K1kB2r0_UvpSBbDfC5INdoSn/view)<br>[物书堂官网](https://www.monokakido.jp/ja/dictionaries/cj3/index.html) / [MarvNC](https://drive.google.com/file/d/1tDR41hISXA3xQktN1hyONchESc0GXc3_/view)（中日） |
| 明镜日汉双解辞典 | 先读日文定义，再用中文释义和双语例句核对理解。 | Fushi：[普通版](https://drive.google.com/file/d/1wqysqUgJLs-DnqXLKcjKyvioVv7f_9mN/view) [墨水屏](https://drive.google.com/file/d/1ri---9krE1Neuy01TdDc-mmLR4v42gEd/view) |
| [クラウン日中辞典](https://www.monokakido.jp/ja/dictionaries/crowncn/index.html) | 适合查寒暄、请求与婉拒等会话译法。Fushi 合集版和本指南物书堂版可任选其一。 | Fushi：[普通版](https://drive.google.com/file/d/1Ew-0mXyQI3FhquNzyUTOhBxInYM6RZJU/view) [墨水屏](https://drive.google.com/file/d/1nFuOlc2aCGB4dW_TUY_hiNm0qK3LjVcI/view)<br>[本指南物书堂版](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/crown-ja-zh.zip) |
| 新世纪日汉双解大辞典 | 日文定义配中文释义，适合查抽象词、心理描写和专业义项。 | Fushi：[普通版](https://drive.google.com/file/d/1MvpkZn1_XcWNDl2mQV-pgwd6xdKS2g5p/view) [墨水屏](https://drive.google.com/file/d/1icLMjwYtk7hvE8C4h0QGxhwGFtX9Mjwp/view)<br>[FreeMdict](https://forum.freemdict.com) |
| 日语类义词群辞典 双解版 | 按近义词群比较相近表达，配中文解释。 | Fushi：[普通版](https://drive.google.com/file/d/15waphfI5yaOcYWD2Lc2B5SaPPz8f_mD_/view) [墨水屏](https://drive.google.com/file/d/1wlTf_RKRQPGI1nQ-IWao9usde36XjBQv/view) |
| 现代日本语副词用法辞典 | 对照副词的常见搭配、语气和使用限制。 | Fushi：[普通版](https://drive.google.com/file/d/1LEVvY3rGVA-acqp1opLx6kldlM3fzc4_/view) [墨水屏](https://drive.google.com/file/d/1FI-RuMy1qZBgaCvwTe7P5X5Q6VB0Zn7w/view) |
| 现代日语形容词用法词典 | 查形容词修饰的对象、搭配和近义用法。 | Fushi：[普通版](https://drive.google.com/file/d/1n9CmlU_yYXsmLvhLLjkC3fCNzJ58HXaX/view) [墨水屏](https://drive.google.com/file/d/1szL8nOmi50pcF-h9xfBWf7sv7nYKnqH5/view) |
| 新日汉拟声拟态词词典 第2版 | 结合日文例句和中文译文辨别声音、动作与状态。 | Fushi：[普通版](https://drive.google.com/file/d/1cgogVTAzR0kAeiMM_IGFigeVtuRMRJmq/view) [墨水屏](https://drive.google.com/file/d/1GVEeWKPfqkLobRWj7I4dmMCX2TaMzLLV/view) |

[FreeMdict](https://forum.freemdict.com) 另有日汉及双解 MDX 资源，需使用支持 MDX 的工具。

### 日英（JP-EN）

| 词典 | 说明 | 获取 |
|---|---|---|
| MarvNC Starter Pack | MarvNC 打包的日英词典合集，共 18 本，含释义、语法、词频等，文件名带序号，按顺序导入即可 | [Google Drive](https://drive.google.com/drive/folders/16frMMOiqCtO-1cscRdjxuO5gUn_GmqVe) |
| Jitendex | 日英词典；基于 JMdict 及其他开放数据构建，排版和格式优于普通 JMdict | <https://jitendex.org> |
| JMdict English | 经典日英词典；Jitendex 的基础数据即来自本词典 | <https://github.com/yomidevs/jmdict-yomitan/releases/latest> |
| JMdict English with examples | JMdict English 附 Tatoeba 例句的版本 | <https://github.com/yomidevs/jmdict-yomitan/releases/latest/download/JMdict_english_with_examples.zip> |
| JMdict English without proper names | 去除专有名词的 JMdict English 版本，与 JMnedict 同用时可减少专名重复 | <https://github.com/yomidevs/jmdict-yomitan/releases/latest/download/JMdict_english_without_proper_names.zip> |
| JMdict Forms / JMdict Surface Forms | 仅包含词形变体与写法参考，不含释义；Shoui 库中的版本名为 `JMdict Surface Forms (NEW 漢字使い参考)` | <https://github.com/yomidevs/jmdict-yomitan/releases/latest/download/JMdict_forms.zip> / [Shoui](https://drive.google.com/file/d/1YGeV7Vc2zLmug7NRfhX0KDgWBMIqsV4g/view) |
| 研究社 新和英大辞典 第5版 | 大型日英词典；社区流传 Bint 与 epistularum 两种转换版 | [MarvNC](https://drive.google.com/file/d/12ygDc0cd1JazPxD_t86Er8U0bmOrzQvv/view) / [Shoui](https://drive.google.com/file/d/1fZCWwK_H5DJfnpyiDGfRaUhdQzgIDh0H/view) / [FreeMdict](https://forum.freemdict.com) |
| NEW 斎藤和英大辞典 | 例句丰富的日英词典 | [MarvNC](https://drive.google.com/file/d/12kH_D0beYXSORkYvHDHTz6LmlEFerqCz/view) / [Shoui](https://drive.google.com/file/d/1kNHidqUpxx_veAIp2pZZjW7h2uCtMKnU/view) |
| Babylon Japanese-English | 收录的组合词变体较多，排版较 Jitendex 简单 | <https://github.com/peldas/yomitan-dicts> |
| Onomatoproject | 日英拟声词与拟态词专题资料 | [MarvNC](https://drive.google.com/file/d/15bI1-H4tnFXaAbi0mz_CE7dYjKRoSkej/view) / [Shoui](https://drive.google.com/file/d/1HSVGisU697vsXUxdaLJ_UP_IRJB8BUJZ/view) |
| プログレッシブ和英中辞典 | 中型日英词典，社区版本多由 Kotobank、MDX 或 LogoVista 来源转换而来 | Discord / [FreeMdict](https://forum.freemdict.com) |

### 日语多语言 / 专名 / 汉字

| 词典 | 说明 | 获取 |
|---|---|---|
| JMnedict | 日语专有名词词典，收录人名、地名、作品名等 | <https://github.com/yomidevs/jmdict-yomitan/releases/latest/download/JMnedict.zip> / [MarvNC](https://drive.google.com/file/d/1YWCJRtYk5N0LOyczYIZ4LYz9QRz96rKy/view) / [Shoui](https://drive.google.com/file/d/1WGr3KO3sCc7ZpPKWe-1hHG9ZcNxXnGed/view) |
| KANJIDIC English | 英文释义的日语汉字信息词典，与 JMdict 同由 jmdict-yomitan 发布 | <https://github.com/yomidevs/jmdict-yomitan/releases/latest/download/KANJIDIC_english.zip> |
| KANJIDIC French / Portuguese / Spanish | jmdict-yomitan 官方发布的法语、葡萄牙语、西班牙语版日语汉字信息词典 | <https://github.com/yomidevs/jmdict-yomitan/releases/latest> |
| JMdict Dutch / French / German / Hungarian / Russian / Slovenian / Spanish / Swedish | 日语到荷兰语、法语、德语、匈牙利语、俄语、斯洛文尼亚语、西班牙语、瑞典语的多语言释义词典；当前官方列表不含葡萄牙语 | <https://github.com/yomidevs/jmdict-yomitan/releases/latest> |
| 研究社露和辞典 | 俄日词典（露和）；「其他语言」的俄语一栏也列有此词典 | [Shoui](https://drive.google.com/file/d/1Ly56xU24WfgsVutf1UMFlX3XvgWjwu2f/view) |

### 日日 / 国语 / 专题

| 词典 | 说明 | 获取 |
|---|---|---|
| [小学館 例解学習国語辞典 第十二版](https://www.monokakido.jp/ja/dictionaries/rgko12/index.html) | 面向小学生与初学者的学习型国语词典；MarvNC 库中亦有旧版 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/rgko12/index.html) / [MarvNC](https://drive.google.com/file/d/1rxwU3y3uV3e_Dfv2m3LpM514tHiyc1dx/view) / [Shoui](https://drive.google.com/file/d/1_dppeXueEkE4A7ugqQMkfF2KzmgbTvNW/view)（第 11 版）<br>Fushi：[普通版](https://drive.google.com/file/d/1TKZxMQXA6x8QAtQTbMMOIbmCSOE1i-ou/view) [墨水屏](https://drive.google.com/file/d/19DVvJkSTeuI_OS9SHeMzGjY8gKmeaKD3/view) |
| [大辞泉](https://www.monokakido.jp/ja/dictionaries/daijisen2/index.html) | 中型国语词典；物书堂版约 30.3 万词条，另含大辞泉プラス与声调音频；社区版需注意区分第 2 版、デジタル大辞泉及是否含声调或类语 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/daijisen2/index.html) / [MarvNC](https://drive.google.com/file/d/1LvuE1SDJSW_biPVnezbxpF2BTt7Vi-sD/view)<br>Fushi：第2版 [普通版](https://drive.google.com/file/d/1tVaruXKwjaIxiEbkqKP3t9Z5ZkxwLAQx/view) [墨水屏](https://drive.google.com/file/d/1zo7GVXHYpeaej4ivxVesaJoOwmWWHDTf/view) |
| デジタル大辞泉 | 小学館《大辞泉》的数字版国语词典，分带图与无图两版；使用时需与物书堂「大辞泉」及社区「大辞泉 第二版」转换版区分 | Shoui（[有图版](https://drive.google.com/file/d/1Mmr7IIy9CWv9YlCezrOE7JK-7PBV_CyI/view)、[无图版](https://drive.google.com/file/d/1UW4Ba-r50K7WMt2D6SAwBDy7UCDmJyQD/view)） / [uchagikun](https://drive.google.com/file/d/1aABiDbB70Rb_cx80xDYnjGohgj_YLsPe/view)（无图版） |
| [大辞林 第三/四版](https://www.monokakido.jp/ja/dictionaries/daijirin2/index.html) | 中型国语词典；第 4 版纸书约 25.1 万词条，物书堂「大辞林 4.0」约 26.96 万词条 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/daijirin2/index.html) / [MarvNC](https://drive.google.com/file/d/13C1OX9ZvdJieFm9KT8xDRbbgWK29U4oT/view)（第 4 版） / Shoui（[第 4 版](https://drive.google.com/file/d/12t4MxKOVa79m5Q2RNwDYY-ZUzfG-b69A/view)、[第 3 版](https://drive.google.com/file/d/1Mds3bW-vIpInkmGgdjGrgqPmorlsoU-k/view)）<br>Fushi：第4版 [普通版](https://drive.google.com/file/d/1Pwwb1_3Es2pbT-WwvCdZ-l5TZmu426IA/view) [墨水屏](https://drive.google.com/file/d/1448oAVP_EGt4F8SQ380aOnM_Y2mPQAoc/view) |
| 広辞苑 第六/七版 | 中型国语词典，百科词条与古语覆盖较强，适合查阅现代语、古典语及百科性条目 | [MarvNC](https://drive.google.com/file/d/12doiUHzMSJsTfmriHwNCzEGyLVd9d3EV/view)（第 7 版） / Shoui（[第 7 版](https://drive.google.com/file/d/1I_sp-HgXWr7eCP1D0yTLSE4JXULc7WI4/view)、[第 6 版](https://drive.google.com/file/d/1m4NmL7F02nKG-FBTDrevJ7meeMjkcOVF/view)）<br>Fushi：第7版 [普通版](https://drive.google.com/file/d/1ctyfYge3N2QhQ_mpBOwr7Bp1NGio4J0I/view) [墨水屏](https://drive.google.com/file/d/1XqMOZP3mThNXFkVFAbzwfkBBNWB_QVyo/view) |
| [新選国語辞典 第十版](https://www.monokakido.jp/ja/dictionaries/ssko10/index.html) | 小型国语词典，面向中学生至社会人士 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/ssko10/index.html) / [Shoui](https://drive.google.com/file/d/1e2eN8HhWedlvY1aCtQtPIWnr91G5DS09/view) / [MarvNC](https://drive.google.com/file/d/14ZQpPVymuNe511_QhGNLub15akbSjf2a/view) / [本指南物书堂版](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/shinsen-kokugo-10.zip) |
| [岩波 国語辞典 第八版](https://www.monokakido.jp/ja/dictionaries/ik8/index.html) | 小型国语词典，重视现代日语的用语规范与词义说明 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/ik8/index.html) / Shoui（[第 8 版](https://drive.google.com/file/d/1A7ZH_TSypg21IZuas0cxkOgrs-47EYbF/view)、[第 6 版](https://drive.google.com/file/d/1rq5zavHRk9H10sh3nUBqx5aiCiP9j2IT/view)） / [MarvNC](https://drive.google.com/file/d/12ue3lWEJIqozA0BsQuOieffoh2eSzjNt/view) / [本指南物书堂版](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/iwanami-kokugo-8.zip) |
| [三省堂国語辞典 第七/八版](https://www.monokakido.jp/ja/dictionaries/sankoku8/index.html) | 小型国语词典；第 8 版约 8.4 万词条，对新词、现代用法与声调标示覆盖较强 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/sankoku8/index.html) / [MarvNC](https://drive.google.com/file/d/13A5Es8kjAV6FvDx8zu4Nz5cAZgHn604c/view)（第 8 版） / Shoui（[第 8 版](https://drive.google.com/file/d/169tv6bKqqGuv8Y5Wj9f8SpP3IGxYZUKD/view)、[第 7 版](https://drive.google.com/file/d/1MyW05c24EeWmJfJzp_HPwVs3p_zepK9r/view)）<br>Fushi：第8版 [普通版](https://drive.google.com/file/d/1pzpsZcbKeppfKQnx9Px9P-9ayKB06Y_a/view) [墨水屏](https://drive.google.com/file/d/101wHosCKlCRKbtLvhvxgoVXC_ek2oz8x/view) |
| [新明解国語辞典 第五/七/八版](https://www.monokakido.jp/ja/dictionaries/smk8/index.html) | 小型国语词典；第 8 版约 7.9 万词条，释义风格鲜明，所有词头均标有声调（部分社区版保留声调） | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/smk8/index.html) / [MarvNC](https://drive.google.com/file/d/12cCED4Rczh17nKkRO9NeKD-UKmi3VHK6/view)（第 8 版） / Shoui（[第 8 版](https://drive.google.com/file/d/1M9qlt0hKVwyiyM7rqRPfi3nB_HTj2dOO/view)、[第 7 版](https://drive.google.com/file/d/1FDBTlX46gWrPSdi-esJtrBjzzC1M8cCC/view)、[第 5 版](https://drive.google.com/file/d/1yPaJU_w5Ea6IpM96eYbWOxPllEa--glG/view)） / [本指南物书堂版](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/shinmeikai-8.zip)<br>Fushi：第8版 [普通版](https://drive.google.com/file/d/1hd3xOk1H_lZhkX61MCU154eAAXAHxnIL/view) [墨水屏](https://drive.google.com/file/d/1gGqHwqhuFA5PZxBv-_zqpi6jvWVUZzK_/view) |
| [明鏡国語辞典 第二/三版](https://www.monokakido.jp/ja/dictionaries/mk3/index.html) | 小型国语词典；第 3 版约 7.3 万词条，侧重常见误用、用法辨析、语感与同义替换 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/mk3/index.html) / [MarvNC](https://drive.google.com/file/d/1nBCMiDlIHgU0UK8pedHvdlrvR1LG9SY1/view)（第 3 版） / [Caoimhe](https://drive.proton.me/urls/GH0GV6DMEC#RP55zc2DL8vD) / Shoui（[第 3 版](https://drive.google.com/file/d/1eCG-VLK6Vuh7L9CF-LsId7mHd9zMHi9z/view)、[第 2 版](https://drive.google.com/file/d/1touXH6uNsq41bYGU1xnB_lTFfrynerBU/view)） / [uchagikun](https://drive.google.com/file/d/1Al4sCNxp5-SP-vfZH6ChUkxMfteHxD0I/view)（第 2 版）<br>Fushi：第3版 无振假名 [普通版](https://drive.google.com/file/d/1GenouupPLD4Lw9W2b3rQ7wYU4MYo9EGg/view) [墨水屏](https://drive.google.com/file/d/1ZbgmWkgquxec3xz_gKc4aqCdviAY6A2o/view)<br>Fushi：第3版 带振假名 [普通版](https://drive.google.com/file/d/1_mgL64T6ENSpmA3Cw9f3IPJgGeSVYD1M/view) [墨水屏](https://drive.google.com/file/d/1uRbCCob2QwkxxEQ5yveLs29zs0F0wRHp/view) |
| [旺文社国語辞典 第十一/十二版](https://www.monokakido.jp/ja/dictionaries/oko12/index.html) | 小型国语词典；第 12 版约 8.5 万词条，用例、汉字条目及古语、和歌、俳句等学习资料较充实 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/oko12/index.html) / [MarvNC](https://drive.google.com/file/d/1t2GoE9Xy8W7nzAuI2oRf-lzB6OFvBRGv/view)（第 12 版） / [Caoimhe](https://drive.proton.me/urls/GH0GV6DMEC#RP55zc2DL8vD) / [Shoui](https://drive.google.com/file/d/1x-lQ5lSVcyH_Nnh_NZyRVpkINg2Ez-PB/view)（第 11 版） |
| 現代国語例解辞典 第五版 | 国语词典，以丰富的用例、表格和语境说明为特色 | [MarvNC](https://drive.google.com/file/d/14vt4fWxL4m1NTubsYWR3O-N3-XSG_qke/view)<br>Fushi：[普通版](https://drive.google.com/file/d/1iULcDvBuQpXpr2_08oMhp4QVAv05AVXj/view) [墨水屏](https://drive.google.com/file/d/1KFURjAmhQQ7eJha9ZvlyP4SPqDH45eNj/view) |
| [三省堂 現代新国語辞典 第七版](https://www.monokakido.jp/ja/dictionaries/gskok7/index.html) | 小型国语词典，紧贴高中教材；uchagikun 补充库中亦有收录 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/gskok7/index.html) / [uchagikun](https://drive.google.com/file/d/1K6HB4kDg6ws8Qf1LY7QDnCHlm_g91eF6/view) / [本指南物书堂版](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/gendai-shin-kokugo-7.zip) |
| [精選版 日本国語大辞典](https://www.monokakido.jp/ja/dictionaries/nds/index.html) | 大型国语词典，收录约 30 万词条、约 30 万用例，重视文献实例与语史；Fushi 合集收录的为更完整的第 2 版全本（Yomitan） | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/nds/index.html) / [MarvNC](https://drive.google.com/file/d/12d4nzMQ4pIEFpU3mFuCovej-T6m8m1do/view) / [FreeMdict](https://forum.freemdict.com) / Shoui（[精選版](https://drive.google.com/file/d/1rGlPAy1p-lT-nmTNUuFL1qWy0QlNU5r_/view)、[第 2 版](https://drive.google.com/file/d/1LL971HvaLvnjSyfVGsUKAo1LCEUcyfaU/view)） / [本指南物书堂版](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/nihon-kokugo-daijiten-seisen.zip)<br>Fushi：第2版全本 [普通版](https://drive.google.com/file/d/11-suVo8r4fGKUIUUJUmLhKu0aeRTMidz/view) [墨水屏](https://drive.google.com/file/d/1syxeeBACjcqe7tsGXppvrzQyR7kpionQ/view) |
| 実用日本語表現辞典 | 收录网络用语、新词与惯用表达，偏重现代日常及网络词汇 | [MarvNC](https://drive.google.com/file/d/13BH7EG-8iuUfbRwS6M6L9fV7uDykgMsL/view) / Shoui（[标准版](https://drive.google.com/file/d/1vsko6-vDDMDC2zp_BD0o99SHc0WoOR5U/view)、[Extended](https://drive.google.com/file/d/1Szy4XWC6KEa2w7rVyjuJqxXuOfEnsjpr/view)）<br>Fushi：[普通版](https://drive.google.com/file/d/1Z0_3nBvQgns7QGXrEjq1NPOvdNWhmxba/view) [墨水屏](https://drive.google.com/file/d/1tGEXvdd-BNg_ArvqJ-I4p0i7oGTff3A2/view) |
| Pixiv | 收录同人、网络流行语与百科词条。 | [GitHub](https://github.com/MarvNC/pixiv-yomitan/releases) / [Shoui](https://drive.google.com/file/d/1racVrOpG87gYAztFiKOOaYSe9mldF2oX/view) |
| Pixiv Light | Pixiv 词典的轻量精简版。 | Fushi：[普通版](https://drive.google.com/file/d/1RFFYbgIOkPjjyqRG4n8L5NZjGPAxMY0j/view) [墨水屏](https://drive.google.com/file/d/1Cl-vwpNhkQx7zuBTfHzQf5JkKDVgqrYw/view)<br>[MarvNC](https://drive.google.com/file/d/19a6ito4wBVeSzsjHhrcLkVhxNG-T545_/view) / [Shoui](https://drive.google.com/file/d/1JxV-_VWphxapk7DPFgn52H--PYfaMS06/view) |
| niconico-pixiv Terms | 收录 niconico 与 Pixiv 平台相关的专题词条，可作网络用语词典的补充 | [MarvNC](https://github.com/MarvNC/yomichan-dictionaries/raw/master/dl/%5BOther%5D%20Nico-Pixiv.zip) |
| 小学館 日本大百科全書（ニッポニカ） | 小学館综合百科全书（Yomitan，含插图），适合查阅日本文学作品、历史人物、自然现象与文化背景 | Fushi：[普通版](https://drive.google.com/file/d/1SGi72-zZrcwF0VjyVG5B_iQ1938fPBzU/view) [墨水屏](https://drive.google.com/file/d/1G8yMZahrcSodeCYe8_nKw8sqtxHPxq1Y/view) |
| JA Wikipedia | 日语维基百科词条，适合查阅百科知识与背景信息 | [MarvNC](https://drive.google.com/file/d/14aNH8TeVDIk_EeW1zh4Os8VN7smK4vPd/view) / [uchagikun](https://drive.google.com/file/d/1H2kRSoDW6Y2h0FqVQxwsjSre_zDo-C0H/view) |
| JA Wikipedia Proper Nouns | 从日语维基百科提取的专有名词词典，适合作为专名查询补充 | [MarvNC](https://drive.google.com/file/d/1wutXNjnUsmGWh-CFffOONQG6-UoHqMZs/view) |
| 研究社 日本語口語表現辞典 第2版 | 口语、对白与口头禅专题词典（Yomitan），通过双人会话说明语调、礼貌程度与语境差异，读轻小说、漫画与日剧字幕非常实用 | Fushi：[普通版](https://drive.google.com/file/d/1THpRm3biOrZqMgtedzV5jTmvxGh-tkuX/view) [墨水屏](https://drive.google.com/file/d/1PwdtE4tWHNeDhcxEK41Hka_GW24X5GVR/view) |
| 日本語俗語辞書 | 查日语俗语和口语表达。 | Fushi：[普通版](https://drive.google.com/file/d/1KmmTgC3FEeHABmP31vQ9DvsJ-BHbT3fm/view) [墨水屏](https://drive.google.com/file/d/1LtrEPwKzuc6SwXjFhW08eWjjt-1o9FcB/view)<br>[MarvNC](https://drive.google.com/file/d/13avBBS6xo6lampZsAq7UZO4-_6pV9C6I/view) |
| Living Japanese Slang | 日语俚语与流行表达。 | [MarvNC](https://drive.google.com/file/d/15Cf_CzA9eQGZ5m2Mn0OxYKbwfym6Gnub/view) |
| ネット用語辞典「ネット王子」 | 查网络用语。 | [MarvNC](https://drive.google.com/file/d/1V0LcvwZRZyqzUnI-4l_FYsUECKLmIw_E/view) / [uchagikun](https://drive.google.com/file/d/1OU5-3A4YD6YsDI5EwZyQudUcG0mSlehU/view) |
| surasura Onomatopoeia | 日语拟声词与拟态词词典，附带解释与例句 | [MarvNC](https://drive.google.com/file/d/133KUU7ZsXdAX1_Vl1KZxsB_X-6i-8iY8/view) / [Shoui](https://drive.google.com/file/d/1ivhrb9gFlZLUgHxLT6chMOM-Gg3jQGMO/view) |
| OnoMangaStrip | 聚焦漫画语境的拟声词与拟态词资料，适合阅读漫画时查阅 | [uchagikun](https://drive.google.com/file/d/15zZrvZyFvP2bjF0HOG-dC_cBmHuz99Hu/view) |
| 擬音語・擬態語辞典 | 拟声词、拟态词专项词典 | [MarvNC](https://drive.google.com/file/d/1aO04WwJLkykTMlqCjuvS55Bchc-gUQ5W/view) / [uchagikun](https://drive.google.com/file/d/1ZHxSBL0Ft-DN1AEQ2BABxk49hyx54Pr2/view)<br>Fushi：[普通版](https://drive.google.com/file/d/1Z5xQvhPNJLqe9j8sXpUSLBo9AsGrdU_S/view) [墨水屏](https://drive.google.com/file/d/1fv7cYBr07gse4oB5NWeh5Uug9LlBI409/view) |
| [旺文社 古語辞典 第十一版](https://www.monokakido.jp/ja/dictionaries/okg11/index.html) / [三省堂 全訳読解古語辞典 第五版](https://www.monokakido.jp/ja/dictionaries/skogo/index.html) / [旺文社 全訳古語辞典 第五版](https://www.monokakido.jp/ja/dictionaries/kogo3/index.html) / Weblio 古語辞典 | 古语词典，面向高中古文学习、升学考试、课堂教学与全译读解 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/index.html) / MarvNC（[全訳読解](https://drive.google.com/file/d/1rHrB21WpeYjAGSrJShk1_d_wYera4i77/view)、[旺文社全訳](https://drive.google.com/file/d/1u-w8mtxWSN3iRf2tuXMq5Xift9q1bzyo/view)、[Weblio](https://drive.google.com/file/d/139ACDxOYfIre_paP_UG8QhPuVgjvpnTG/view)） / [Shoui](https://drive.google.com/file/d/1Y1Q9j5JN5NPonVOG9DYfCvB4PREPQAQQ/view)（Weblio） |
| 故事ことわざの辞典 / 故事・ことわざ・慣用句オンライン | 谚语、典故与惯用句专题词典，适合查阅出处与固定说法 | MarvNC（[故事ことわざの辞典](https://drive.google.com/file/d/135SOAjh8tjHCPfRzSukU8FSCpuj443TK/view)、[オンライン](https://drive.google.com/file/d/13BcEMvouPRixqiEgnPgUrshxyqvYrXBz/view)） / [uchagikun](https://drive.google.com/file/d/1gKYouAqNmpZvK0TDAMB2NBhDtcwmbyfu/view)（オンライン） / [Shoui](https://drive.google.com/file/d/19yQvcspfBe4flZBmCr8nDOoOkKYPNS4h/view)（オンライン） |
| 明鏡ことわざ成句使い方辞典 | 查谚语和成句的含义、出处与常见误用。 | Fushi：[普通版](https://drive.google.com/file/d/19m90_ymf2LiKxEDgXBabZsUTg50ts0xJ/view) [墨水屏](https://drive.google.com/file/d/15StMOYE85-jG5THf3jnMDWbOIAhkkok7/view) |
| 絵でわかる慣用句 | 用漫画展示惯用句适用的场景。 | Fushi：[普通版](https://drive.google.com/file/d/1s1tvXZLDeNffEetHFUWTZqid8OGum51P/view) [墨水屏](https://drive.google.com/file/d/1g1j01h6nD7rOn-SUpsfTpkD6fk9xanIQ/view) |
| 学研 用例でわかる慣用句辞典 | 用简短释义和例句说明惯用句在句子里的用法。 | Fushi：[普通版](https://drive.google.com/file/d/17Lt4SjrxGkEx4Qw1cDm5MY7eK_tMThxP/view) [墨水屏](https://drive.google.com/file/d/12RR2eho_x2u8qi3vGW0a6G0sXuTIRfWq/view) |
| 学研 用例でわかる故事ことわざ辞典 | 结合出处和用例理解故事成语与谚语。 | Fushi：[普通版](https://drive.google.com/file/d/10PKNUSGak8nnWijrqLFq7efPO2VN6yvG/view) [墨水屏](https://drive.google.com/file/d/1xehaapShTE5KLAberQ9ieElaBQJAmX2h/view) |
| 新明解四字熟語辞典 | 查四字熟语的含义和典故。 | Fushi：[普通版](https://drive.google.com/file/d/12cyHDXWKez_nAoyezHeBvk7FVqTPvx1I/view) [墨水屏](https://drive.google.com/file/d/17Al6RutNvK-4KLKio7ZnXKQSKReuou33/view)<br>[MarvNC](https://drive.google.com/file/d/12j3w15hTwdMrdLn8Ozhjlix5IhNYIkfq/view) |
| 学研 用例でわかる四字熟語辞典 | 结合例句查四字熟语的用法。 | Fushi：[普通版](https://drive.google.com/file/d/1Yq3oWwQ4b4Zy5aV45x461cjLYRXIHCoS/view) [墨水屏](https://drive.google.com/file/d/1PzeUvw_dn9PoiNZOaTaiMoZ1tzdqr9Qb/view)<br>[MarvNC](https://drive.google.com/file/d/12rPBQKFo0SRiCjPw8YvOibCp4JuQMrkP/view) |
| 四字熟語データバンク | 四字熟语资料库。 | [uchagikun](https://drive.google.com/file/d/1ZiAQNwPYuZmyJxdTNs4Podlf4mQ4O658/view) |
| 四字熟語の百科事典 | 四字熟语百科。 | [MarvNC](https://drive.google.com/file/d/15Z2yW4E5cI7MBht3uBVtrue-bH0wdtGh/view) / [uchagikun](https://drive.google.com/file/d/1VTb-U1pwbHPxyxUTT55Ko4a-TuGXyzmX/view) |
| 福島みんなの四字熟語・故事成語 | 四字熟语和故事成语。 | [uchagikun](https://drive.google.com/file/d/19D-5YmIC_RJV6XEnMGVr5wEyQ-5fr7UN/view) |
| 漢検四字熟語辞典 / 四字熟語辞典オンライン | 其他四字熟语资料。 | [MarvNC（辞典オンライン）](https://drive.google.com/file/d/12fU_6JXxRfPStpcGRE5oS4Wu_GK2WtUG/view) / Discord / [FreeMdict](https://forum.freemdict.com) |
| 使い方の分かる 類語例解辞典 | 用法与近义词辨析词典（即 goo 辞書的类语词典 Goo Thesaurus） | [MarvNC](https://drive.google.com/file/d/15IjlE0IZMEPUlZJt_aCZJI9dnb0m0X3f/view) / [Shoui](https://drive.google.com/file/d/1fVeyyYButz0W85UUVowAzff6kRm3Pebm/view) / [uchagikun](https://drive.google.com/file/d/18vDX4xPmaWNNiTBXPWSpQ3E9nWibgyZd/view)<br>Fushi：[普通版](https://drive.google.com/file/d/1qWfk2HpE8OfwFrjuz_VCW2W46nUDIrak/view) [墨水屏](https://drive.google.com/file/d/1eFHFXzgqZRJmqY4nEKUAgWRq-UJSqChr/view) |
| 違いがわかる事典 | 并列解释易混词和概念，说明两者的区别。 | Fushi：[普通版](https://drive.google.com/file/d/1EuwBajVoa3biwX5dSkWy1MTXh2PbYF7s/view) [墨水屏](https://drive.google.com/file/d/1uJzdP_-wa9V-shYiYe0ntqVbEnPifycY/view) |
| ちがいがわかる 類語使い分け辞典 | 对照近义词的使用条件和可替换场合。 | Fushi：[普通版](https://drive.google.com/file/d/1PawtGilRInRKZ2F4WiDReSVHa3cpxSDx/view) [墨水屏](https://drive.google.com/file/d/11dJYjQmXvnBSprif6H9Vxov3n1dLRf1a/view) |
| 日本語 語感の辞典 | 辨别称呼、语体、亲疏关系和感情色彩。 | Fushi：[普通版](https://drive.google.com/file/d/1rZIbVB0RD2zoNCTV0nBXB0QWkVuLGRdf/view) [墨水屏](https://drive.google.com/file/d/1Khfa7epMxf-LIHEyn7EDeWZ6BoAJihK7/view) |
| [角川類語新辞典](https://www.monokakido.jp/ja/dictionaries/ruigo/index.html) | 类语词典，适合近义词辨析与写作选词参考 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/ruigo/index.html) / [本指南物书堂版](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/kadokawa-ruigo.zip) |
| [日本語シソーラス 類語検索辞典](https://www.monokakido.jp/ja/dictionaries/the2/index.html) | 类语检索词典，收录约 33 万语句，适合按词义「找词」与丰富表达 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/the2/index.html) |
| [品格語辞典](https://www.monokakido.jp/ja/dictionaries/hinkaku/index.html) / [無礼語辞典](https://www.monokakido.jp/ja/dictionaries/bureigo/index.html) / [絶賛語辞典](https://www.monokakido.jp/ja/dictionaries/zessango/index.html) | 同义替换与表达辅助词典，分别面向得体表达、失礼用语提醒和赞美表达 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/index.html) |
| [研究社 日本語コロケーション辞典](https://www.monokakido.jp/ja/dictionaries/kjcl/index.html) | 日语搭配词典，适合查询自然搭配与惯用组合 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/kjcl/index.html) / [本指南物书堂版](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/kenkyusha-ja-collocation.zip)<br>Fushi：[普通版](https://drive.google.com/file/d/1NsNI9s5GuLPtO9HBKwvTG_ylKrXF0AO0/view) [墨水屏](https://drive.google.com/file/d/1rTy-hxvnWuVeTR60llY1KEMVqJ904BA3/view) |
| 研究社 日本語複合動詞活用辞典 | 复合动词专题词典（Yomitan），拆解复合动词并按义项列出常见宾语、助词与副词搭配，读小说查复合动词很实用 | Fushi：[普通版](https://drive.google.com/file/d/1RczVPdg6x2Ci_H-u3AY1YArVrKhpYdmO/view) [墨水屏](https://drive.google.com/file/d/1AYN3v1o7VJmD5VYcBnIv6GdkHmpNYPuX/view) |
| [使える！ 用字用語辞典 第2版](https://www.monokakido.jp/ja/dictionaries/youjiyougo2/index.html) | 用字用语词典，面向媒体写作与标准书写规范 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/youjiyougo2/index.html)<br>Fushi：[普通版](https://drive.google.com/file/d/1PkdMI8bDPCO9lK4pajuMZwQA-Vc7qKik/view) [墨水屏](https://drive.google.com/file/d/17Go_X7b2LklY5frStRX3olu7VvAkl0iA/view) |
| [合本俳句歳時記 第五版](https://www.monokakido.jp/ja/dictionaries/ghs5/index.html) | 俳句岁时记，适合查阅季语与相关例句 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/ghs5/index.html) |
| 全国方言辞典 | goo 辞書的方言辞典。 | Fushi：[普通版](https://drive.google.com/file/d/1sydoWWK9i9JX3PGbxaZrWe5I6LhTKo7Q/view) [墨水屏](https://drive.google.com/file/d/1wUZpU_RxJbzo_5h64YI6qxtuIYI32ecR/view)<br>[MarvNC](https://drive.google.com/file/d/12uesH655LV_iEmIG9bqfOI49GHu34wZs/view) / [Shoui](https://drive.google.com/file/d/1K8FTlJ8c-sNtTpk6RDiW0VRp5_vZnk6j/view) |
| Weblio大阪弁 | 专收大阪方言。 | [uchagikun](https://drive.google.com/file/d/1iW72b8mMAtRxXfdg7GZMYd9mvE5r-owG/view) |
| 新語時事用語辞典 | 收录新词与时事用语，适合补充常规词典未及更新的当代词汇 | [MarvNC](https://drive.google.com/file/d/12q6AMfnIfo_j7Tl_9XhwXsGI0Ok9FTug/view) / [Shoui](https://drive.google.com/file/d/1Jn91S3vtJFz1eQkVTHGhPttGiszhYMaP/view) |
| IMIDASの日本語辞典 | 时事与现代词语参考资料，适合作为现代日语词典的补充 | [uchagikun](https://drive.google.com/file/d/1nceThhVI3ownVLjJkRG4smQ2qhWz455p/view) |
| コトバの意味辞典 / gimon-sukkiri.jp | 轻量词义解释网站资料，适合快速了解日常用语含义 | uchagikun（[コトバの意味](https://drive.google.com/file/d/139MmIcved5-zOkv4zfmSpBwW_wjfTvu1/view)、[gimon-sukkiri](https://drive.google.com/file/d/1loRy0cBb2RCM1C2D0HGD3EuZRctFXI4R/view)） |
| 語源由来辞典（Gogen Yurai） | 日语语源资料，适合查阅词语的起源与由来 | [MarvNC](https://drive.google.com/file/d/12e6z5ydWDadYiXkqJqufft6ov6-T3TK6/view) / [Shoui](https://drive.google.com/file/d/1Ybqd3is9ol75dioaldVI93-p0puX9bY0/view)<br>Fushi：[普通版](https://drive.google.com/file/d/1ooN_Cl1ncfpSmvEBedX13RD7uXnwaDlk/view) [墨水屏](https://drive.google.com/file/d/1Eiu1RwvQAUljURAyZQjHLiacRkVQeVxf/view) |
| 複合語起源 / 違い・語源辞典オンライン | 复合词起源、近义词差异与语源资料 | [MarvNC](https://drive.google.com/file/d/13IFpjR80_ifYWWglNaqQ9i7Y7YiHCsXo/view)（複合語起源） / uchagikun（[違い・語源](https://drive.google.com/file/d/1O4d47oNSiPkdFTkLzDfwmGtqMBBPLRYX/view)、[複合語起源](https://drive.google.com/file/d/1zln0XGuyzXfAHIxb8nAfnA7imL85Bu7R/view)） / [Shoui](https://drive.google.com/file/d/1SqAIcrtOX3lqbXDm9LZs2i426y_IYrcF/view)（複合語起源） |
| 対義語辞典オンライン / 類語辞典オンライン / 数え方辞典オンライン | 分别涵盖反义词、近义词与日语计数方式的在线专题词典 | MarvNC（[対義語](https://drive.google.com/file/d/15O0xQ4IqkX02FVf9y8FjAZlxdj-szRDH/view)、[類語](https://drive.google.com/file/d/14lStH2mXL6QHohdZvie9rBM5T-V2BTSd/view)、[数え方](https://drive.google.com/file/d/14shkemwXLV29qW37rGPMvmeCgtLrtWe8/view)） |
| 小学館 数え方の辞典 | 日语量词专门工具书（Yomitan），支持按物品查量词或按量词反查适用对象，比常规词典细致得多 | Fushi：[普通版](https://drive.google.com/file/d/1N_NXJlDe2HhWO241kPziec63k_15yVAd/view) [墨水屏](https://drive.google.com/file/d/1_3Cdj-d8NB1P4sI9LbPfbaBzZotK_aHr/view) |
| Jitenon 系列 | Jitenon 旗下的四字熟语、故事谚语惯用句及国语在线参考资料 | <https://yoji.jitenon.jp/> / <https://kotowaza.jitenon.jp/> / <https://kokugo.jitenon.jp/> |
| [有斐閣法律学小辞典](https://www.monokakido.jp/ja/dictionaries/ydls6/index.html) / [有斐閣法律用語辞典](https://www.monokakido.jp/ja/dictionaries/ydl/index.html) / 南山堂医学大辞典 / [有斐閣現代心理学辞典](https://www.monokakido.jp/ja/dictionaries/ydp/index.html) | 法律、医学与心理学领域的日语专业术语词典 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/index.html) / MarvNC（[法律用語](https://drive.google.com/file/d/1H_IaYeww20CdIbxKfvlhcGqk-Z5V6f2e/view)、[南山堂](https://drive.google.com/file/d/1C5ZzVlGKP_3PnFzFXQ5n2TqflwXRCemH/view)、[心理学](https://drive.google.com/file/d/1do3edYIy-vWVlxvC2JvdPyx-GlUm1-_2/view)） |
| きっずジャポニカ 新版 | 面向儿童的百科资料，解释浅显易懂 | [MarvNC](https://drive.google.com/file/d/15YbUgdQMl6wDd_ij_ojjaHn3HPAFAYac/view) / [uchagikun](https://drive.google.com/file/d/1ECdKYZv5cZrPgexlWO9XagoW-IcHdWqw/view) |
| TMW Club v2 / ポケモン図鑑 / 全市区町村辞典 / ウェブ検索_Light | 图片、专题百科与检索辅助类词典，涵盖宝可梦图鉴、日本市区町村和网页检索 | MarvNC（[TMW Club](https://drive.google.com/file/d/15UPFLkHb6UysqlsHVotyG-DuP5mN7Nkk/view)、[ポケモン](https://drive.google.com/file/d/15Wq0Q4vJBbFxNANlu0CMD_DlpYAWuTGA/view)、[全市区町村](https://drive.google.com/file/d/15GoX6Q7d1y9JWPceQCbZvpj4iy_F51mi/view)） / uchagikun（[TMW Club](https://drive.google.com/file/d/1E-SLhGTg_O0D2OQ0Gxzq-Dqvg_eclGnS/view)、[ポケモン](https://drive.google.com/file/d/1Tjz5P1_L5NX1FsqUgYE-vY5qIj_HkXgM/view)、[全市区町村](https://drive.google.com/file/d/1_wbic1PQ33G3vtvPCebYyvDPLxwsXQ9J/view)、[ウェブ検索](https://drive.google.com/file/d/1tdXSjBHl2pmvKx17MD5yUGpw-soWnoRu/view)） |

### 语法

| 词典 | 说明 | 获取 |
|---|---|---|
| DoJG / 日本語文法辞典全集 | 经典日语语法词典；网站抓取版可能缺图，MDX 或物书堂来源的版本更完整 | [aiko-tanaka](https://github.com/aiko-tanaka/Grammar-Dictionaries) / [FreeMdict](https://forum.freemdict.com) / [Shoui](https://drive.google.com/file/d/1DRFhsmAr6wVs1SG9MRNvgkEvs6Yrpgig/view) |
| dojg-consolidated-v1_01 | DoJG 合并版，MarvNC Starter Pack 所收的语法词典 | [MarvNC](https://drive.google.com/file/d/13p-VS0T15WE8_2OAurkU6khKdF6lNvMw/view) |
| 日本語文法辞典（基本編 / 上級編）物书堂版 | *A Dictionary of Basic / Advanced Japanese Grammar* 的物书堂版转换，英文讲解，按语法项（〜ばかり、〜うちに）查询 | [基本編](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/dictionary-of-basic-japanese-grammar.zip) / [上級編](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/dictionary-of-advanced-japanese-grammar.zip) |
| 日本語文型辞典（英語版）物书堂版 | 日本語文型辞典的英语版，收录约 1100 个句型，按句型查询 | [本指南物书堂版](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/japanese-sentence-patterns.zip) |
| 日本語文型辞典 | Antimony 制作的纯日语版文型词典；面向日语教育的英语版见上一行 | <https://github.com/HuangAntimony/Nihongo-Bunkei-Jiten> / [物书堂官网](https://www.monokakido.jp/ja/dictionaries/index.html) |
| 日本語文型辞典 改訂版 | Fushi 合集收录的日文改訂版。 | Fushi：[普通版](https://drive.google.com/file/d/1NoIMOMY9XQBoL7BusNREj9rxVTkwxZXZ/view) [墨水屏](https://drive.google.com/file/d/1t0z2JSayZpGsffhkvhxT2_Vaij2nxYzW/view) |
| 日本語文型バンク | 国立国语研究所编纂的句型词典（Yomitan），按义项与前接词形分组，查接续条件、主语限制与造句例句非常清晰 | Fushi：无振假名 [普通版](https://drive.google.com/file/d/1ZCIWgCtRb1X9cWz_e7UH2we9cuf86KZO/view) [墨水屏](https://drive.google.com/file/d/1OK5oSxO2UW4cU6hJQEz3m_h5G0SSOIlK/view)<br>Fushi：带振假名 [普通版](https://drive.google.com/file/d/1hIbasFgk2E7rdSbxEH6WQYlI3RMqlRTe/view) [墨水屏](https://drive.google.com/file/d/1BakFPrRA1-aDqcOjSmpAmBnYmq87lINd/view) |
| くらべてわかる日本語表現文型辞典 | 近义句型对比词典（Yomitan），专门辨析意思接近的句型在语气与替换场合上的差异 | Fushi：[普通版](https://drive.google.com/file/d/1r8n4Wb31lfuS2ZLIy-Jqq5t6YQMthqlf/view) [墨水屏](https://drive.google.com/file/d/13kM_KnQHmfUSMM7PTemvh1eO5L7ys49w/view) |
| [日本語文法辞典（基本編）改訂第2版](https://www.monokakido.jp/ja/dictionaries/jgdb/index.html) / [日本語文法辞典（上級編）](https://www.monokakido.jp/ja/dictionaries/jgda/index.html) | 日语学习用语法书（英文讲解）；基本編讲初级语法，上級編讲高级语法，本指南转换版见上方 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/index.html) / [Shoui](https://drive.google.com/file/d/1DRFhsmAr6wVs1SG9MRNvgkEvs6Yrpgig/view) |
| [KANJI IN CONTEXT](https://www.monokakido.jp/ja/dictionaries/kic/index.html) | 面向中高级学习者的语境汉字与词汇参考资料 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/kic/index.html) |
| Handbook of Japanese Grammar | 英文编写的日语语法参考手册 | [Shoui](https://drive.google.com/file/d/1s0kyOcGb4RFoa-1aRuGiTeKtDKx4hET6/view) |
| どんなときどう使う 日本語表現文型辞典 | 按使用场景讲解句型的日语表达文型词典 | [MarvNC](https://drive.google.com/file/d/13pTJrkKKKDIiofIPlpvWjQWKDfwdB1_J/view) / [aiko-tanaka](https://github.com/aiko-tanaka/Grammar-Dictionaries) / [Shoui](https://drive.google.com/file/d/1VHcsiio8LPUot2HexUBLLBcJCKoPRPZx/view) |
| 毎日のんびり日本語教師 | 摘自同名日语教学网站的语法解说资料 | [MarvNC](https://drive.google.com/file/d/13uFUv-P6NPC9Js1TXD0DbKaUNidtkaNw/view) / [aiko-tanaka](https://github.com/aiko-tanaka/Grammar-Dictionaries) / [Shoui](https://drive.google.com/file/d/10QMon1TSq0HE8-XHle4Jc5wuPopBEWgd/view)<br>Fushi：[普通版](https://drive.google.com/file/d/1VqJGRwftpWFL0r1C_ePQLnVnyG_Z5zqH/view) [墨水屏](https://drive.google.com/file/d/1a5cNtBdjwhcglQQ5qZfZp9hnTb4fzOkc/view) |
| 絵でわかる日本語 | 摘自同名网站的图解语法与用法解说资料 | [MarvNC](https://drive.google.com/file/d/15YM67i9qAjO3NPjhzJP6Yvxfr7JMVLcI/view) / [aiko-tanaka](https://github.com/aiko-tanaka/Grammar-Dictionaries) / [Shoui](https://drive.google.com/file/d/1SnmGPLRyrA7Gadlq5K8th2-z8VK1J6F3/view) / [uchagikun](https://drive.google.com/file/d/1rtfXyyN8AQ4EfxT-ojVDqCBYhFLXIX5x/view)<br>Fushi：[普通版](https://drive.google.com/file/d/1-OJnUHZSrgsX3aIjXFkyPr3BBpGo9D9o/view) [墨水屏](https://drive.google.com/file/d/1V3n8gxsKb9kSU87d8ReueIGUCKCoDsOl/view) |
| JLPT 文法解説まとめ | JLPT 各级别语法解说合集 | [MarvNC](https://drive.google.com/file/d/13oOk65T8rUkd2mydvj926RLv0FkIxV5N/view) / [aiko-tanaka](https://github.com/aiko-tanaka/Grammar-Dictionaries) / [Shoui](https://drive.google.com/file/d/1RW9R3vNxMbHRkQhfgPj6V0U8z3PXNwDh/view) |
| Bunpro Grammar | 基于 Bunpro 语法点整理的语法词典 | Discord / [MarvNC](https://drive.google.com/file/d/1y_MAi2IDr-aoH-_ECNcWSw-evBYeKXMR/view) / [Shoui](https://drive.google.com/file/d/1beCUaLQ3MvUoWIrpqKqY-KP6fyCrFxFW/view) |

### 声调（Pitch Accent）

| 词典 | 说明 | 获取 |
|---|---|---|
| [NHK 日本語発音アクセント新辞典](https://www.monokakido.jp/ja/dictionaries/nhkaccent2/index.html) / NHK 2016 | 标准发音与声调辞典；NHK 2016 即新辞典版 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/nhkaccent2/index.html) / MarvNC（[新辞典](https://drive.google.com/file/d/1aS33wPWFHXUrGLNwsHzw6Plpvpeu_xLU/view)、[2016](https://drive.google.com/file/d/13VbYqUgTaVadYUvUvuVhs61mNoLjVyue/view)） / Google Drive / Shoui（[新辞典](https://drive.google.com/file/d/1yK1yn_RdeBjsc8OAR8OQX8Q4RaFrAoVU/view)、[2016](https://drive.google.com/file/d/1UZl02OwY3n2D1FSvmq7Bwf59GwAaxMW0/view)）<br>Fushi：[普通版](https://drive.google.com/file/d/1qwerxGQuGPVEbJF1UMCCWIwvjpdgZ4Fk/view) [墨水屏](https://drive.google.com/file/d/1EFimBlXqkWffPzGZvQwFfPPCnpYct36-/view) |
| アクセント辞典 v2 | 混合 NHK 与新明解数据的声调词典 | [Shoui](https://drive.google.com/file/d/1lypBucHQJGNeTAOgEiR2he799iyOBiFl/view)<br>Fushi：[普通版](https://drive.google.com/file/d/1QZqp6JCKV4cdbD09fch3OE8g5Ez3SP_J/view) [墨水屏](https://drive.google.com/file/d/1N1f_t_OppApzPRXGeDHQMP6_7vZWTpM2/view) |
| 大辞泉 第二版 / Daijisen Pitch | 大辞泉的声调信息，有独立声调词典和集成版两种 | [MarvNC](https://drive.google.com/file/d/13NvR5uQ1zAIpvAcSee0bEEvENILbFGbL/view) / [Shoui](https://drive.google.com/file/d/16aw1tMDMw_ZZI-D9h7_zqrpFSAt9ZOLM/view) |
| 新明解 第七/八版 Pitch | 新明解国語辞典的声调数据 | [MarvNC](https://drive.google.com/file/d/13vIfU5YWvMI9TWub2uKe_oUqjC3nbsp9/view)（第 8 版） / Shoui（[第 8 版](https://drive.google.com/file/d/1K26AaePl0N35NIFeGYQSm9eYV6kkb6JM/view)、[第 7 版](https://drive.google.com/file/d/15eSg75U95V2VLvhXxqdy6eixb3sEUDGB/view)） |
| 三省堂国語辞典 第8版 Pitch | 独立声调词典。 | Fushi：[普通版](https://drive.google.com/file/d/1CBnnzHqHlQaSl71zNYHREpX2tXomFiMD/view) [墨水屏](https://drive.google.com/file/d/1_UKsiPNl7vTvHFtqH9avwDDgd2Z4l-Tp/view)<br>[Shoui](https://drive.google.com/file/d/1eIO_ywHktIVmttwVDk3aLDyQuMxUwcQe/view) / [MarvNC](https://drive.google.com/file/d/13NgDnTyVxCUFlbvVaPux4Di6KrK6Jf_D/view) |
| 大辞林 第4版 Pitch | 独立声调词典。 | [Shoui](https://drive.google.com/file/d/1uW1J4UPtlhSJezYaJL7uQ8RLb9TnsRPf/view) / [MarvNC](https://drive.google.com/file/d/13k9ULY7lQ5t-WQBTiYeGSlTfGtQojCRq/view) |
| Counters & Suffixes | 量词与后缀的声调。 | [Shoui](https://drive.google.com/file/d/1gvAAHuyOuMsAlBMNcxh57On2RkMcwRDK/view) |
| Kanjium 2 | Kanjium 声调资料。 | [Shoui](https://drive.google.com/file/d/1Bdk0mf9BEezTVYymT9LjoZDzaKltOIjx/view) |
| Kotu Pitch | kotu_pitch 声调资料。 | Fushi：[普通版](https://drive.google.com/file/d/1FLYszvQOof5u5ijSpBQ-S_EV0sH_PG0y/view) [墨水屏](https://drive.google.com/file/d/1X7lG33GQfgeOMrz932oxUs9e6iyFJdtl/view)<br>[Shoui](https://drive.google.com/file/d/1ZX46VdQksXMs3zyKyZHxTTlKk07bFMbF/view) |
| Wadoku Pitch | 从 Wadoku 提取的声调资料 | Discord |
| Kansai Pitch | 关西方言的声调资料 | Discord / MediaFire |
| NHK 1998 | 旧版 NHK 声调辞典，已由 2016 年新版取代 | [Shoui](https://drive.google.com/file/d/1Bb0VErUBUShrCnWiP6QtYT9g1lGZjcM6/view) |

### 日语离线发音库

| 文件 | 格式与体量 | 说明 | 获取 |
|---|---|---|---|
| `japanese_audio.db` | Local Audio Server（`android.db`） / 约 5.8 GB | 离线真人日语发音库，收录约 33.8 万词（约 87.7 万条发音记录），来源涵盖 NHK 2016、新明解第 8 版、大辞泉、JapanesePod101、Forvo（精选母语者与扩展）、旺文社全訳古語辞典 第五版（`ozk5`）与 TAAS（含 Core6k）。**Fushi** 可在本地音频数据库设置中直接添加（支持引用原文件不复制）；**Yomitan** 可配合 [Local Audio Server](https://github.com/yomidevs/local-audio-yomichan) 使用 | [Google Drive 直达](https://drive.google.com/file/d/1hK98KE2txstnnjlfQanChkofxr4kt9rm/view) / [发音目录](https://drive.google.com/drive/folders/1ddB9Ab01CQhcEEc0HPn-xxRbneZqj5L0) |

### 日语词频

| 词典 | 说明 | 获取 |
|---|---|---|
| JPDB v2.2 Frequency Kana | 同时显示词频和假名写法的频率 | <https://github.com/Kuuuube/yomitan-dictionaries> / [MarvNC](https://drive.google.com/file/d/1-x9IYhKU-zCS_Uj31XgGjWp5YYtOX4s0/view)<br>Fushi：[普通版](https://drive.google.com/file/d/1ysp3lTsZHknaBVKBe4UIhy5i_Jw2g12-/view) [墨水屏](https://drive.google.com/file/d/1Ru0-928lLC3gBZag-LjQKso7Bq82pjtO/view) |
| JPDB v2.2 Kana Display Only | 假名频率仅作展示、不参与排序 | <https://github.com/Kuuuube/yomitan-dictionaries> |
| BCCWJ SUW LUW Combined | Kuuuube 合并 SUW 与 LUW 的版本，节省弹窗空间 | <https://github.com/Kuuuube/yomitan-dictionaries> |
| H Frequency | 基于约 13,000 部语音作品脚本，偏向成人向作品，语料较小 | <https://github.com/Kuuuube/yomitan-dictionaries> |
| JMdict Frequency | 基于 JMdict 的新闻标签（news tags） | <https://github.com/Kuuuube/yomitan-dictionaries> |
| Jiten Freq | jiten.moe 词频，覆盖面广；除 Global 总表外，还提供动画、日剧、漫画、电影等分媒体词频及汉字词频 | <https://jiten.moe/frequency-dictionaries> / [MarvNC](https://drive.google.com/file/d/18i5NeS-wWJTFcNSj5RwIlxQ7Sr93lzXd/view)<br>Fushi：综合词频 [普通版](https://drive.google.com/file/d/1jKFk-VsHGnXb1cfI_AbpbwMhBZ7gR6BM/view) [墨水屏](https://drive.google.com/file/d/1a4Mk1GH8_dvDyTiYkuSaaiG-pqfmjiUZ/view) |
| Jiten 小说词频 | 按小说语料统计词频，适合判断某个词在小说中是否常见。 | Fushi：[普通版](https://drive.google.com/file/d/1UrI14iZY7qm18Mba3Wuk9HoUNqggCYGB/view) [墨水屏](https://drive.google.com/file/d/1gdKF-xqk2usjiBhq1NJdkTGMKfyIMb6f/view) |
| Jiten Anime | 基于动画语料的 Jiten 词频，亦收录于官网的分媒体列表中 | [jiten.moe](https://jiten.moe/frequency-dictionaries) / [Shoui](https://drive.google.com/file/d/1wMWXVjLrRmgbf_fKpDn0B8N9Sxc3EQJw/view)<br>Fushi：[普通版](https://drive.google.com/file/d/1BHtekpZ8Mzg2AUFwNqb9jMsAfIg1A-r1/view) [墨水屏](https://drive.google.com/file/d/17iBfWVXT51TY8X-Eso_PQ2J4pZS2BycU/view) |
| CC100 | 基于 CC100 网页语料的词频 | [MarvNC](https://drive.google.com/file/d/13KVdN6EN4EmWTLjlJA-qFZzHf_O0yDep/view) / [Shoui](https://drive.google.com/file/d/1_AYh1VtCq0cj1hXtFO15zRuPUUhUCSHD/view) |
| BCCWJ | 现代日语书面语均衡语料库（BCCWJ）词频 | [MarvNC](https://drive.google.com/file/d/15dtB25UU5S4Dch3qErEO_iwPF0PnuvsU/view)（SUW LUW） / [Shoui](https://drive.google.com/file/d/1uNIwZmEv_q3eC6GyIiDDnzccUPCrZNg3/view) |
| Innocent Ranked | Innocent Corpus 的排名词频 | [MarvNC](https://drive.google.com/file/d/13XkuIF8PvURW8AjTUDzRFZ1iZ1RD_nkF/view) / [Shoui](https://drive.google.com/file/d/1vnhmBH8t_8CdIJrOXJYtqZ5wjUCFh5KB/view) |
| Innocent Corpus | Innocent Corpus 显示出现次数的版本 | [Shoui](https://drive.google.com/file/d/1kMR3kCDsLVgR71xcAZVMbEU6OBMdzGmq/view) |
| Aozora Bunko Jukugo Frequency | 青空文库语料的熟语词频 | [MarvNC](https://drive.google.com/file/d/13oU6zd7F8meQfixYZ_41AmPDMKZ2iBAr/view) / [Shoui](https://drive.google.com/file/d/1uIaBp9wkw6W3VLREyeH0xl0vMsmEP7B2/view) |
| Monodicts 206k | 依据单语词典收录情况整理的覆盖度与词频资料 | [Shoui](https://drive.google.com/file/d/1Yq09SuitwyOm-Upe7a8u6JNCrYd92IVX/view) |
| TMW Discord Ranks | TheMoeWay Discord 的排名资料 | [Shoui](https://drive.google.com/file/d/1dd4jIg_9g82FyJQ9BnhWBZcXYJekfdNG/view) |
| jpDicts Frequencies | 从多部词典提取的词频与覆盖度资料 | [catbox](https://files.catbox.moe/1nip86.zip) |
| YouTube Frequency Dictionaries | YouTube 词频，按频道类别分组，如 News、Gaming、Education、Comedy 等 | [MarvNC](https://drive.google.com/file/d/13Xpvunopm0FRZtte-ZflIoqApxyNSDpF/view) / [Shoui](https://drive.google.com/file/d/1fxeJ5jBgUNkJ59jsWjMiEamCcjHHJFDE/view) |
| Corpus of Everyday Japanese Conversation | 日常会话语料库（CEJC）词频 | [forsakeninfinity](https://github.com/forsakeninfinity/CEJC_yomichan_freq_dict) |
| Corpus of Spontaneous Japanese | 日语自发话语语料库（CSJ）词频 | [Maltesaa](https://github.com/Maltesaa/CSJ_and_NWJC_yomitan_freq_dict) |
| NINJAL Web Japanese Corpus | 国立国语研究所网页语料库（NWJC）词频 | [Maltesaa](https://github.com/Maltesaa/CSJ_and_NWJC_yomitan_freq_dict) |
| Shoui Misc Frequency | Shoui 收录的分领域词频：Anime & J-drama、Narou、Novels、VN v2、Wikipedia v2 等 | Shoui（[Anime & J-drama](https://drive.google.com/file/d/1Zw5n-ThkHbUh_dt02TN2Rg2lF8kXjBNW/view)、[Narou](https://drive.google.com/file/d/1dg2ZpecHgnUukHewyE5jtQkQnONCLl_Q/view)、[Novels](https://drive.google.com/file/d/1aCV0hPUA7F7-xCzNrvUAPc9maEptp-0W/view)、[VN v2](https://drive.google.com/file/d/11W4fm7FIG6iexst_sIKeejv2F66i21EJ/view)、[Wikipedia v2](https://drive.google.com/file/d/1r-bkmkB_e7xwyqaQulnmXCJBt_D7Dm_p/view)） |
| OhTalkWho Frequency | OhTalkWho 制作的词频：Netflix、Top 100 Shonen、Novel 5k、Visual Novels、JLPT tags 等 | [Google 文档](https://docs.google.com/document/d/1IUWkvBxhoazBSTyRbdyRVk7hfKE51yorE86DCRNQVuw/edit) |
| Anacreon Frequency | Anacreon 制作的词频：VN、Narou、BCCWJ2 等 | [Anacreon](https://anacreondjt.gitlab.io/docs/freq/) |
| Leipzig Corpora | 多语言新闻与网页语料词频 | <https://github.com/StefanVukovic99/leipzig-to-yomitan> |

### 汉字 / 字形（Kanji）

| 词典 | 说明 | 获取 |
|---|---|---|
| KANJIDIC | EDRDG 发布的汉字信息，多语言版本见 jmdict-yomitan | <https://github.com/yomidevs/jmdict-yomitan> |
| Wiktionary Kanji | 日语维基词典的汉字资料：音读类别、字源、异体字等 | [MarvNC](https://drive.google.com/file/d/13YIWCwRux6Cr_OXegF-l1rDhu4MgQ95B/view) / [Shoui](https://drive.google.com/file/d/1pSl3Hxa-K0Lg_usHiutvHxikalWzT3oZ/view) |
| JPDB Kanji | 常见词例、字形分解、汉检级别、旧字体与新字体等 | [MarvNC](https://drive.google.com/file/d/13ae1CfPd28t6L5dhbafhRsGYuvmtw8vE/view) / [Shoui](https://drive.google.com/file/d/1B28KizH99U-1mOP1FAYP6fUbq0mPs81a/view) |
| TheKanjiMap | 部首、字形分解、包含关系、音符提示；MarvNC 的 README 评价其分解比 JPDB 更准确 | [MarvNC](https://drive.google.com/file/d/13VjJGb4O5XEdSEtTaG4VGiE1cr78rACV/view) |
| Kanji Jitenon Online | Kanji Jitenon 在线汉字资料的转换版 | [MarvNC](https://drive.google.com/file/d/13hdW7Bno6Ahn-_7xiwmsK_LDB7KO-dC8/view) |
| [全訳 漢辞海 第五版](https://www.monokakido.jp/ja/dictionaries/kanjikai5/index.html) | 汉和辞典，面向高中生到中国研究者 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/kanjikai5/index.html) / [MarvNC](https://drive.google.com/file/d/14KlwuP5RGEbBwIPOlWgZmo0_dFJ-cO3f/view) |
| [漢検漢字辞典 第二版](https://www.monokakido.jp/ja/dictionaries/kankenkj2/index.html) | 日本汉字能力检定（汉检）官方汉字辞典，标注检定级别 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/kankenkj2/index.html) / [MarvNC](https://drive.google.com/file/d/14x2eu7BRWhM6j2Vun_o25Y59cl6m8WkP/view)<br>Fushi：[普通版](https://drive.google.com/file/d/1TGLxuJo-Epu7l_lhb1OFQiFueQWnLa8Q/view) [墨水屏](https://drive.google.com/file/d/1zMO1t98AfNHncm6S-hIhF4C7uEd-VXxQ/view) |
| 新選漢和辞典 | 综合汉和辞典（Yomitan，含笔顺与字形图示），集中收录音训、部首、笔画、异体字、熟语及人名地名特殊读法 | Fushi：[普通版](https://drive.google.com/file/d/15kTp2sq8fHupXT1HddifSF7kU8RyQwn9/view) [墨水屏](https://drive.google.com/file/d/1z5OfLH3pfAelm1R32sniVwWYDKoY0IVm/view) |
| [旺文社漢字典 第四版](https://www.monokakido.jp/ja/dictionaries/kjt/index.html) | 偏重汉文学习。 | Fushi：[普通版](https://drive.google.com/file/d/1Z2M9m0xf0XznOd-6LqEl5eLntudHXmIv/view) [墨水屏](https://drive.google.com/file/d/1QtRTASnpanIE1Og5qWbmZzYLZlEftHLL/view)<br>[物书堂官网](https://www.monokakido.jp/ja/dictionaries/index.html) / [MarvNC](https://drive.google.com/file/d/1h63AK5OTmnyeKrOUTzahUbJYnrwxvFj-/view) |
| [角川新字源 改訂新版](https://www.monokakido.jp/ja/dictionaries/shinjigen2/index.html) | 综合汉和辞典。 | [MarvNC](https://drive.google.com/file/d/1ph1JLy-OsdPnilbfEH-zsR-bbFvAvkqi/view) |
| 漢字源 | 侧重字形、解字与同源词。 | Fushi：第5版 [普通版](https://drive.google.com/file/d/1RrHmfUlSxY1ftFQ4ePoGJyAYnW9RoUYj/view) [墨水屏](https://drive.google.com/file/d/1TS85FaIQ_cc001VHXsi3Li6FPlsmTsKL/view)<br>[MarvNC](https://drive.google.com/file/d/12hYTwdRVVK95dWNFxCJWd1Ph1CuqpW6S/view) / [Shoui](https://drive.google.com/file/d/1NkGQFIP5rgS7ClLjU-4dK2kswJnHkgW5/view) |
| Kanjipedia 同訓異義 | 同训异义辨析，用于区分读音相同但汉字写法不同的词语 | [MediaFire](https://www.mediafire.com/file/ltnvo3f5ipmr289/%E6%BC%A2%E5%AD%97%E3%83%9A%E3%83%87%E3%82%A3%E3%82%A2%E5%90%8C%E8%A8%93%E7%95%B0%E7%BE%A9.zip/file) |
| [漢詩創作のための詩語集](https://www.monokakido.jp/ja/dictionaries/shigoshu/index.html) | 汉诗创作用的诗语集 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/shigoshu/index.html) |
| TISMKANJI / TENKANJI | 社区整理的汉字参考资料 | [MarvNC](https://drive.google.com/file/d/11-jCAT81sN4R0WAF5Z3HRznmBL_ys8VJ/view)（TISMKANJI） / [Shoui](https://drive.google.com/file/d/1ILaeoUGJfaovCqwTDTez5ip3Tw22oqwY/view)（TISMKANJI） / [uchagikun](https://drive.google.com/file/d/1uGZTPu6DGqMizuJ9iCNSBRQa_hRO-7Kq/view)（TENKANJI） |
| 漢字林 / kanjiDictCOPE | 汉字辞典与检索参考资料 | [Shoui](https://drive.google.com/file/d/1MDvstl2DC0qqfiWHNNpUIr5oTunkx7qo/view)（kanjiDictCOPE） / [MarvNC](https://drive.google.com/file/d/14EDBgJp-dm_zs5QbMqbMbx94_2TnvALZ/view)（漢字林） |
| mozc Kanji Variants | 异体字、旧字体、俗字、正字等字形关系 | [MarvNC](https://drive.google.com/file/d/13jkl2aYOsfYkp2eeGP1vsgHIBcOuxFti/view) / [Shoui](https://drive.google.com/file/d/1MRh9L1vOvU4cGGqTsqpTdU0qIsf9v4vg/view) |
| jitai | 字体与异体字资料 | [MarvNC](https://drive.google.com/file/d/13eYupcpAik2U7I9--ZNit3_gjW8of1BL/view) / [Shoui](https://drive.google.com/file/d/18zNPB2tRzilqngZn_IJfwtYr0LynV62w/view) |
| Aozora / Innocent / Wikipedia / JPDB Kanji Frequency | 多种语料的汉字出现频率 | MarvNC（[Aozora](https://drive.google.com/file/d/13cN8-dCPKNm-CrR9qFOfD5xmlYq2UNyr/view)、[Innocent](https://drive.google.com/file/d/13kE6p-TrnPWX3gSlDthQUDP_U1iudI46/view)、[Wikipedia](https://drive.google.com/file/d/13TGC_yMnQ2-ebjh9hItJlODEOJWEpEYv/view)、[JPDB](https://drive.google.com/file/d/13ey69X6Kj3VDG9c1dSkgs8UaPFwJd95i/view)） |

---

## 英语

### 释义 / 用法 / 词频 / 分级

| 词典 | 类型 | 说明 | 获取 |
|---|---|---|---|
| **LDOCE5++** | 英汉 / 英英 | 朗文当代高级英语辞典第 5 版增强版，由 zitons 从 FreeMdict 的 LDOCE5++ V2.15 En-Cn 转换。释义用词限定在 2000 词以内，通俗易懂；带英美音标、●●● 核心词等级、S/W 口语 / 书面频次、语法框和词形变化，交叉引用可点击，可按自带词频排序；义项和例句使用原生列表，导入 Anki 不带样式表也能保留层级。分**英汉双解**和**纯英文**两版，各有标准和紧凑排版（紧凑版例句与译文同行） | zitons（[英汉双解](https://github.com/zitons/LDOCE5pp-EnCn-for-Yomitan/releases/download/v2026.10.19/LDOCE5pp_Yomitan_2026.10.19.zip)、[双解紧凑](https://github.com/zitons/LDOCE5pp-EnCn-for-Yomitan/releases/download/v2026.10.19/LDOCE5pp_Yomitan_2026.10.19_compact.zip)、[纯英文](https://github.com/zitons/LDOCE5pp-EnCn-for-Yomitan/releases/download/v2026.10.19/LDOCE5pp_Yomitan_2026.10.19_EN.zip)、[纯英文紧凑](https://github.com/zitons/LDOCE5pp-EnCn-for-Yomitan/releases/download/v2026.10.19/LDOCE5pp_Yomitan_2026.10.19_compact_EN.zip)；v2026.10.19，新版本见 [Releases](https://github.com/zitons/LDOCE5pp-EnCn-for-Yomitan/releases/latest)） |
| **OALD10** | 英汉 / 英英 | 牛津高阶第 10 版，用 [shoujocyber 的转换脚本](https://github.com/shoujocyber/OALD10-Yomitan-Converter)从 FreeMdict 的 OALDPEX 转出，保留搭配、词源、近义辨析等专栏，交叉引用可点击。分**标准双解**（英文释义加中文翻译）、**沉浸版**（正文纯英文，仅语法标签和导航保留中文）、**全英版**（不含中文）三版，例句与专栏较 LDOCE5++ 更丰富。成品仅发布在 Google Drive（GitHub Releases 不含附件），zip 无需解压直接导入 | shoujocyber（[标准双解](https://drive.google.com/file/d/1NhRrMl398okQ3wBm8hHp_CFWdYZIlSqM/view)、[沉浸版](https://drive.google.com/file/d/138zjDLrFKuhTSTZx-iNBM2zho3Hs0ZGt/view)、[全英版](https://drive.google.com/file/d/1mLyzyAzlAQ_wBVM3QzWN2-nI-e1hGXy7/view)；V3.3.0，新版本见 [Releases](https://github.com/shoujocyber/OALD10-Yomitan-Converter/releases/latest)） |
| OALD（Seth 版） | 英英 | Seth 制作的较早版牛津高阶转换；内容早于上方的 OALD10 | [MarvNC](https://github.com/MarvNC/yomichan-dictionaries/files/14957647/oald-release-yomitan.zip) |
| Merriam-Webster Unabridged | 英英 | 韦氏完整版（网页版 2024.07 MDX 转换），美式英语，收词、短语和习语远多于学习型词典。每个同形词单独成条，保留义项层级、尖括号例句和引文出处，词源和相关词默认折叠；已清除网页标签页、发音按钮、押韵词等残留及原 MDX 重复附带的词条。`takes`、`gave` 等变形和词条内的派生短语（`beat about the bush`）均可直接查到。约 53 MB，深浅主题自适应 | W1ght（[下载](https://github.com/W1ght/mw-unabridged-yomitan/releases/latest/download/mw-unabridged-yomitan.zip)；新版本见 [Releases](https://github.com/W1ght/mw-unabridged-yomitan/releases/latest)） |
| **韦氏高阶英汉双解** | 英汉 | 韦氏高阶学习词典（*Merriam-Webster's Advanced Learner's English Dictionary*）英汉双解，由 FreeMdict 的 v3.1.3 MDX 转换，释义浅显，偏美式。已清除原网页的导航、手机版重复内容、收藏和发音按钮；短语动词和习语单独成条，原词头下改为可点击的短语目录；`give up`、`gave it up`、`beating around the bush` 均可直接查到。沿用韦氏官网配色，深浅主题自适应 | W1ght（[下载](https://github.com/W1ght/mw-advanced-learners-yomitan/releases/latest/download/mw-advanced-learners-en-zh-yomitan.zip)；新版本见 [Releases](https://github.com/W1ght/mw-advanced-learners-yomitan/releases/latest)）；另有 MDX 版 [MALDPE](https://forum.freemdict.com/t/topic/25795)（约 9.1 万词头，作者在欧路词典上测试） |
| 韦氏大学词典 第 11 版（Collegiate） | 英英 MDX | 面向母语者的案头词典，难度高于学习型词典、体量精简于完整版，短语与习语覆盖出色。目前仅有 MDX 版，需在支持 MDX 的查词工具中使用；分普通版和带图片、发音的 Pic&Sound 版（mdd 约 214 MB） | [FreeMdict 下载目录](https://downloads.freemdict.com/Recommend/Collections/Merriam-Webster/) |
| **牛津短语动词词典 第 2 版** | 英汉 | *Oxford Phrasal Verbs Dictionary* 第 2 版英汉双解，专查短语动词，由 FreeMdict 的重构版 MDX 转换。每个短语动词单独成条，查询 `put up with` 直接显示对应释义；sb / sth 占位、斜杠与括号写法均展开为原文中可查的形式，`putting it off`、`came across`、`gave up` 等变形也能命中（短语较长，Yomitan 的扫描长度 Scan length 默认 16，调到 32 可避免截断）；`put`、`get` 等动词词头仅保留音标、习语和可点击的短语目录。保留双语例句、同义词、语法框和 KEY（最常用）标记，深浅主题自适应 | W1ght（[下载](https://github.com/W1ght/oxford-phrasal-verbs-yomitan/releases/latest/download/oxford-phrasal-verbs-2nd-yomitan.zip)；新版本见 [Releases](https://github.com/W1ght/oxford-phrasal-verbs-yomitan/releases/latest)；源 MDX 见 [FreeMdict 帖子](https://forum.freemdict.com/t/topic/44856)） |
| **柯林斯高阶英汉双解** | 英汉 | *Collins COBUILD Advanced Learner's English-Chinese Dictionary*，从物书堂 App 数据重新转换，比网上流传的第 8 版双解更新：增加了 CEFR 等级、句型（`[V n]`）和同类词框，例句全部附中文翻译。释义用完整句子写成（If you abandon a place…），本身就是用法说明。`abandon ship` 这类 PHRASE 义项和派生词按物书堂的搜索索引单独成条。沿用物书堂原版排版，深浅主题自适应，约 15 MB | W1ght（[下载](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/cobuild-advanced-en-zh.zip)；说明见 [monokakido-yomitan](https://github.com/W1ght/monokakido-yomitan)） |
| Collins English Dictionary 2024 | 英英 / 同义词 | *Collins English Dictionary with Thesaurus* 2024，英式英语大词典，20 万以上词条，附同义词词库；从物书堂 App 数据重新转换。`abandonment` 这类词条内的派生词、`abandon ship` 这类习语均可直接定位到所在段落。约 33 MB | W1ght（[下载](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/collins-english-dictionary-2024.zip)） |
| **Oxford Collocations Dictionary** | 英英搭配 | 牛津搭配词典，按词性和搭配类型分组列出常与该词连用的词，并配例句（`make / reach / take a decision`）。从物书堂 App 数据重新转换，约 5 MB | W1ght（[下载](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/oxford-collocations-dictionary.zip)） |
| Oxford Learner's Thesaurus | 近义词辨析 | 牛津学习者近义词词典，每组近义词一个词条（如 `stop¹ verb`），含共同释义、句型搭配和组内逐词辨析；查组内任一成员（`abandon`、`a bit much`）会列出它所在的全部组。从物书堂 App 数据重新转换，约 4 MB | W1ght（[下载](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/oxford-learners-thesaurus.zip)） |
| Practical English Usage（第 4 版） | 语法 / 用法 | Michael Swan 的语法与易错用法参考书。按书后索引查词，`since`、`used to`、`each` 直接跳到对应小节，带小节标题和返回主题的链接。从物书堂 App 数据重新转换，约 2 MB | W1ght（[下载](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/practical-english-usage-4.zip)） |
| LDOCE5++ / OALD10 等修订版 | 英汉 / 英英 / 英和 / 分级 | 上方 LDOCE5++、OALD10（双解 / 沉浸版）以及 ライトハウス英和第 7 版、研究社新英和大辞典第 6 版的 Fushi 修订版：补全词形还原规则（`abandoned`、`took off` 等变形可还原到词头）、修复损坏词头、清理残留 HTML；另附 OALD 分级（Oxford 3000/5000、CEFR、OPAL）与 COCA 6 万词词频 | W1ght（[Releases](https://github.com/W1ght/english-yomitan-commercial/releases/latest)；文件说明见 [README](https://github.com/W1ght/english-yomitan-commercial)） |
| Umbrella 英英合集 | 英英 / 词频 | Macmillan、New Oxford American、Cambridge、Longman、Wordset 等英英词典及 FLT 词频 | [Umbrella](https://drive.google.com/drive/folders/1APj14ap2yMv0WZvSCEGJq9jfMUpZy6Ao) |
| ECDICT | 英汉 | 简明英汉词典，约 78 万条；含音标、分词性中文释义与词形变化，并将柯林斯星级、牛津 3000 与考试范围整理为标签 | W1ght（[下载](https://github.com/W1ght/english-yomitan/releases/latest/download/ecdict-en-zh.zip)） |
| 维基词典清理版（wty-en-zh / wty-en-en） | 英汉 / 英英 | 收词广；剔除了 running → rin、better → bettor 这类噪声跳转，仅保留常规屈折变化；英英版收词最全，篇幅也较长 | W1ght（[英汉](https://github.com/W1ght/english-yomitan/releases/latest/download/wty-en-zh-cleaned.zip)、[英英](https://github.com/W1ght/english-yomitan/releases/latest/download/wty-en-en-cleaned.zip)） |
| Kaikki / Wiktionary English | 英英 / 英汉 | wty 原版，覆盖词形、词源、派生词和多个义项；噪声跳转较多，清理版见上一行 | <https://yomidevs.github.io/wiktionary-to-yomitan/download/> |
| ejdict | 英和 | 轻量英和词典 | 社区转换 |
| Apple EN-JA / EN-PT / EN-RU | 双语 | 从 Apple Dictionary 转换，英日、英葡、英俄方向按文件名区分 | Discord / [Proton](https://drive.proton.me/urls/XZRWCKDM54#Bnq28tvMixEm) / 社区转换 |
| wordfreq | 词频 | 多源合成的综合常用度词频 | W1ght（[下载](https://github.com/W1ght/english-yomitan/releases/latest/download/freq-wordfreq.zip)） |
| OpenSubtitles 2018 / SUBTLEX-UK / SUBTLEX-US | 词频 | 影视字幕口语词频（综合 / 英式 / 美式） | W1ght（[综合](https://github.com/W1ght/english-yomitan/releases/latest/download/freq-opensubtitles2018.zip)、[英式](https://github.com/W1ght/english-yomitan/releases/latest/download/freq-subtlexuk.zip)、[美式](https://github.com/W1ght/english-yomitan/releases/latest/download/freq-subtlexus.zip)） |
| BNC / Google Books / Google Web / Brown | 词频 | 书面与网页语料词频；其中 Ken 修订版清理了 Excel 日期错误、残片与噪声词 | W1ght（[BNC](https://github.com/W1ght/english-yomitan/releases/latest/download/freq-bnc.zip)、[Google Books](https://github.com/W1ght/english-yomitan/releases/latest/download/freq-google-books.zip)、[Google Web](https://github.com/W1ght/english-yomitan/releases/latest/download/freq-google-web.zip)、[Brown](https://github.com/W1ght/english-yomitan/releases/latest/download/freq-brown.zip)） |
| 短语词频（freq-phrases） | 短语词频 | 8.7 万个习语、固定搭配、短语动词在 Google 图书中的频率 | W1ght（[下载](https://github.com/W1ght/english-yomitan/releases/latest/download/freq-phrases.zip)） |
| 其他英语词频 | 词频 | COCA、CC100、Leipzig 等英语语料的词频 | Umbrella（[FLT](https://drive.google.com/file/d/1hpeA4Q-XKC6gcr_ovtMTlLn4ZjMbWVj3/view)、[yzk](https://drive.google.com/file/d/1ZStlY35mi3hq9yd-iS2WFLeXGbRo5A8W/view)） / [Proton](https://drive.proton.me/urls/X00PZRWG0R#O4eczudoY4Rn)（OpenSubtitles） / [Kuuuube](https://github.com/Kuuuube/yomitan-dictionaries) / [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) |
| 考试分级（level-exam） | 分级 | 中考、高考、四六级、考研、雅思、托福、GRE 词表标签 | W1ght（[下载](https://github.com/W1ght/english-yomitan/releases/latest/download/level-exam.zip)） |
| NGSL 分级（level-ngsl） | 分级 | NGSL 核心词及 NAWL、TSL、BSL 词表 | W1ght（[下载](https://github.com/W1ght/english-yomitan/releases/latest/download/level-ngsl.zip)） |
| 英语 IPA（ipa-en） | 读音 | 英音 / 美音 IPA，英美发音不同时会同时列出 | W1ght（[下载](https://github.com/W1ght/english-yomitan/releases/latest/download/ipa-en.zip)） |

### 英语离线发音库

| 文件 | 格式与体量 | 说明 | 获取 |
|---|---|---|---|
| `english_audio_us_uk.db` | Local Audio Server（`android.db`） / 约 7.3 GB | 离线真人英语发音库，收录约 29.5 万词（约 91 万条发音记录），英音与美音分开标注；来源涵盖 OALD10（英 / 美）、Cambridge EPD18（英 / 美）、Longman LPD3（英 / 美）、Merriam-Webster（英 / 美）、Collins（CED24 英音 + COBUILD 美音）与 Vocabulary.com（美音）。已逐条解码核查，清除静音、空白及混入的整段例句录音，并修正粘连与带编号词头。**Fushi** 可在本地音频数据库设置中直接添加（支持引用原文件不复制）；**Yomitan** 可配合 [Local Audio Server](https://github.com/yomidevs/local-audio-yomichan) 使用 | [Google Drive 直达](https://drive.google.com/file/d/1ce4A_6ptl6CPtroMyIPQilYPEg7OTzVd/view) / [发音目录](https://drive.google.com/drive/folders/1eXPkZFwRDtElBgna1v6POX0hUw4Q6_P-)（[构建与清理脚本](https://github.com/W1ght/english-yomitan/tree/main/scripts)） |

### 英和 / 物书堂

| 词典 | 类型 | 说明 | 获取 |
|---|---|---|---|
| [ウィズダム英和・和英辞典（第4版／第3版）](https://www.monokakido.jp/ja/dictionaries/wisdom3/index.html) | 英和・和英 | 学习型英和・和英，重视语法、句型搭配和自然表达 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/wisdom3/index.html) |
| [ジーニアス英和・和英辞典（第6版／第3版）](https://www.monokakido.jp/ja/dictionaries/g6/index.html) | 英和・和英 | 经典学习型英和・和英 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/g6/index.html) |
| [オーレックス英和・和英辞典（第3版／第2版）](https://www.monokakido.jp/ja/dictionaries/olex3/index.html) | 英和・和英 | 学习型辞典，面向高中至大学升学考试，兼顾写作和英语输出 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/olex3/index.html) |
| [ライトハウス英和辞典（第7版）](https://www.monokakido.jp/ja/dictionaries/lh7/index.html) | 英和 | 学习型英和，强调英语输出、语法和句型搭配 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/lh7/index.html) / [Caoimhe](https://drive.proton.me/urls/GH0GV6DMEC#RP55zc2DL8vD) / [W1ght 修订版](https://github.com/W1ght/english-yomitan-commercial/releases/latest) |
| [コンパスローズ英和辞典](https://www.monokakido.jp/ja/dictionaries/kcej/index.html) | 英和 | 学习型英和，侧重阅读和用法理解 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/kcej/index.html) |
| [コンパスローズ和英ライティング辞典](https://www.monokakido.jp/ja/dictionaries/crje/index.html) | 和英写作 | 和英写作与表达模板辞典 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/crje/index.html) |
| [ベーシックジーニアス英和辞典（第3版）](https://www.monokakido.jp/ja/dictionaries/bg3/index.html) | 英和 | 基础学习型英和，面向初中级 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/bg3/index.html) |
| [エースクラウン英和辞典（第4版）](https://www.monokakido.jp/ja/dictionaries/ace4/index.html) | 英和 | 基础学习型英和，兼顾读、听、说、写 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/ace4/index.html) |
| [ジーニアス英和大辞典](https://www.monokakido.jp/ja/dictionaries/gdai/index.html) | 英和大辞典 | 大型英和，适合深入查词义、例证和专业词汇 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/gdai/index.html) |
| [研究社 新英和大辞典 第6版](https://www.monokakido.jp/ja/dictionaries/knej/index.html) | 英和大辞典 | 大型英和，语义和用例覆盖广 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/knej/index.html) / [Caoimhe](https://drive.proton.me/urls/GH0GV6DMEC#RP55zc2DL8vD) / [W1ght 修订版](https://github.com/W1ght/english-yomitan-commercial/releases/latest) |
| [研究社 新和英大辞典](https://www.monokakido.jp/ja/dictionaries/knje/index.html) | 和英大辞典 | 大型和英，适合日英翻译和写作 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/knje/index.html) / [MarvNC](https://drive.google.com/file/d/12ygDc0cd1JazPxD_t86Er8U0bmOrzQvv/view) / [Shoui](https://drive.google.com/file/d/1fZCWwK_H5DJfnpyiDGfRaUhdQzgIDh0H/view) |
| [研究社 リーダーズ英和辞典 + リーダーズ・プラス](https://www.monokakido.jp/ja/dictionaries/readers/index.html) | 英和 | 阅读向英和，覆盖新闻、文学、专业术语和专有名词 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/readers/index.html) |
| [小学館 ランダムハウス英和大辞典（第2版）](https://www.monokakido.jp/ja/dictionaries/rhej/index.html) | 英和大辞典 | 大型英和，收录约 32.4 万词条 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/rhej/index.html) |
| [オックスフォード現代英英辞典（第10版）](https://www.monokakido.jp/ja/dictionaries/oald10/index.html) | 英英 | 牛津高阶（OALD）英英版，面向中高级学习者 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/oald10/index.html) |
| [オックスフォード現代英英和辞典（第10版）](https://www.monokakido.jp/ja/dictionaries/oalejd/index.html) | 英英和 | OALD 英文释义加日语译文 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/oalejd/index.html) |
| [オックスフォード アカデミック英英辞典](https://www.monokakido.jp/ja/dictionaries/oldae/index.html) | 学术英英 | 面向学术阅读和写作的英英辞典 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/oldae/index.html) |
| [Oxford Learner's Thesaurus](https://www.monokakido.jp/ja/dictionaries/olt/index.html) | 英英类语 | 学习者用英英近义词词典，适合辨析近义词 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/olt/index.html) / [W1ght Yomitan 版](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/oxford-learners-thesaurus.zip) |
| [Oxford Collocations Dictionary](https://www.monokakido.jp/ja/dictionaries/ocd/index.html) | 英英搭配 | 英语搭配词典，查自然搭配和写作用语 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/ocd/index.html) / [W1ght Yomitan 版](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/oxford-collocations-dictionary.zip) |
| [Practical English Usage](https://www.monokakido.jp/ja/dictionaries/peu4/index.html) | 语法 / 用法 | 英语语法和易错用法参考书 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/peu4/index.html) / [W1ght Yomitan 版](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/practical-english-usage-4.zip) |
| [Collins English Dictionary with Thesaurus 2024](https://www.monokakido.jp/ja/dictionaries/ced24/index.html) | 英英 / 类语 | 大型英英词典附同义词词库，20 万以上词条 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/ced24/index.html) / [W1ght Yomitan 版](https://github.com/W1ght/monokakido-yomitan/releases/latest/download/collins-english-dictionary-2024.zip) |
| [コウビルド英英辞典（第10版）](https://www.monokakido.jp/ja/dictionaries/ccab23/index.html) | 英英 | COBUILD 高级学习型英英，释义句式自然 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/ccab23/index.html) |
| [コウビルド英英辞典（米語版 第3版）](https://www.monokakido.jp/ja/dictionaries/ccaa23/index.html) | 英英 | COBUILD 美语版高级学习型英英 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/ccaa23/index.html) |
| [コウビルド英英和辞典（米語版 2023）](https://www.monokakido.jp/ja/dictionaries/ccaj23/index.html) | 英英和 | 面向日语使用者的 COBUILD 英英和辞典 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/ccaj23/index.html) |
| [コウビルド中級英英辞典（第5版）](https://www.monokakido.jp/ja/dictionaries/ccib23/index.html) / [初級英英辞典（第4版）](https://www.monokakido.jp/ja/dictionaries/ccpb23/index.html) | 英英 | COBUILD 中级、初级学习型英英 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/index.html) |
| [研究社 新編英和活用大辞典](https://www.monokakido.jp/ja/dictionaries/kec/index.html) | 搭配 / 活用 | 收录 38 万用例，按搭配和句型查自然表达 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/kec/index.html) |
| [三省堂 クラウン英語イディオム辞典](https://www.monokakido.jp/ja/dictionaries/scid/index.html) / [句動詞辞典](https://www.monokakido.jp/ja/dictionaries/scpv/index.html) | 习语 / 短语动词 | 英语习语和短语动词专题辞典 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/index.html) |
| [小学館 オックスフォード 英語類語辞典](https://www.monokakido.jp/ja/dictionaries/soejt/index.html) | 类语 | 日语讲解的牛津英语近义词辞典 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/soejt/index.html) / [Caoimhe](https://drive.proton.me/urls/GH0GV6DMEC#RP55zc2DL8vD) |
| [小学館 オックスフォード 英語コロケーション辞典](https://www.monokakido.jp/ja/dictionaries/soejcd/index.html) | 搭配 | 日语讲解的牛津英语搭配辞典 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/soejcd/index.html) |
| [研究社 英語の数量表現辞典](https://www.monokakido.jp/ja/dictionaries/gqe/index.html) | 用法 / 表达 | 数量表达主题辞典，可从日语或主题查英语表达 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/gqe/index.html) |
| 研究社 新英和中辞典 第6版 | 英和 | 中型英和辞典，FreeMdict 论坛有社区转换版 | <https://forum.freemdict.com/t/topic/7919> |
| プログレッシブ英和中辞典 第5版 | 英和 | 中型英和辞典，社区版由 LogoVista 来源转换 | Discord |
| Apple EN-JA | 英和 | 从 Apple Dictionary 转换的英和词典 | Discord / 社区转换 |

---

## 韩语

### 韩中（KO-ZH）

| 词典 | 说明 | 获取 |
|---|---|---|
| KRDICT 韩中（KO-ZH KRDICT） | 韩国国立国语院《한국어기초사전》（韩国语学习词典）的简体中文版，55,135 个词头，中文释义由国立国语院官方提供；分带例句和不带例句（`no examples`）两个包。v2（2026-12-03）新增的「名词 + 助词缩约」还原需等 Yomitan 后续版本才生效 | [Lyroxide](https://github.com/Lyroxide/yomitan-ko-dic/releases/latest)（文件名 `KO-ZH.KRDICT`） |
| kty-ko-zh | 来自中文维基词典的韩语词条；体量较小、覆盖有限 | <https://yomidevs.github.io/wiktionary-to-yomitan/download/>（源语言 Korean、目标语言 Chinese） |

### 其他韩语词典

| 词典 | 说明 | 获取 |
|---|---|---|
| kty-ko-en | 来自英文维基词典的韩语词条（韩英） | <https://yomidevs.github.io/wiktionary-to-yomitan/download/> |
| Lyroxide 韩语词典 | Lyroxide 维护的韩语词典合集，含单语和多种外语方向 | <https://github.com/Lyroxide/yomitan-ko-dic> |
| OPENDICT | 韩国国立国语院的开放式单语词典（우리말샘） | [Lyroxide](https://github.com/Lyroxide/yomitan-ko-dic/releases) |
| STDICT / 표준국어대사전 | 韩国国立国语院《标准国语大辞典》，韩语单语 | [Lyroxide](https://github.com/Lyroxide/yomitan-ko-dic/releases) |
| KRDICT / 한국어기초사전 | 单语或双语的基础韩语词典；Lyroxide 版有单语版和中、英、日等 11 种外语释义版 | [Lyroxide](https://github.com/Lyroxide/yomitan-ko-dic/releases) / [jarjumarvin](https://github.com/jarjumarvin/yomichan_krdict) / Shoui（[KO-KO](https://drive.google.com/file/d/1LTP_p0s6z4qxlLk6tfKMkYvJn4E9aZbe/view)、[KO-EN](https://drive.google.com/file/d/1M-opD4HupRENzO_sbTJPsBnqAwV8jRAE/view)） |
| Hanja Dictionary | 韩语汉字（Hanja）词典，用于查阅韩语汉字词对应的汉字 | [jarjumarvin](https://github.com/jarjumarvin/yomichan_krdict) / [peldas](https://github.com/peldas/yomitan-dicts#korean-english) |
| Conjugation Dictionary | 韩语活用词典，可查动词、形容词的变形 | [jarjumarvin](https://github.com/jarjumarvin/yomichan_krdict) |
| CC100 Korean | 基于 CC100 网页语料的韩语词频 | [Lyroxide](https://github.com/Lyroxide/yomitan-ko-dic/releases) / [Kuuuube](https://github.com/Kuuuube/yomitan-dictionaries) |
| JP-KR / KR-JP | 日韩、韩日词典，社区从 FreeMdict 等来源转换 | [FreeMdict](https://forum.freemdict.com) / Discord / Shoui（[KRDICT KR-JP](https://drive.google.com/file/d/1SHha65hWxuKnOIkA8iCQyZf9Ty2-ngJu/view)、[NAVER KR-JP](https://drive.google.com/file/d/1WPv__l--9_0_byqbE211ZRWcIpHvOVlA/view)） |
| [小学館 韓日・日韓辞典（改訂版）](https://www.monokakido.jp/ja/dictionaries/skj2/index.html) | 韩日・日韩双向词典，为《朝鮮語辞典》的改订新版 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/skj2/index.html) |

---

## 物书堂词典索引

[物书堂官网入口](https://www.monokakido.jp/ja/dictionaries/app/index.html)。下表按内容类型归纳，具体信息以各词典的官网页面为准。

| 分类 | 词典 | 官网详情页说明 | 获取 |
|---|---|---|---|
| 国語 | [精選版 日本国語大辞典](https://www.monokakido.jp/ja/dictionaries/nds/index.html) / [大辞林４](https://www.monokakido.jp/ja/dictionaries/daijirin2/index.html) / [大辞泉](https://www.monokakido.jp/ja/dictionaries/daijisen2/index.html) | 精選版为大型国语词典；大辞林、大辞泉为中型国语词典 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/index.html) |
| 国語 | [旺文社国語辞典 第十二版](https://www.monokakido.jp/ja/dictionaries/oko12/index.html) / [新選国語辞典 第十版](https://www.monokakido.jp/ja/dictionaries/ssko10/index.html) / [岩波 国語辞典 第八版](https://www.monokakido.jp/ja/dictionaries/ik8/index.html) / [明鏡国語辞典 第三版](https://www.monokakido.jp/ja/dictionaries/mk3/index.html) | 小型国语词典，适合学习及查询现代语规范、用法和语感 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/index.html) |
| 国語 | [三省堂 現代新国語辞典 第七版](https://www.monokakido.jp/ja/dictionaries/gskok7/index.html) / [新明解国語辞典 第八版](https://www.monokakido.jp/ja/dictionaries/smk8/index.html) / [三省堂国語辞典 第八版](https://www.monokakido.jp/ja/dictionaries/sankoku8/index.html) / [使える！ 用字用語辞典 第2版](https://www.monokakido.jp/ja/dictionaries/youjiyougo2/index.html) | 依次为：紧贴高中教材、畅销国语词典、收录时代新语、媒体用字用语 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/index.html) |
| アクセント | [NHK 日本語発音アクセント新辞典](https://www.monokakido.jp/ja/dictionaries/nhkaccent2/index.html) | 现代日语发音与声调资料 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/nhkaccent2/index.html) |
| 類語・表現 | [角川類語新辞典](https://www.monokakido.jp/ja/dictionaries/ruigo/index.html) / [日本語シソーラス 類語検索辞典](https://www.monokakido.jp/ja/dictionaries/the2/index.html) / [品格語辞典](https://www.monokakido.jp/ja/dictionaries/hinkaku/index.html) / [無礼語辞典](https://www.monokakido.jp/ja/dictionaries/bureigo/index.html) / [絶賛語辞典](https://www.monokakido.jp/ja/dictionaries/zessango/index.html) / [研究社 日本語コロケーション辞典](https://www.monokakido.jp/ja/dictionaries/kjcl/index.html) | 近义词、同义替换、褒贬表达、搭配关系 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/index.html) |
| 古語 | [旺文社 古語辞典 第十一版](https://www.monokakido.jp/ja/dictionaries/okg11/index.html) / [三省堂 全訳読解古語辞典 第五版](https://www.monokakido.jp/ja/dictionaries/skogo/index.html) / [旺文社 全訳古語辞典 第五版](https://www.monokakido.jp/ja/dictionaries/kogo3/index.html) | 高中古文、升学考试与授课、全译古语 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/index.html) |
| 漢和・漢字 | [全訳 漢辞海 第五版](https://www.monokakido.jp/ja/dictionaries/kanjikai5/index.html) / [旺文社漢字典 第四版](https://www.monokakido.jp/ja/dictionaries/kjt/index.html) / [角川新字源 改訂新版](https://www.monokakido.jp/ja/dictionaries/shinjigen2/index.html) / [漢検漢字辞典 第二版](https://www.monokakido.jp/ja/dictionaries/kankenkj2/index.html) / [漢詩創作のための詩語集](https://www.monokakido.jp/ja/dictionaries/shigoshu/index.html) | 汉和、汉文学习、汉检、汉诗创作 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/index.html) |
| 専門用語 | [有斐閣法律学小辞典](https://www.monokakido.jp/ja/dictionaries/ydls6/index.html) / [有斐閣法律用語辞典](https://www.monokakido.jp/ja/dictionaries/ydl/index.html) / [有斐閣 現代心理学辞典](https://www.monokakido.jp/ja/dictionaries/ydp/index.html) | 法律学、法律术语、心理学 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/index.html) |
| 日本語学習 | [日本語文型辞典（英語版）](https://www.monokakido.jp/ja/dictionaries/jgp/index.html) / [日本語文法辞典（基本編）改訂第2版](https://www.monokakido.jp/ja/dictionaries/jgdb/index.html) / [日本語文法辞典（上級編）](https://www.monokakido.jp/ja/dictionaries/jgda/index.html) / [KANJI IN CONTEXT](https://www.monokakido.jp/ja/dictionaries/kic/index.html) | 日语教育：句型、初级 / 高级语法、中高级汉字与词汇 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/index.html) |
| 英語 | [研究社 新英和大辞典 第6版](https://www.monokakido.jp/ja/dictionaries/knej/index.html) / [オックスフォード英語類語辞典](https://www.monokakido.jp/ja/dictionaries/soejt/index.html) / [ライトハウス英和辞典 第7版](https://www.monokakido.jp/ja/dictionaries/lh7/index.html) | 此处仅列举部分代表辞典，完整英和与英英清单见上方「英和 / 物书堂」 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/index.html) / [Caoimhe](https://drive.proton.me/urls/GH0GV6DMEC#RP55zc2DL8vD) |
| 韓国語 | [小学館 韓日・日韓辞典（改訂版）](https://www.monokakido.jp/ja/dictionaries/skj2/index.html) | 韩日・日韩辞典 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/skj2/index.html) |
| その他 | [プログレッシブ タイ語辞典](https://www.monokakido.jp/ja/dictionaries/thai/index.html) / [研究社 羅和辞典](https://www.monokakido.jp/ja/dictionaries/kelj/index.html) / 仏独伊西葡露各辞典 | 泰语、拉丁语及法、德、意、西、葡、俄等双语辞典 | [物书堂官网](https://www.monokakido.jp/ja/dictionaries/index.html) |

---

## 其他语言

### Wiktionary / Kaikki 通用词典

`wiktionary-to-yomitan` 的下载页支持大量源语言和一批目标语言，常见方向包括 English、Japanese、Chinese、Korean、German、Spanish、French、Portuguese、Russian、Italian、Indonesian、Thai、Vietnamese、Turkish、Polish、Greek、Dutch 等，也有许多小语种、古代语言和方言。下载入口：<https://yomidevs.github.io/wiktionary-to-yomitan/download/>。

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
| 芬兰语 | wty 提供芬兰语（Finnish）源语言词典 | [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) |
| 波兰语 / 希腊语 / 土耳其语 / 罗马尼亚语等 | wty 提供多种语言；Migaku 转换包中另有 Dexonline、PONS 等 | [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / [Proton](https://drive.proton.me/urls/15W1X5MVRW#4IxSXZfT8fmN)（Migaku 转换） |

### 亚洲 / 中东 / 其他

| 语言 | 词典 | 获取 |
|---|---|---|
| 阿拉伯语 | kty-ar-en；Egyptian / Gulf / MSA / Levantine 等 wty 源语言；深辞海 日本語アラビア語大辞典；Various Language Dictionaries to Arabic | [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / [kaihouguide](https://drive.google.com/drive/folders/1xe0wTHq9BI08lQdouOBLUrKML1abemB5)（各语言→阿拉伯语） / [Shoui](https://drive.google.com/file/d/1GmyTBNknfaM7H4aPafLsphCZYEvCWq50/view)（深辞海） |
| 波斯语 | kty-fa-en、Babylon Farsi、Dehkhoda/Moein | [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / Google Drive |
| 泰语 | kty-th-en、Thai-Thai、Thai-English、JTDIC Thai-Japanese、Mandarin-Thai、Lexitron | [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / [Proton](https://drive.proton.me/urls/E4AW4RQY1C#1vVfvTgN5kBi) / Discord |
| 越南语 | kty-vi-en、stardict-vi、star_nhatviet、JaViDic | <https://github.com/dynamotn/stardict-vi> / [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) / Discord |
| 老挝语 | Lao-Lao、Lao-English | [Proton](https://drive.proton.me/urls/MN8VFEQPEM#bRKnaefged8i) |
| 印尼语 | Indonesian-English；wty 也提供印尼语 | [Kamata954](https://github.com/Kamata954/indonesian-yomichan-dictionary) / [wty](https://yomidevs.github.io/wiktionary-to-yomitan/download/) |
| 蒙古语 | Japanese-Mongolian 日・モ辞典，分带例句和不带例句两个版本 | [MarvNC](https://github.com/MarvNC/yomichan-dictionaries/raw/master/dl/%5BJP-Mongolian%5D%20Japanese-Mongolian%20%E6%97%A5%E3%83%BB%E3%83%A2%E8%BE%9E%E5%85%B8.zip) |
