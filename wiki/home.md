# Wiki 首页

> [!IMPORTANT]
> **本 wiki 是草案，尚未经过技术文档评审。**
> 内容按 Snapmaker Orca 2.4.x 整理，可能存在错漏，或与软件实际行为不一致；遇到不一致时以软件实际行为为准。标有「待定」的内容尚未定论。欢迎修订，方式见文末[参与贡献](#参与贡献)。

本 wiki 讲清楚 **Snapmaker Orca 导出的 3mf 文件里有什么、为什么是这样**，并逐步扩展为软件的完整使用文档。

## 3MF 专题

建议先读规范正文，再按需查阅细节：

| 页面 | 内容 |
|---|---|
| [3mf 工程文件规范 v1.0（草案）](specification/3mf/3mf_standard.md) | 标准正文：包结构 → 模型部件 → 配置与三层覆盖 → 版本兼容，GB/T 体例；未闭环项按现状描述并标注待定项 |
| [project_settings.config](specification/3mf/project_settings_config.md) | 全局打印设置：文件作用与读取流程、键类型总览、系统级固定键与三层覆盖基准 |
| [model_settings.config](specification/3mf/model_settings_config.md) | 对象/零件/盘/实例图解、与 3dmodel.model 两侧对照、参数覆盖优先级 |
| [plate_N.json](specification/3mf/plate_n_json.md) | 首层信息摘要：何时写出（工程 .3mf 与 gcode.3mf）、字段详解、与 slice_info 的分工 |
| [3MF 版本管理细则](specification/3mf/3mf_version_management.md) | 进阶：五层版本标识、兼容性矩阵、变更检查清单 |

## gcode.3mf 专题

切片成品包（`.gcode.3mf`，内嵌 G-code）的格式文档：

| 页面 | 内容 |
|---|---|
| [gcode.3mf 规范 v1.0（草案）](specification/gcode.3mf/gcode_3mf_standard.md) | 标准正文：总体结构 → 盘与打印数据 → 一致性要求，GB/T 体例 |
| [G-code 文件规范 v1.0（草案）](specification/gcode.3mf/gcode_standard.md) | 标准正文：文件布局 → 行语法与指令 → 注释标记 → 自描述块与统计，GB/T 体例（基准机型 U1 / Klipper，基于 2.4.x 源码实测） |
| [两端交互字段对照](specification/gcode.3mf/gcode_3mf_interaction_fields.md) | 切片端写出、固件解析的字段清单（快照自交互协议表）：设置键索引 + 协议字段详解 + 变更记录 |

## 预设专题

打印配置文件（filament / machine / process）的命名、格式与一致性要求：

| 页面 | 内容 |
|---|---|
| [打印配置文件命名与继承规范 v1.0（草案）](preset/configuration_files.md) | 标准正文：目录组织 → 命名规则 → 元数据与标识 → 继承与覆盖 → 一致性要求 |
| [耗材预设文件格式 v1.0（草案）](preset/preset_filament_format.md) | 标准正文：文件结构 → 元数据 → 参数字典（耗材/冷却/参数覆盖/高级/材料/依赖）→ 一致性要求 |
| [工艺预设文件格式 v1.0（草案）](preset/preset_process_format.md) | 标准正文：文件结构 → 元数据 → 参数字典（质量/强度/速度/支撑/材料/其他）→ 一致性要求 |
| [打印机预设文件格式 v1.0（草案）](preset/preset_machine_format.md) | 标准正文：文件结构 → 元数据 → 参数字典（基础信息/打印机G-code/移动能力/挤出机/材料/注释）→ 一致性要求 |

## 设置参数文档

按软件实际 UI 每「键」一文档；跨键的算法、对比和配合关系放在各分组 `*_reference.md` 主题页：

| 总览页 | 覆盖范围 |
|---|---|
| [打印机设置参数总览](settings/printer/printer_overview.md) | 6 页面 105 键 |
| [耗材设置参数总览](settings/filament/filament_overview.md) | 7 页面 113 键 |
| [工艺设置参数总览](settings/process/process_overview.md) | 6 页面 323 键 + Plate Settings 板级键 3 个 |

键页元数据行（Mode / Variable / Type / Default / Unit / Range / Aliases / Options / CLI Example）的含义见支撑页：[Mode 显示模式](general_settings/option_mode.md) · [Type 取值类型](general_settings/option_type.md) · [内置占位符变量](developer_reference/built_in_placeholders_variables.md) · [CLI 命令行](cli/cli_mode.md)

## 校准

按“温度 → 流量比例 → Pressure Advance → 最大体积速度 → 回抽”的顺序逐项校准，每页说明测试方法、结果判读和要改的参数：

| 页面 | 内容 |
|---|---|
| [校准总览](calibration/calibration_overview.md) | 建议顺序、前置条件、何时需要重新校准 |
| [温度校准](calibration/temp_calib.md) | 温度塔的打印与判读，调整喷嘴温度 |
| [流量比例校准](calibration/flow_ratio_calib.md) | Pass 1 / Pass 2 / YOLO 的用法与结果判读 |
| [Pressure Advance](calibration/pressure_advance_calib.md) | PA 测试塔与取值，适用 Klipper |
| [最大体积速度](calibration/volumetric_speed_calib.md) | Max flowrate 测试与 `filament_max_volumetric_speed` |
| [回抽测试](calibration/retraction_calib.md) | 回抽塔、拉丝与 Z-hop 调整 |
| [Cornering 校准](calibration/cornering_calib.md) | Junction Deviation 测试塔与取值 |
| [VFA 校准](calibration/vfa_calib.md) | 速度扫掠找出振纹区间 |

## Print Prepare

Prepare 页的模型准备工具：

| 页面 | 内容 |
|---|---|
| [Prepare 工具栏](print_prepare/prepare_basic.md) | Add Objects / Add Plate / Measure |
| [对象操作](print_prepare/prepare_object_manipulation.md) | 移动、旋转、缩放、Lay on Face |
| [可变层高](print_prepare/prepare_variable_layer_height.md) | 按区域调整层高 |
| [切割工具](print_prepare/prepare_cutting_tool.md) | 切割平面、保留/移除部分 |
| [Mesh Boolean](print_prepare/prepare_mesh_boolean.md) | 并集、差集、交集 |
| [绘画工具](print_prepare/prepare_painting_tools.md) | 支撑、接缝、Fuzzy Skin 绘制 |
| [STL Transformation](print_prepare/prepare_stl_transformation.md) | Simplify / Fix Model |
| [自动定向](print_prepare/prepare_auto_orient.md) | Auto Orient |
| [自动摆放](print_prepare/prepare_auto_arrange.md) | Auto Arrange |
| [对象集](print_prepare/prepare_object_set.md) | 实例、Split to Objects / Parts |
| [Emboss](print_prepare/prepare_emboss.md) | 文字与 SVG 浮雕 |
| [装配工具](print_prepare/prepare_assembly_tools.md) | Assemble / Assembly View |
| [Brim Ears](print_prepare/prepare_brim_ears_painting.md) | 局部耳朵绘制 |

## 通用设置

| 页面 | 内容 |
|---|---|
| [导入与导出](general_settings/import_export.md) | 支持格式、工程/几何导入、导出方式 |
| [键盘快捷键](general_settings/keyboard_shortcuts.md) | 主要快捷键与 Preferences 入口 |
| [转移或丢弃更改](general_settings/transfer_discard_changes.md) | 切换预设/打印机/工程时的更改处理 |
| [显示模式](general_settings/option_mode.md) | Simple / Advanced / Develop |
| [取值类型](general_settings/option_type.md) | 参数类型、默认值、单位、范围 |

## 命令行

| 页面 | 内容 |
|---|---|
| [CLI 模式](cli/cli_mode.md) | 命令行切片入口与设置覆盖语法 |
| [CLI Actions](cli/cli_actions.md) | 切片、导出、修复等 action 参数 |
| [CLI Transform](cli/cli_transform.md) | 缩放、旋转、平移、摆放等变换参数 |
| [CLI Misc](cli/cli_misc.md) | 配置文件、输出目录、日志等杂项参数 |

## 用户配置

| 页面 | 内容 |
|---|---|
| [用户配置与预设存储](user_profiles/user_profiles.md) | 配置目录、user 目录、备份与迁移 |

## 指南

| 页面 | 内容 |
|---|---|
| [校准指南](guides/calibration_guide.md) | 从新耗材到可用预设的完整流程 |
| [创建自己的预设](guides/create_profiles.md) | 从系统预设派生用户预设、保存与分享 |

## 规划中

- 3mf 工程文件规范定稿：正文中的「待定」项收敛后去掉标注
- 完整使用文档：在上述三个设置目录基础上继续扩展（见 [AGENTS.md](../AGENTS.md) 目录表）

## 参与贡献

发现错漏或有补充，欢迎提 Issue 或直接提 PR。写新页面前先读 [AGENTS.md](../AGENTS.md)：命名、链接、图片、目录归属等约定。

Issue 模板怎么选、什么改动要先提提案，见[贡献指南](../CONTRIBUTING.md)。
