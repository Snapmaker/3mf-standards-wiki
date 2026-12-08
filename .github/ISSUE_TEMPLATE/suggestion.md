---
name: "建议 Suggestion"
about: "补充或改进内容，或提出规范变更提案 / Propose an addition or an improvement, or a change to the specification"
title: "[Suggestion] "
labels: ["suggestion"]
---

<!-- 流程说明见仓库根目录的 CONTRIBUTING.md。中英文均可填写。 -->
<!-- The process is described in CONTRIBUTING.md at the repository root. Write in Chinese or English. -->

**涉及页面 / Page(s)**

<!-- 新增页面写打算放的目录和文件名 / For a new page, the directory and file name you propose -->

**建议 / Suggestion**

<!-- 想补充或改进什么，改完后页面应该说什么 / What to add or improve, and what the page should say afterwards -->

**为什么 / Why**

<!-- 现在哪里不够用：看不懂、缺示例、内容过时、与另一页矛盾等 / What is not good enough today: unclear, no example, out of date, contradicts another page, ... -->

**软件版本 / Software version**

<!-- 例如 / e.g. Snapmaker Orca 2.4.0 -->

**这是哪一类 / Which kind is it**

- [ ] 内容改进：补充说明、示例、新页面、结构调整，不改变任何要求 / Improvement to the content: an explanation, an example, a new page, a restructuring. It changes no requirement.
- [ ] 规范变更：增删改字段、类型、版本规则、兼容性要求，或修改「应 / 不应」表述 / Change to the specification: add, remove or change a field, a type, a version rule or a compatibility requirement, or change a normative 应 / 不应 ("shall / shall not") statement

规范变更要先评审，再改页面。勾选了第二项，请填写下面的「提案」部分。只改错字、断链或不改变意思的措辞，可以直接提 PR。
A change to the specification is reviewed before any page is edited. If you ticked the second box, fill in the proposal below. For a typo, a broken link or wording that keeps the meaning, open a pull request directly.

### 提案 / Proposal

<!-- 仅规范变更需要填写 / Only for a change to the specification -->

- **动机 / Motivation**：要解决什么问题，不改会怎样 / the problem to solve, and what happens if nothing changes
- **变更内容 / Change**：修改前的原文，修改后的文本 / the current text, and the proposed text
- **影响面 / Impact**：哪些写入端、读取端、固件或第三方工具受影响；新版软件开旧文件、旧版软件开新文件分别会怎样；哪些页面和条款要同步修改 / which writers, readers, firmware or third-party tools are affected; how new software opens old files and old software opens new files; which pages and clauses must change together
- **样例 / Sample**：最小的可复现文件或字段片段 / a minimal file or field fragment that reproduces the case
- **迁移与版本 / Migration and version**：是否需要新的版本号、兼容处理或迁移说明 / whether a new version number, compatibility handling or a migration note is needed
