# AGENTS.md — 本仓库 wiki 约定

本仓库是团队 wiki（3MF 专题先行，后续扩展为软件完整文档）。人类贡献者和 AI 都遵守本文件。

贡献流程、问题反馈方式（勘误 / 建议 / 提问）和变更分级见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 目录结构

顶级目录即分类法。新页面放进匹配的目录；没有合适的目录时先在 AGENTS.md/home.md 登记再建。

| 目录 | 状态 | 放什么 |
|---|---|---|
| `wiki/specification/3mf/` | 现有 | 3MF 文件格式专题：`3mf_standard.md` 为工程文件规范正文；`project_settings_config.md`、`model_settings_config.md`、`plate_n_json.md`、`3mf_version_management.md` 为配套文档 |
| `wiki/specification/gcode.3mf/` | 现有 | gcode.3mf 嵌入式格式专题：`gcode_3mf_standard.md` 容器规范、`gcode_standard.md` G-code 文件规范、`gcode_3mf_interaction_fields.md` 两端交互字段对照 |
| `wiki/images/` | 按需建 | wiki 图片集中存放，按主题建子目录 |
| `wiki/settings/printer/` `wiki/settings/filament/` `wiki/settings/process/` | 现有 | 设置参数每键一文档。子目录名按软件 UI 三个设置标签页（Printer/Filament/Process）命名，对应上游 wiki 的 `printer_settings`/`material_settings`/`print_settings`。跨键主题页用 `_reference.md` 后缀放在对应分组目录，只讲一组参数的配合关系，不是键页、不进入字段字典 |
| `wiki/preset/` | 现有 | 预设体系文档：命名与继承规范，耗材/工艺/打印机预设文件格式标准 |
| `wiki/general_settings/` `wiki/cli/` `wiki/developer_reference/` | 现有（支撑页） | 键页元数据支撑页（`option_mode` / `option_type` / `built_in_placeholders_variables` / `cli_mode`，2026-11-19 自上游移植并修订）；General Settings 已补 import/export、keyboard shortcuts、transfer/discard changes，CLI 已补 actions/transform/misc；其余内容随软件完整文档阶段扩充，**目录名与上游 OrcaSlicer wiki 一致** |
| `wiki/user_profiles/` | 现有（试行） | 用户配置目录、`user` 预设目录、备份与迁移；**目录名与上游 OrcaSlicer wiki 一致** |
| `wiki/calibration/` | 现有（试行） | 用户校准流程：温度、流量比例、Pressure Advance、最大体积速度、回抽、Cornering、VFA；目录名与上游 OrcaSlicer wiki 一致 |
| `wiki/print_prepare/` | 现有（试行） | Prepare 页工具：工具栏、对象操作、可变层高、切割、布尔、绘画、STL 转换、自动定向/摆放、对象集、Emboss、装配工具；目录名与上游 OrcaSlicer wiki 一致 |
| `wiki/guides/` | 现有（试行） | 用户指南：校准流程、创建预设；目录名与上游 OrcaSlicer wiki 一致 |
| `wiki/releases/` | 预留 | 软件完整文档阶段启用，**目录名与上游 OrcaSlicer wiki 一致**，便于对照迁移 |
| `wiki/design/` `wiki/plugins/` `wiki/speed_dial/` `wiki/publishing_3mf/` | 预留（当前 fork 未包含） | 上游 OrcaSlicer 已有、Snapmaker Orca 当前版本无对应功能；待上游基线升级并确认功能后再启用，目录名保持与上游一致 |

仓库级目录：`tools/kb_index/` 放 Agent 索引生成器、字段字典源数据与维护者元数据（`search_terms.json`、`spec_meta.json`、`field_dictionary.csv`），以及页面检查工具和它们的单元测试（`tests/`）；`index/` 放生成产物 `kb_index.json`、`field_dictionary.json`。两者不进 wiki 正文，发布约定与 wiki 相同。

## 命名

