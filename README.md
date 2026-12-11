# 3mf-standards-wiki

Snapmaker Orca 的文件格式规范与设置参数文档：讲清楚 3mf 文件里有什么、为什么是这样，并逐步扩展为软件的完整使用文档。

## 内容

| 专题 | 文档 |
|---|---|
| 3MF 工程文件 | [工程文件规范 v1.0（草案）](wiki/specification/3mf/3mf_standard.md) · [project_settings.config](wiki/specification/3mf/project_settings_config.md) · [model_settings.config](wiki/specification/3mf/model_settings_config.md) · [plate_N.json](wiki/specification/3mf/plate_n_json.md) · [3MF 版本管理细则](wiki/specification/3mf/3mf_version_management.md) |
| gcode.3mf | [gcode.3mf 规范 v1.0（草案）](wiki/specification/gcode.3mf/gcode_3mf_standard.md) · [G-code 文件规范 v1.0（草案）](wiki/specification/gcode.3mf/gcode_standard.md) · [两端交互字段对照](wiki/specification/gcode.3mf/gcode_3mf_interaction_fields.md) |
| 预设 | [打印配置文件命名与继承规范 v1.0（草案）](wiki/preset/configuration_files.md) · [耗材预设文件格式](wiki/preset/preset_filament_format.md) · [工艺预设文件格式](wiki/preset/preset_process_format.md) · [打印机预设文件格式](wiki/preset/preset_machine_format.md) |
| 设置参数 | [打印机](wiki/settings/printer/printer_overview.md) · [耗材](wiki/settings/filament/filament_overview.md) · [工艺](wiki/settings/process/process_overview.md) 设置参数总览 |

各专题的阅读顺序和页面说明见 [Wiki 首页](wiki/home.md)。

全部内容均为草案，尚未经过技术文档评审：每页顶部有状态提示，与软件实际行为不一致时以软件为准。规范正文为 v1.0 草案，未定论的内容按现状描述并标注「待定」。设置参数页为英文，其余页面为中文。

## 人读 / Agent 读

- **人读**：从 [Wiki 首页](wiki/home.md) 进入，按各专题的阅读顺序查阅。
- **Agent 读**：把仓库根目录作为只读知识库，先读 `README.md`、`AGENTS.md`、`wiki/home.md`，再按 [AGENTS.md 的 Agent 读取协议](AGENTS.md#agent-读取协议)检索。检索索引见 [index/kb_index.json](index/kb_index.json)，覆盖 12 篇格式规范、12 个代表设置键、22 个设置主题页与 34 个软件文档页（校准 / Print Prepare / General Settings / CLI / 用户配置 / 指南），含中文检索词、G-code 嵌入名与条款定位；541 个设置键未逐页索引，按键名路径直接查。索引随快照分发，不写入时间戳或提交号；重建与校验：`python tools/kb_index/build_index.py`、`python tools/kb_index/build_index.py --check`。
- **字段字典**：[index/field_dictionary.json](index/field_dictionary.json) 逐项记录 `project_settings.config` 的 586 项白名单候选（584 项 `approved` + 2 项 `pending`）、231 项六类禁入（79/64/54/10/17/7）与别名 / schema 字段（当前快照；统计以字典 `stats` 为准，正文旧文档计数仅作历史）。`approval` 为 `pending` / `pending_review` / `banned_draft` 的键只表示样本出现或草案分类，**不代表已批准写入**；只有 `approved` 项可作为批准依据。源数据 [tools/kb_index/field_dictionary.csv](tools/kb_index/field_dictionary.csv)；重建与校验：`python tools/kb_index/build_field_dictionary.py`、`python tools/kb_index/build_field_dictionary.py --check`。

## 仓库结构

```
wiki/
├── home.md               ← Wiki 首页，所有页面的入口
├── specification/        ← 格式规范：3mf/、gcode.3mf/
├── preset/               ← 预设：命名与继承规范，耗材 / 工艺 / 打印机预设文件格式
├── settings/             ← 设置参数：printer/、filament/、process/ 每键一页；分组内 *_reference.md 为跨键主题页
├── calibration/          ← 用户校准流程：温度、流量、PA、最大体积速度、回抽、Cornering、VFA
├── print_prepare/        ← Prepare 页工具：工具栏、对象操作、可变层高、切割、布尔、绘画、STL 转换、自动定向/摆放、对象集、Emboss、装配
├── general_settings/     ← 导入导出、快捷键、更改处理、显示模式与取值类型
├── cli/                  ← 命令行切片：模式、Actions、Transform、Misc
├── developer_reference/  ← 支撑页：内置占位符变量
├── user_profiles/        ← 用户配置目录、预设存储、备份与迁移
├── guides/               ← 校准指南、创建预设
└── images/               ← 图片
tools/kb_index/           ← Agent 索引生成器、字段字典源数据与维护者元数据
index/                    ← 生成的索引 kb_index.json 与字段字典 field_dictionary.json
AGENTS.md                 ← 写作约定：目录、命名、链接、文风
```

## 参与贡献

新增或修改页面前，先读 [AGENTS.md](AGENTS.md)。

报告问题和提交修改的方式见 [贡献指南](CONTRIBUTING.md)：勘误、建议、提问有对应的 Issue 模板；小修正直接提 PR，改文件格式、字段、类型、版本规则、兼容性或「应 / 不应」表述的，先提提案 Issue。

提交前建议本地运行：

```bash
python tools/kb_index/build_index.py --check
python tools/kb_index/build_field_dictionary.py --check
python tools/kb_index/check_links.py
python tools/kb_index/draft_notice.py --check
python -m unittest discover -s tools/kb_index/tests
```

CI 会在 push / PR 时运行同样的检查，并每周检查上游 wiki 漂移。
