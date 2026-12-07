# 导入与导出

← [Wiki 首页](../home.md)

> [!IMPORTANT]
> **文档状态：草案，尚未经过技术文档评审。**
> 适用软件：Snapmaker Orca 2.4.x。与软件实际行为不一致时，以软件实际行为为准。

把模型带进 Snapmaker Orca、把成果带出去，先要分清三类文件：**模型几何**、**工程文件（.3mf）**、**切片成品（.gcode / .gcode.3mf）**。选择错误的入口，常见结果是"文件打开了，但打印设置或排版全丢了"。

## 目录

- [支持的格式](#支持的格式)
- [导入：作为工程还是几何](#导入作为工程还是几何)
- [导出](#导出)
- [3MF 与 STL 的区别](#3mf-与-stl-的区别)
- [常见坑](#常见坑)
- [相关页面](#相关页面)

## 支持的格式

| 格式 | 导入后的内容 | 说明 |
|---|---|---|
| 3MF | 工程或几何 | 可包含多对象/零件、打印板排版、颜色和打印设置；也可以只读取几何 |
| STEP | 几何 | CAD 实体，导入时转换为网格；会先弹出 `Step file import parameters` |
| STL | 几何 | 三角网格，一个文件通常对应一个网格；不带单位、颜色和打印设置 |
| OBJ | 几何 | 三角网格，主要用于通用模型交换；Preview 导出的工具路径也是 OBJ |
| AMF | 几何 | 旧式 XML 网格格式，可包含多个对象 |
| SVG | 几何 | 二维矢量图形，按轮廓导入为平面几何，常用于 logo、轮廓和浮雕源图 |

导入入口有三个，效果相同：

- `File → Import 3MF/STL/STEP/SVG/OBJ/AMF`（`Ctrl+I`）
- Prepare 页工具栏的 [Add Objects](../print_prepare/prepare_basic.md#add-objects)
- 把文件直接拖进软件窗口

> [!NOTE]
> **STEP 导入公差**
> `Linear Deflection` 越小（0.001–0.1），网格越细、文件越大、转换越慢；`Angle Deflection` 同理（0.01–1.0）。一般保持默认即可，只有曲面明显发棱或转换太慢时才调整。

## 导入：作为工程还是几何

只有 `.3mf` 存在"读不读设置"的选择。打开方式由 `Preferences → Load Behaviour` 决定，也可在拖拽文件时临时选择：

| `Load Behaviour` | 行为 |
|---|---|
| `Load All` | 总是作为工程打开，读取模型、排版和打印设置 |
| `Ask When Relevant` | 默认值：打开工程时直接按工程载入；把 3mf 拖进已有对象的场景时才弹窗询问 |
| `Always Ask` | 每次都弹窗询问 |
| `Load Geometry Only` | 总是只导入几何，忽略 3mf 内的打印设置 |

弹窗标题为 `Drop project file`，两个选项：

- `Open as project`：作为工程打开，模型、打印板排版、打印机/耗材/工艺设置一起载入；当前场景会被替换。
- `Import geometry only`：只把模型放进当前工程，3mf 内的设置不生效。

通过 `Ctrl+I` 或 `Add Objects` 导入时**永远只导入几何**，即使选的是 3mf 也不读取其中的设置。

一次选择多个模型文件时，软件可能询问 `Load these files as a single object with multiple parts?`：选 `Yes` 会合并成一个多零件对象，选 `No` 则每个文件保持为独立对象。

## 导出

| 要带走的内容 | 入口 | 产物 |
|---|---|---|
| 可继续编辑的工程 | `File → Save Project`（`Ctrl+S`）/ `Save Project as`（`Ctrl+Shift+S`） | `.3mf`，含模型、打印板排版和打印机/耗材/工艺设置 |
| 当前打印板的成品 | 切片后 `File → Export → Export plate sliced file`（`Ctrl+G`） | `.gcode.3mf`，含 G-code 和打印信息 |
| 全部打印板的成品 | `File → Export → Export all plate sliced file` | 一个包含全部打印板 G-code 的切片文件 |
| 纯 G-code | `File → Export → Export G-code` | `.gcode` |
| 选中的对象 | 在 3D 视图或对象列表中右键选中对象 → `Export as one STL` / `Export as STLs` | 选中对象合并为一个 STL，或每个对象一个 STL |
| 全部对象 | `File → Export → Export all objects as one STL` / `Export all objects as STLs` | 全部对象合并为一个 STL，或逐个对象导出 |
| 通用 3MF | `File → Export → Export Generic 3MF` | 不使用拆分模型、共享网格等扩展的 3MF 包，适合只认标准 3MF 的软件 |
| 预设包 | `File → Export → Export Preset Bundle` | 打印机/耗材/工艺预设文件，用于备份或迁移 |
| 工具路径 | Preview 页 `File → Export Toolpaths as OBJ` | 切片后的路径网格，用于外部检查 |

`Export as one STL` 与 `Export as STLs` 只导出当前选中的对象；`Export all objects ...` 导出当前工程的全部对象。需要保留对象拆分关系时选复数形式，需要单个合并网格时选单数形式。

## 3MF 与 STL 的区别

| 对比项 | 3MF | STL |
|---|---|---|
| 文件内容 | 对象/零件结构、位置、打印板排版、颜色与材料、打印设置、缩略图 | 三角网格 |
| 打印设置 | 工程 3mf 可完整携带；以几何方式导入时忽略 | 不携带 |
| 单位 | 文件内声明单位，通常为毫米 | 无单位，软件按毫米解释 |
| 对象结构 | 保留多对象、多零件和实例关系 | 一个文件通常是一个网格，结构会丢失 |
| 典型用途 | 工程交接、复现打印设置、继续编辑 | 通用网格交换、发给其他建模或切片软件 |

把 3mf 发给别人时，确认对方会用"打开工程"的方式载入；如果对方只需要模型，用 STL 或 `Export Generic 3MF` 更省事。3mf 的包结构与设置存储方式见 [3mf 工程文件规范](../specification/3mf/3mf_standard.md) 和 [project_settings.config](../specification/3mf/project_settings_config.md)。

## 常见坑

- **用 Import 打开 3mf，设置全没了**：`Ctrl+I` / `Add Objects` 只读几何。要连设置一起载入，用 `File → Open Project`，或在拖拽弹窗中选 `Open as project`。
- **STL 尺寸差 25.4 倍**：STL 没有单位。来自英寸制 CAD 的模型导入后可能被当成毫米，先量一下再缩放。
- **合并后再也拆不开**：`Export all objects as one STL` 和 `Export as one STL` 会把多个对象合成一个网格；需要保留对象时导出多个 STL。
- **重新打开 .gcode.3mf 改不了模型**：切片成品只能进入预览查看路径，不能还原成可编辑的模型和设置；继续修改请打开工程 3mf。
- **STEP 曲面发棱或导入卡顿**：调整 `Linear Deflection` / `Angle Deflection`，在精度和转换时间之间取平衡。
- **保存工程不等于导出成品**：`Ctrl+S` 保存的是可编辑工程；要上机打印，还需要切片并导出 `Export plate sliced file` 或直接发送打印。

## 相关页面

- [Prepare 工具栏](../print_prepare/prepare_basic.md)
- [3mf 工程文件规范](../specification/3mf/3mf_standard.md)
- [project_settings.config](../specification/3mf/project_settings_config.md)
- [打印配置文件命名与继承规范](../preset/configuration_files.md)
- [切换预设时的转移或丢弃更改](transfer_discard_changes.md)