- 文件名全小写 `snake_case`：`[a-z0-9]` 单词以 `_` 连接（如 `project_settings_config.md`）
- 同一专题的页面带组前缀（3MF 专题统一 `3mf_` 前缀；配置文件专题页按文件名命名，如 `project_settings_config.md`；校准类可用 `_calib` 后缀，参照上游）
- 设置主题页（跨键导读）用 `_reference` 后缀，例如 `infill_patterns_reference.md`，放在对应分组目录；键页仍用纯键名，两者不混用
- 文件名保持全局唯一（不只在同目录内唯一），为将来迁 GitHub Wiki / mkdocs 扁平 URL 留余地
- 文件名用英文，正文用中文
- 正文引用变量、CLI 参数、预设字段时保留原始拼写（如 `required_nozzle_HRC`、`--required-nozzle-HRC`）；文件名、URL、索引键保持全小写，检索不区分大小写

## 内链

- 用相对路径带 `.md` 扩展名：`[参数覆盖](model_settings_config.md)`
- 锚点用 kebab-case 指向真实标题（标题里的编号和空格都算）：`[x](3mf_version_management.md#3-五层版本标识)`
- 独立页面（专题、规范正文、总览页）标题下第二行放面包屑：`← [Wiki 首页](../home.md)`（层级更深时相应加 `../`）
- 设置键页面（`wiki/settings/`）用 `> Location: Tab → 分组 → UI 区块` 行替代面包屑
- **草案状态提示**：全库未经技术文档评审，所有 wiki 页面在标题区块带一个草案状态 alert（`[!IMPORTANT]` 独占一行，标题加粗在第二行，正文在第三行）：规范页标题 `规范状态：…`、其他中文页 `文档状态：…`、`wiki/settings/` 英文页 `Documentation status: …`；键页放在 Location 标注块与 `---` 之间，其余页面放在面包屑下，首页用自己的 callout。文案在 `tools/kb_index/spec_meta.json` 的 `draft_notice` 维护，用 `python tools/kb_index/draft_notice.py` 同步到页面，不手写也不手删。规范页和软件文档页的某个专题评审通过后，先改 `spec_meta.json` 里该专题的 `status`，再运行一次，提示自动移除；设置参数页目前没有登记评审状态，摘除方式待定
- **孤儿页规则**：新页面必须被 `wiki/home.md`（或其他页面）链接，否则不许合入——没有入口的页面等于不存在

## 图片

- wiki 图片放 `wiki/images/<主题>/`，不要散在页面旁边
- 用相对路径引用，alt 文本必填且描述内容：`![打印板预览示例](images/3mf/plate_preview.png)`
- **图片一律本地化：不得直链上游仓库**（OrcaSlicer_WIKI 等外链图床），先下载进 `wiki/images/` 再引用
- 纯文字能说清的（表格、公式、代码）不用图片

## 链接

- **正文不得链接到 OrcaSlicer 上游原始路径**（wiki 页 / PR / issue / release）：有本地对应页的改链本地页，没有的写纯文字（如"upstream PR 12669"）；上游资料作"深入阅读"引用时同样只留文字描述不放超链

## Callouts

用 GitHub alerts 语法，不要用加粗/引用块 improvisation。**标记 `[!NOTE]` 等必须独占一行**（后面接文字 GitHub 不渲染成 alert，标记会原样露出）；标题写第二行，可加粗：

```markdown
> [!NOTE]
> **标题（可选）**
> 内容
```

## 文风

- wiki 面向新人：简洁、说人话，一页讲清一件事；长页顶部放目录
- 证据链（样本清单、逐项对账、代码行号）不放 wiki 正文，留在内部工作记录
- **不暴露实现细节**：`wiki/settings/` 键页与总览页、`wiki/general_settings/` `wiki/cli/` `wiki/developer_reference/` 支撑页不写源文件名/类名/原始类型名（`coXxx`）/仓库路径，指称软件时用"软件 / 当前软件版本 / Snapmaker Orca"；规范正文（`specification/`）引用源码仍按下文"源码引用"规则执行
- 涉及未定论的结论，标注"待定"，不要写成已定论
- **例外**：`wiki/settings/` 目录页面正文**全英文**（含占位页模板与总览页），标注行用英文（`> Status:` / `> Visibility:` / `> G-code embedded name:` / `> Also in this section:` / `> Documentation status:`）

