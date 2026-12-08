# 贡献指南 / Contributing

[中文](#中文) · [English](#english)

## 中文

本仓库是 Snapmaker Orca 的文件格式规范与使用文档。全部内容是未经技术文档评审的草案，欢迎修订。本指南说明怎么报告问题、怎么提交修改，以及提交前要做什么。

### 现状：全部是草案

- 全库内容尚未经过技术文档评审，按 Snapmaker Orca 2.4.x 整理，可能有错漏，或与软件实际行为不一致。每个 wiki 页面顶部都有草案状态提示。
- 页面与软件不一致时，以软件实际行为为准。
- 标有「待定」的内容尚未定论，不要当作结论引用。
- 发现问题欢迎修订：报告问题、直接修改页面、提出变更，都是在帮助这个仓库。

### 报告问题

在仓库的 Issues 页面新建 Issue，按情况选一个模板：

| 模板 | 什么时候用 | 标签 |
|---|---|---|
| 勘误（Errata） | 页面有错：错字、断链、失效锚点，或说法与软件实际行为不符 | `errata` |
| 建议（Suggestion） | 缺内容或可以改进：补充说明、增加示例、调整结构、新增页面；规范变更提案也用它 | `suggestion` |
| 提问（Question） | 页面看不懂，或找不到答案 | `question` |

模板会要求填写页面路径、问题所在、应该是什么（或建议、问题）和软件版本。信息齐全的 Issue 更容易被处理。问得清楚的提问也能帮助改进页面。

### 提交修改

先判断改动属于哪一类。

**小修正：直接提 PR。**

- 错字、断链、失效锚点、格式、图片路径。
- 不改变意思的措辞调整。
- 补充解释、术语对齐、增加示例、拆分长页，且不改变「应 / 不应 / 可 / 待定」的效力。
- 更正与软件实际行为不符的事实描述，例如默认值、取值范围；请在 PR 里写明依据。要改的是一条要求而不是事实时，按规范变更处理。

**规范变更：先提提案 Issue，评审通过后再改。**

- 增删改字段、类型、版本规则、兼容性要求。
- 修改「应 / 不应」等规范性表述。
- 新增配置键，或改变示例所依据的语义。

怎么判断：改完后，文件读取端或写入端的行为要不要跟着变？要，就是规范变更。是把已有事实说清楚，还是新增一条要求？新增要求，就是规范变更。拿不准时按规范变更处理，评审时可以降级。

提案用「建议」模板（`suggestion`）提交，写清五件事：

1. **动机**：要解决什么问题，不改会怎样。
2. **变更内容**：修改前的原文，修改后的文本。
3. **影响面**：哪些写入端、读取端、固件或第三方工具受影响；新版软件开旧文件、旧版软件开新文件分别会怎样；哪些页面和条款要同步修改。
4. **样例**：最小的可复现文件或字段片段。
5. **迁移与版本**：是否需要新的版本号、兼容处理或迁移说明。

提案通过后，再开实现 PR，并在 PR 描述里链接提案。

### 提交前

1. 读 [AGENTS.md](AGENTS.md)：目录归属、命名、链接、图片、Callout、文风等写作约定都在里面。
2. 新页面必须从已有页面链接进去，例如 [Wiki 首页](wiki/home.md) 或所属总览页。没有入口的页面不能合入。
3. `wiki/settings/` 下的页面正文全英文。
4. 页面顶部的草案状态提示由工具生成，不手写、不手改、不手删。新增页面后运行 `python tools/kb_index/draft_notice.py`，提示会自动加上。提示文案在 [tools/kb_index/spec_meta.json](tools/kb_index/spec_meta.json) 的 `draft_notice` 里维护。
5. 在本地运行下面的检查，全部通过再提交。CI 运行的是同样五项。

   ```bash
   python tools/kb_index/build_index.py --check
   python tools/kb_index/build_field_dictionary.py --check
   python tools/kb_index/check_links.py
   python tools/kb_index/draft_notice.py --check
   python -m unittest discover -s tools/kb_index/tests
   ```

   新增或修改了索引覆盖的页面，先运行 `python tools/kb_index/build_index.py` 重建；修改了字段字典源数据，先运行 `python tools/kb_index/build_field_dictionary.py` 重建。

6. 提 PR 时，描述会自动填入[检查清单模板](.github/pull_request_template.md)，请逐项确认。

### 接下来会发生什么

维护者会审阅 Issue 和 PR。专题维护者名单和响应时限尚未确定（待定）。

## English

This repository holds the file format specifications and user documentation of Snapmaker Orca. Everything in it is a draft that has not been reviewed by technical writers, and corrections are welcome. This guide explains how to report a problem, how to propose a change, and what to check before you submit.

### Status: everything is a draft

- Nothing here has been reviewed by technical writers yet. The content is written against Snapmaker Orca 2.4.x and may contain mistakes or disagree with the software's actual behavior. Every wiki page carries a draft notice at the top.
- When a page disagrees with the software, the software's actual behavior takes precedence.
- Anything marked 「待定」 (to be decided) is not settled. Do not cite it as a conclusion.
- Corrections are welcome: reporting a problem, fixing a page yourself and proposing a change all help this repository.

### Reporting a problem

Open an issue from the repository's Issues page and pick the template that fits:

| Template | Use it when | Label |
|---|---|---|
| Errata (勘误) | A page is wrong: a typo, a broken link, a dead anchor, or text that disagrees with the software | `errata` |
| Suggestion (建议) | Something is missing or could be better: an explanation, an example, a restructuring, a new page. Proposals to change the specification go here too | `suggestion` |
| Question (提问) | A page is unclear, or you cannot find the answer | `question` |

Each template asks for the page path, what is wrong, what it should say (or the suggestion or question), and your software version. The more of it you fill in, the easier the issue is to act on. A clearly asked question helps improve the page too.

### Proposing a change

Decide first which kind of change it is.

**A small fix goes straight to a pull request.**

- Typos, broken links, dead anchors, formatting, image paths.
- Rewording that does not change the meaning.
- Added explanations, aligned terms, added examples, splitting a long page, as long as the force of 「应 / 不应 / 可 / 待定」 ("shall / shall not / may / to be decided") statements stays the same.
- Correcting a fact that disagrees with the software, such as a default value or a value range; state the evidence in the pull request. If the change is to a requirement rather than to a fact, it is a change to the specification.

**A change to the specification needs a proposal issue and a review before any page is changed.**

- Adding, removing or changing a field, a type, a version rule or a compatibility requirement.
- Changing a normative statement such as 「应 / 不应」 ("shall / shall not").
- Adding a configuration key, or changing the semantics that an example relies on.

How to tell: once the change is made, does the behavior of whoever reads or writes the file have to change too? Then it is a change to the specification. Are you only stating an existing fact more clearly, or adding a new requirement? A new requirement is a change to the specification. When in doubt, treat it as a change to the specification; the review can downgrade it.

Submit the proposal with the Suggestion template (`suggestion`) and state five things:

1. **Motivation**: the problem to solve, and what happens if nothing changes.
2. **Change**: the current text, and the proposed text.
3. **Impact**: which writers, readers, firmware or third-party tools are affected; how new software opens old files and old software opens new files; which pages and clauses must change together.
4. **Sample**: a minimal file or field fragment that reproduces the case.
5. **Migration and version**: whether a new version number, compatibility handling or a migration note is needed.

Once the proposal is agreed, open the pull request that implements it and link the proposal in its description.

### Before you submit

1. Read [AGENTS.md](AGENTS.md). It holds the writing conventions: directories, naming, links, images, callouts and style.
2. A new page must be linked from an existing page, such as the [wiki home page](wiki/home.md) or the matching overview page. A page with no entry point cannot be merged.
3. Pages under `wiki/settings/` are English only.
4. The draft notice at the top of each page is generated by a tool. Do not write, edit or delete it by hand. After adding a page, run `python tools/kb_index/draft_notice.py` and the notice is inserted. The wording is maintained in the `draft_notice` object of [tools/kb_index/spec_meta.json](tools/kb_index/spec_meta.json).
5. Run the checks below locally and submit only when they all pass. CI runs the same five checks.

   ```bash
   python tools/kb_index/build_index.py --check
   python tools/kb_index/build_field_dictionary.py --check
   python tools/kb_index/check_links.py
   python tools/kb_index/draft_notice.py --check
   python -m unittest discover -s tools/kb_index/tests
   ```

   After adding or changing a page the index covers, rebuild it first with `python tools/kb_index/build_index.py`; after changing the field dictionary source data, rebuild it first with `python tools/kb_index/build_field_dictionary.py`.

6. When you open a pull request, its description is prefilled with the [checklist template](.github/pull_request_template.md). Confirm each item.

### What happens next

Maintainers review issues and pull requests. Which maintainers own which topic, and how quickly they respond, is not decided yet (to be defined).