## 源码引用

引用源码时写相对路径 + 文件定位，不写绝对路径（各人 checkout 位置不同）：

```markdown
序列化代码位于 `src/libslic3r/Format/bbs_3mf.cpp`（Snapmaker Orca 源码）
```

## Agent 读取协议

本节供把仓库根目录作为只读知识库的 Agent 使用。

- **读取顺序**：`README.md` → `AGENTS.md` → `wiki/home.md`；按需打开相关章节，不要通读全库。
- **检索路径**：
  - 格式问题 → `wiki/specification/3mf/`、`wiki/specification/gcode.3mf/`；先定位条款号，再读正文。
  - 预设问题 → `wiki/preset/`。
  - 参数问题 → `wiki/settings/<tab>/<group>/<key>.md`；不确定键名时先查对应 `*_overview.md`，跨端字段查 `gcode_3mf_interaction_fields.md`。
  - `index/kb_index.json` 覆盖 12 篇规范、12 个代表键、22 个设置主题页与 34 个软件文档页（校准 / Print Prepare / General Settings / CLI / 用户配置 / 指南），不是全量索引；541 个设置键未逐页索引，未命中时按上述路径直接查文件。
  - 写入白名单 / 字段字典 → `index/field_dictionary.json`；先看 `stats` 与 `whitelist_candidate_keys`，再按 `key` 查逐项记录（`type`、`alias_of`、`default_status`、`approval`、`page`）。`page` 为 `null` 不代表键缺失或待补：键页只覆盖用户可改参数，内部标识 / 预设元数据 / 派生状态 / 实验特性键由字典与规范条款覆盖；用户可改但未建页的键按补页清单排期。
- **引用格式**：给出「提交号 · 相对路径 · 原文标题或条款号」；规范条款用锚点定位，键页引用键名与标题；字段字典引用键名、`category` 与 `approval` 状态。
- **评审状态**：全库内容是未经技术文档评审的草案快照：每页顶部有草案状态提示（首页是 callout），索引条目的 `status` 为 `draft`。与软件实际行为不一致时以软件实际行为为准；引用时按草案口径表述，不要当作已评审的结论。
- **状态区分**：明确区分「产品现状」「草案要求」「待定」；`> Status: placeholder` 的页面只使用已有信息，不补写结论；`> Status: cross-reference` 的页面指向主参数页。字段字典的 `approval` 状态：`pending`（样本出现，待确认）、`pending_review`（废弃候选待逐项定论）、`banned_draft`（草案禁入）、`approved`、`rejected`；只有 `approved` 可作为批准写入依据，不要把 `pending` 表述为已批准。
- **冲突处理**：跨页冲突时引用双方并指出差异；找不到依据时说明本快照的缺口，不编造。
- **索引维护**：新增或修改索引覆盖的页面后，运行 `python tools/kb_index/build_index.py` 重建；提交前运行 `--check` 校验产物与页面一致。中文检索词在 `tools/kb_index/search_terms.json` 维护，规范状态与范围在 `tools/kb_index/spec_meta.json` 维护。新增或修改字段字典后，运行 `python tools/kb_index/build_field_dictionary.py` 重建 `index/field_dictionary.json`，提交前运行 `--check`。内部链接、锚点和本地图片用 `python tools/kb_index/check_links.py` 校验；页面草案状态提示用 `python tools/kb_index/draft_notice.py` 同步，提交前运行 `--check`。改动 `tools/kb_index/` 下的工具后，运行 `python -m unittest discover -s tools/kb_index/tests`。CI 在 `.github/workflows/wiki-checks.yml` 中运行索引、字段字典、链接、草案状态提示检查和工具单元测试，并定时检查上游漂移。
