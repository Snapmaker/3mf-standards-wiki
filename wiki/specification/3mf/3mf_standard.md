# 3mf 工程文件规范 v1.0（草案）

← [Wiki 首页](../../home.md)

> [!IMPORTANT]
> **规范状态：草案，尚未经过技术文档评审。**
> 适用软件：Snapmaker Orca 2.4.x。与软件实际行为不一致时，以软件实际行为为准。


> 规范性用语：**应 / 不应** = 要求（MUST / MUST NOT）；**宜 / 不宜** = 推荐（SHOULD）；**可** = 允许（MAY）。

## 目录

- [前言](#前言)
- [引言](#引言)
- [1 范围](#1-范围)
- [2 规范性引用文件](#2-规范性引用文件)
- [3 术语和定义](#3-术语和定义)
- [4 总体结构](#4-总体结构)
  - [4.1 保存形态与目录层次](#41-保存形态与目录层次)
  - [4.2 OPC 基础部件](#42-opc-基础部件)
  - [4.3 压缩、容量与命名约定](#43-压缩容量与命名约定)
- [5 模型部件](#5-模型部件)
  - [5.1 Core 基础约束（摘录）](#51-core-基础约束摘录)
  - [5.2 对象、组件与实例](#52-对象组件与实例)
  - [5.3 生产扩展（p:）](#53-生产扩展p)
  - [5.4 模型级元数据](#54-模型级元数据)
  - [5.5 外拆对象文件与部件关系](#55-外拆对象文件与部件关系)
- [6 工程配置与参数覆盖](#6-工程配置与参数覆盖)
  - [6.1 对象与盘索引：Metadata/model_settings.config](#61-对象与盘索引metadatamodel_settingsconfig)
  - [6.2 参数覆盖优先级（五层栈）](#62-参数覆盖优先级五层栈)
  - [6.3 全量配置快照：Metadata/project_settings.config](#63-全量配置快照metadataproject_settingsconfig)
  - [6.4 内嵌预设：Metadata/*_settings_N.config](#64-内嵌预设metadata_settings_nconfig)
  - [6.5 条件性工程数据文件](#65-条件性工程数据文件)
  - [6.6 盘缩略图族与嵌入资源](#66-盘缩略图族与嵌入资源)
  - [6.7 通用导出的配置层](#67-通用导出的配置层)
- [7 版本与兼容](#7-版本与兼容)
  - [7.1 五层版本标识](#71-五层版本标识)
  - [7.2 写入端约定](#72-写入端约定)
  - [7.3 读取端行为](#73-读取端行为)
  - [7.4 兼容性矩阵](#74-兼容性矩阵)
  - [7.5 变更检查清单](#75-变更检查清单)
- [8 一致性要求](#8-一致性要求)
  - [8.1 生产者要求](#81-生产者要求)
  - [8.2 消费者要求](#82-消费者要求)
  - [8.3 校验模型](#83-校验模型)
  - [8.4 版本与兼容](#84-版本与兼容)
- [附录 A（资料性）与 3MF Core / Production Extension 的对照](#附录-a资料性与-3mf-core--production-extension-的对照)
- [附录 B（资料性）保存形态与策略位](#附录-b资料性保存形态与策略位)
- [附录 C（资料性）示例文件剖析](#附录-c资料性示例文件剖析)
  - [C.1 对照样本：同一工程两种导出](#c1-对照样本同一工程两种导出)
  - [C.2 样本统计（7 个实测导出样本）](#c2-样本统计7-个实测导出样本)
- [附录 D（规范性）字段字典与写入白名单](#附录-d规范性字段字典与写入白名单)
- [附录 E（资料性）与 gcode.3mf 规范的分工](#附录-e资料性与-gcode3mf-规范的分工)
- [参考文献](#参考文献)

## 前言

本规范规定 Snapmaker Orca 保存与导出的工程 `.3mf` 文件格式。工程文件回答"**怎么切**"：一个文件恢复整个切片工程——网格几何与摆放、对象和盘的业务属性、全量参数快照与预设差异。它与回答"切出来的结果"的 [gcode.3mf 规范](../gcode.3mf/gcode_3mf_standard.md) 构成姊妹篇：两者共用同一 OPC 容器家族和 `Metadata/` 约定，工程 `.3mf` 保存工程状态，`.gcode.3mf` 额外携带执行产物。两者的共享约定（配置取值形态、路径与关系规则）以**本规范第 6 章**为准。

工程 `.3mf` 以 3MF Consortium《3MF Core Specification》为基础：几何层（`3D/`）遵循 Core 的模型部件规范，直接保存形态叠加 Production Extension；配置层（`Metadata/`）是切片软件沿用的厂商自有层，属 Core 允许的厂商扩展模式（对照见附录 A）。

## 引言

切片工程的可恢复性要求一个自足文件同时携带：网格几何（顶点与三角形）、布局（对象实例在打印板上的摆放）、业务属性（对象名、耗材槽、盘布局）、参数全量快照与参数覆盖关系、以及预设来源差异。散件（STL + ini）无法承载这些结构的关联，通用 3MF 又不含任何打印配置层。

包内各部分的职责一句话：`3D/3dmodel.model` 管"有哪些对象、怎么摆"，`3D/Objects/*.model` 管"网格本体"（外拆时），`Metadata/model_settings.config` 管"对象/零件/盘的业务属性与参数覆盖"，`Metadata/project_settings.config` 管"全局参数快照"，内嵌预设管"参数从哪个预设改出来的"，条件性文件管"变层高等专项功能数据"。

本规范正文（第 1～8 章）规定格式与一致性要求；与官方标准的对照、保存策略、示例剖析、字段字典、与 gcode.3mf 规范的分工见附录 A～E。

## 1 范围

本规范规定了工程 `.3mf` 文件的包结构、模型部件、外拆对象文件、配置文件、参数覆盖规则、版本标识与兼容性要求。

本规范适用于：

- **生产者**——生成工程 `.3mf` 的软件（Snapmaker Orca 的直接保存、通用导出与自动备份三种路径，见附录 B）；
- **消费者**——回读工程 `.3mf` 的软件（Snapmaker Orca 后续版本、按 3MF Core 读取几何的第三方工具）。

本规范不规定：切片算法与参数语义（见[设置参数文档](../../settings/printer/printer_overview.md)）、`.gcode.3mf` 执行产物（由 [gcode.3mf 规范](../gcode.3mf/gcode_3mf_standard.md) 规定）、PrusaSlicer 管线专有配置文件（`Slic3r_PE.config` 等——历史读入旁路、不承诺配置保真，见 7.3）、`plate_N.json` 的坐标语义（本版未冻结，见 6.5；现状讲解见 [plate_N.json：首层信息摘要](plate_n_json.md)）。

## 2 规范性引用文件

下列文件中的内容通过文中的规范性引用而构成本文件必不可少的条款。

| 引用 | 版本 / 编号 | 用途 |
|---|---|---|
| 3MF Core Specification | 1.4.0 | OPC 包结构、`[Content_Types].xml`、模型部件（`model`/`resources`/`build`）规范、厂商扩展模式（§2.2.1） |
| 3MF Production Extension | — | 对象 / 组件 / 构建项 UUID（`p:UUID`）、外部部件引用（`p:path`） |
| ISO/IEC 29500-2（OPC） | — | 包、部件、关系的通用规则 |
| W3C Extensible Markup Language (XML) | 1.0（第五版） | XML 部件编码 |
| IETF RFC 8259（JSON） | — | JSON 部件编码 |
| PKWARE ZIP Application Note（APPNOTE） | 6.3.x | ZIP 容器、DEFLATE、ZIP64 |
| PNG（ISO/IEC 15948） | 第二版 | 缩略图编码 |

## 3 术语和定义

| 术语 | 定义 |
|---|---|
| 包（package） | 本规范定义的 ZIP 归档整体，遵循 OPC 规则 |
| 部件（part） | 包内的一个条目（文件），如 `Metadata/project_settings.config` |
| 关系（relationship） | `_rels` 目录下 XML 文件中声明的部件间引用，由 `Id`、`Type`、`Target` 构成 |
| 生产者（producer） | 生成工程 `.3mf` 的软件 |
| 消费者（consumer） | 读取工程 `.3mf` 的软件 |
| 工程（project） | 一次切片任务的完整状态：几何、布局、参数、预设差异的集合 |
| 对象（object） | 可整体操作的模型单位（源码 `ModelObject`），对应 `3dmodel.model` 中一个 `<object>` 与 `model_settings.config` 中一个 `<object>` |
| 零件（part / volume） | 对象内部的组成件（源码 `ModelVolume`），对应 `model_settings.config` 中对象节下的一个 `<part>` |
| 实例（instance） | 对象的一次摆放，对应 `3dmodel.model` 中一条 `<item>`；业务侧在盘节中以 `<model_instance>` 登记 |
| 盘（plate） | 布局与切片的任务单位；每盘对应 `plate_N` 系列缩略图与盘节 |
| 盘号（plate index） | 盘在工程中的原始编号 N，从 1 起 |
| 外拆对象文件（split model） | 直接保存形态下，每对象拆出至 `3D/Objects/` 的独立网格部件 |
| 通用导出（generic export） | 菜单"Export Generic 3MF"产出的、剥离私有扩展的最小 Core 兼容形态 |
| 内嵌预设（embedded preset） | 随包携带的打印机 / 工艺 / 耗材预设差异文件（`*_settings_N.config`） |
| 三层覆盖 | 同一参数键可出现在 project（全局）/ object（对象）/ part（零件）三层的参数覆盖机制 |
| 字段白名单 | 允许写入 `project_settings.config` 的配置键集合（见附录 D） |
| 主管线 | `bbs_3mf.cpp` 实现的主读写路径，本产品 3mf 的全部读写并兼容读取同族文件 |

## 4 总体结构

### 4.1 保存形态与目录层次

工程 `.3mf` 是启用 ZIP64 的 ZIP 归档（OPC 包）。包内路径一律使用正斜杠、区分大小写。同一工程存在三种保存形态（生成路径与策略位见附录 B），日常两种对比如下：

| | 直接保存工程 | 通用导出 |
|---|---|---|
| 用途 | 工程原样落盘、可完整恢复 | 分发给第三方软件的 Core 兼容文件 |
| 网格存储 | 外拆 `3D/Objects/<对象名>_<obj_id>.model`，每对象一文件 | 全部内嵌 `3D/3dmodel.model` |
| `3D/_rels/3dmodel.model.rels` | 有（登记外拆部件） | 无 |
| 生产扩展 + UUID | 有（`requiredextensions="p"`） | 无（不声明 `xmlns:p`） |
| 配置层 `Metadata/` | 完整保留 | **现状同样完整保留**（未因"通用"而精简，见 6.7） |

直接保存形态的目录层次：

```text
xxx.3mf                                    ← ZIP 归档（OPC 包，启用 ZIP64）
├── [Content_Types].xml                    ← OPC 内容类型声明（必选）
├── _rels/
│   └── .rels                              ← 包级关系：主模型 + 封面缩略图（必选）
├── 3D/
│   ├── 3dmodel.model                      ← 主模型：对象/组件/实例引用 + 元数据（必选）
│   ├── _rels/
│   │   └── 3dmodel.model.rels             ← 外拆网格登记（外拆时必选）
│   └── Objects/
│       └── <对象名>_<obj_id>.model        ← 外拆网格，每对象一文件（外拆时必选）
├── Auxiliaries/                           ← 嵌入资源目录（可选）
└── Metadata/                              ← 配置层（必选）
    ├── project_settings.config            ← 全量配置快照，JSON（必选）
    ├── model_settings.config              ← 对象/零件/盘索引，XML（必选）
    ├── slice_info.config                  ← 切片结果统计摘要（header 恒写；保存工程时不写盘段，空壳属合法状态，与是否切过片无关）
    ├── plate_N.png 等缩略图族              ← 按盘出现
    ├── plate_N.json                       ← 首层信息摘要（该盘切过片才写出，切片后保存工程同样携带，见 6.5）
    ├── *_settings_N.config                ← 内嵌预设（条件出现）
    └── 条件性工程数据文件                   ← 见 6.5
```

通用导出形态：`3D/` 下仅 `3dmodel.model`（网格内嵌、无 `Objects/`、无 `3D/_rels/`），`Metadata/` 与 Auxiliaries 层次同上（现状字节级带出；规范要求剥离配置层，见 6.7）。

### 4.2 OPC 基础部件

**`[Content_Types].xml`**（XML，必选）：固定声明 4 种扩展名，与 `.gcode.3mf` 包完全一致：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
 <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
 <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>
 <Default Extension="png" ContentType="image/png"/>
 <Default Extension="gcode" ContentType="text/x.gcode"/>
</Types>
```

生产者不应扩充此清单；消费者不应因已知配置文件（`.config`、`.json`、`.txt`）未在清单中声明而拒绝解析——按各章规定的实际内容格式解析。

**`_rels/.rels`**（XML，必选）：声明主模型关系与封面缩略图关系。主模型关系的 `Type` 为 `http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel`，`Target` 为 `/3D/3dmodel.model`。缩略图、关系 `Id` 唯一性、`Type` URI 两代前缀（`schemas.bambulab.com/package/2021` 与 `schemas.snapmaker.com/package/2026`）等约定与 [gcode.3mf 规范](../gcode.3mf/gcode_3mf_standard.md) 4.2 一致，消费者按 `Type` 后缀匹配兼容接受。

### 4.3 压缩、容量与命名约定

- 归档为标准 ZIP 并默认启用 ZIP64：文本 / XML / JSON 条目使用 DEFLATE 压缩；PNG 等已压缩内容以 STORE 方式写入。
- 外拆网格 part 名与对象名**解耦**（2026-11-27 与切片团队定论）：规范模式为 `3D/Objects/object_<obj_id>.model`（详见 5.5）；**读取端应以 `.rels` 中的 sub_path 定位 part，不应从对象名重建路径**。现状（过渡期）`<对象名>_<obj_id>.model` 未清洗拼接的命名安全性问题随解耦消除。
- `plate_N` 系列命名中的 `N` 一律为**盘号**（从 1 起、可稀疏，不应重新编号）；`*_settings_N.config` 中的 `N` 为同类内嵌预设编号（从 1 起、按类型各自递增），**不是盘号**。
- 条件性文件（6.4、6.5）仅在对应功能被使用且数据非空时写出。

## 5 模型部件

### 5.1 Core 基础约束（摘录）

`3D/3dmodel.model` 是 3MF 主模型部件，其格式由 3MF Core 规范的 Model 章规定。本节摘录直接影响读写的关键约束，完整规则以 Core 规范原文为准：

- 根元素为 `<model>`，核心命名空间 `http://schemas.microsoft.com/3dmanufacturing/core/2015/02`；直接保存形态叠加生产扩展命名空间（见 5.3）。
- `unit` 属性：Core 定义 micron / millimeter / centimeter / inch / foot / meter。本生产者恒写 `millimeter`；消费者**应**按 `unit` 换算，**不应**无条件假定毫米。
- 结构为 `<metadata>`* → `<resources>`（恰一个）→ `<build>`（恰一个）。`<resources>` 内为对象资源（网格或组件引用），`<build>` 内为待构建实例。
- 网格（mesh）由顶点表与三角形索引构成：任一条边**应**至多被两个三角形共享；相邻三角形朝向**应**一致（法向由顶点绕序按右手定则确定）；三角形的三个顶点索引**应**互异。
- 变换（`transform` 属性）：3×4 矩阵的 12 个数值以空格分隔、行主序写出（每列 3 行、共 4 列），缺省为单位变换。
- `<item>` 的 `printable` 属性标识实例是否参与构建。

### 5.2 对象、组件与实例

多零件对象在主模型中表示为"组件引用"：`<object id="N" type="model">` 下挂 `<components>`，每个零件（volume）一条 `<component>`；单零件对象可内嵌 mesh 或同样走组件引用。实例在 `<build>` 中逐条列出：

```xml
<model unit="millimeter" xml:lang="en-US"
       xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"
       xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06"
       requiredextensions="p">
 <metadata name="Application">Snapmaker_Orca-2.4.0</metadata>
 <metadata name="Snapmaker_Orca:3mfVersion">1</metadata>
 <resources>
  <object id="1" p:UUID="00000001-61cb-4c03-9d28-80fed5dfa1dc" type="model">
   <components>
    <component p:path="/3D/Objects/立方体_1.model" objectid="2"
               transform="1 0 0 0 1 0 0 0 1 0 0 0"/>
   </components>
  </object>
  <!-- objectid="2" 的网格本体位于外拆文件；内嵌形态则直接写在 <object> 内 -->
 </resources>
 <build>
  <item objectid="1" transform="1 0 0 10 0 1 0 10 0 0 1 0" printable="1"/>
 </build>
</model>
```

约定：

- 同一对象的多个实例 = 同一 `objectid` 的多条 `<item>`，各自带变换。
- **外拆形态**下主模型不含网格本体，`<component>` 与 `<item>` 以 `p:path` 指向外拆部件（见 5.5）；**内嵌形态**（通用导出）下网格写在 `<object>` 内，无 `p:path`。
- 对象编号（`object@id`）与 `model_settings.config` 的 `<object id>` 一一对应——一边是几何，一边是属性，两套编号**不应**各自重排。
- **组件 `objectid` 是外拆文件内部的编号**：`<component p:path=… objectid=N>` 的 N 指该外拆部件自身 `<resources>` 内的对象 id——实测包装对象 id 为 2/4/6…、部件内 id 为 1/3/5…。它与包装对象 id 及文件名后缀（backup_id，见 5.5）是**三套独立编号域**——**不应**互相推断或重排（2026-12-01 样本核验）。

### 5.3 生产扩展（p:）

直接保存形态声明生产扩展：`xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06"` 与 `requiredextensions="p"`，并在对象、组件、构建项上写 `p:UUID`。约定：

- `p:UUID` 由对象持久编号（backup_id，十六进制）加固定后缀**确定性合成**（如 backup_id 42 → `0000002a-61cb-4c03-9d28-80fed5dfa1dc`，共享网格用备用后缀），不是随机 UUID——同一工程重复保存得到相同 UUID。加载端从 UUID 前缀解析回 backup_id（仅同族文件），再保存时沿用——这是对象编号跨会话稳定的载体（见 5.5 文件名后缀）。
- 通用导出**不声明** `xmlns:p`、不写任何 UUID（见 4.1）。
- 消费者遇到声明了自身不支持的必需扩展（`requiredextensions`）且影响模型解释时，**应**报告不支持（与 [gcode.3mf 规范](../gcode.3mf/gcode_3mf_standard.md) 8.4 原则一致）。
- `Snapmaker_Orca:3mfVersion` 元数据键**不应**停写：外拆子模型文件的格式识别依赖该键（加密拆分对象回载需要）。

### 5.4 模型级元数据

元数据以 `<metadata name="键">值</metadata>` 子元素形式写出（值在元素文本中；注意与 `model_settings.config` 的 `key`/`value` 属性形态不同，解析不应混用）：

| 键 | 出现 | 说明 |
|---|---|---|
| `Application` | 必选 | 生成器标识，如 `Snapmaker_Orca-2.4.0`。读取端以该键前缀判别同族文件（7.3） |
| `Snapmaker_Orca:3mfVersion` | 必选 | 工程格式版本，当前写 `1`。消费者应同时兼容历史键 `BambuStudio:3mfVersion`、`bamboo_slicer:Version3mf`（三键等价读取） |
| `Title` / `Origin` / `Designer` / `DesignerCover` / `Description` / `Copyright` / `License` | 可选 | 模型级信息，可为空 |
| `DesignerUserId` / `CreationDate` / `ModificationDate` | 可选 | **隐私键，恒写空串**（生产者刻意不落盘用户身份与时间信息） |
| `model_id` / `Region` | 条件 | 平台分发元数据（如 MakerWorld 导入件），按存在性读取 |
| `MakerLab` / `MakerLabVersion` | 条件 | CLI 参数 `makerlab_name` / `makerlab_version` 非空时写入（CLI → 3mf 元数据链路）；仅写，读取端不消费 |

**历史品牌键剥除**：重新保存时，生产者剥除所有 `BambuStudio:` / `bamboo_slicer:` 前缀的元数据键（见 [3mf_version_management](3mf_version_management.md) §5）。消费者对残留的历史键按存在性读取、未知则忽略。

### 5.5 外拆对象文件与部件关系

直接保存形态下，网格本体外拆至 `3D/Objects/`：

- **文件名**：规范模式 `3D/Objects/object_<obj_id>.model`（2026-11-27 与切片团队定论，与对象名解耦）——`obj_id` 天然唯一、免碰撞（对比"仅清洗对象名"路线：清洗后 `a/b` 与 `a_b` 撞名，治标），对象名仅存于 `model_settings.config` 对象段 `name` 键。**`obj_id` 是对象的持久编号（backup_id）**——跨保存稳定，由对象 `p:UUID` 的**十六进制前缀**承载并在加载时还原（如 UUID `0000004d-…` → backup_id 77）、再保存时沿用，**不是** `model_settings` 当前对象编号（实测一一对应：包装对象 35/42/45 的 UUID 前缀 06/4d/4e → 文件名 `Hook.stl_6/77/78.model`；2026-12-01 样本核验）。**读取端应以 `.rels` 中的 sub_path 定位 part，不应从对象名重建路径**。现状（过渡期）为 `<对象名>_<obj_id>.model` 未清洗拼接，已知失败面：对象名含 `/` 时磁盘备份链路写入未创建的子目录而失败（zip 条目名照写）；Windows 保留字符时磁盘侧失败且重命名错误码未检查、静默返回成功（待修缺陷）；超长超路径上限失败；`\` 本 fork 按 rels 字节匹配可读，但违反 OPC part 命名规则——严格第三方实现有权拒包。切换为固定模式的写入端成本为两处格式串；存量文件按 rels 定位不受影响；切换前**应**以同族软件交叉开启外拆样本作灰度验证。
- **内容**：独立的 `<model>` 根（核心命名空间），内含该对象网格的顶点与三角形；同样写 `Snapmaker_Orca:3mfVersion` 元数据键（子模型格式识别钩子）。顶点坐标以定点十进制写出，精度按 `float` 最大有效数字（保证回读无损）。
- **登记**：每个外拆部件在 `3D/_rels/3dmodel.model.rels` 中登记一条关系；主模型以 `p:path` 引用（5.2）。
- **引用定位**：消费者**应**通过关系文件 + `p:path` 定位网格，**不应**按 `Objects/` 目录文件名猜测。
- **空壳文件**（2026-12-01 样本核验）：ShareMesh 策略下，网格被完全共享的对象仍会写出一个空的自身网格文件（`<resources></resources><build/>`，固定约 348 B），并在 `.rels` 中登记，但**不被任何 `<component p:path>` 引用**（组件指向共享的首个文件）。实测三个样本空壳占比 3/45、37/47、4/11。读取端**应**容忍"已登记但未被引用 part"与"空网格文件"；写入端**可**在网格完全共享时跳过该空文件（优化项，非正确性要求）。

`ShareMesh` 策略下重复网格共享同一外拆文件（UUID 用备用后缀区分，见 5.3）；去重不影响对象编号对应关系。

## 6 工程配置与参数覆盖

`Metadata/` 为切片软件的厂商配置层，Core 规范未定义其中任何文件（对照见附录 A）。扩展名 `.config` 不代表统一格式：`project_settings.config` 是 JSON，`model_settings.config` / `slice_info.config` 是 XML——**不应凭扩展名选择解析器**。

### 6.1 对象与盘索引：`Metadata/model_settings.config`

XML，必选。对象/零件/盘/实例的概念图解与对照示例见 [model_settings.config：对象与打印板信息](model_settings_config.md)。根节点 `<config>`，按 object → plate → assemble 顺序组织（工程文件中各节正常出现；`.gcode.3mf` 以 SkipModel 策略导出时仅剩 plate 节）：

```text
config
├── object id="对象编号"                        ← 每对象一节
│   ├── metadata key="name"                     ← 对象名（用户可见）
│   ├── metadata key="module"                   ← 条件出现（上游装配名透传：本 fork 不产生，仅读回→写回往返；实测 0 次）
│   ├── metadata key=<对象级参数覆盖>            ← project_settings 键子集，按需
│   └── part id="部件编号" subtype="零件类型"
│       ├── metadata key="name"
│       ├── metadata key="matrix"               ← 4×4 矩阵，16 值空格分隔
│       ├── metadata key="source_file" …        ← 来源 6 键（见下表）
│       ├── metadata key="merged_group_id"      ← 条件（"Assemble"合并组）
│       ├── metadata key=<部件级参数覆盖>
│       └── mesh_stat edges_fixed="…" …         ← 网格修复统计（属性 ×5）
├── plate                                       ← 每盘一节
│   ├── metadata key="plater_id" …              ← 键表见 6.1.2
│   └── model_instance                          ← 每实例一节
│       └── metadata key="object_id" / "instance_id" / "identify_id"
└── assemble                                    ← 标签恒写；item 逐实例条件写出（CLI 产物恒空）
    └── assemble_item object_id=… instance_id=… transform=… offset=…
```

#### 6.1.1 对象层与零件层键（按写入行为分类）

键的写入行为以序列化代码 `src/libslic3r/Format/bbs_3mf.cpp`（`_add_model_config_file_to_archive`）为准，分恒写、条件、差异（参数覆盖）三类。

**恒写键**（每次保存必落盘）：

| 层 | 键 / 属性 | 含义 | 约定 |
|---|---|---|---|
| object | `id`（属性） | 对象编号 | 与 `3dmodel.model` 一致 |
| part | `id` / `subtype`（属性） | 零件编号 / 零件类型 | subtype 值域：`normal_part`（普通件）、`negative_part`（负体积）、`modifier_part`（参数修改器）、`support_enforcer` / `support_blocker`（支撑强制 / 禁区） |
| part | `matrix` | 零件局部变换（4×4，16 值空格分隔） | 与 `3dmodel.model` 的 `transform`（12 数，4×3 行主序）是两种矩阵形态，**不应**混用 |
| part | `mesh_stat` | 网格修复统计，5 属性恒写：`edges_fixed` / `degenerate_facets` / `facets_removed` / `facets_reversed` / `backwards_edges` | 诊断信息，不影响几何本体 |

对象层没有任何恒写的 metadata 键——连 `name` 都是空名不写。

**条件键**（满足条件才写）：

| 层 | 键 | 写入条件 | 含义 |
|---|---|---|---|
| object | `name` | 对象名非空 | 对象名，显示用，可为非 ASCII |
| object | `module` | 对象的 module_name 非空 | 上游装配（assemble）功能的子装配名（GUI 对象表格 assemble_name 列）；本 fork 无产生方（GUI 赋值已注释、CLI 零写入），仅读回外部文件后原样写回——兼容性透传 key，往返**不应**丢失 |
| part | `name` | 零件名非空 | 零件名，显示用 |
| part | `source_file` / `source_object_id` / `source_volume_id` / `source_offset_x\|y\|z` | 来源文件非空时**整组写出** | 导入来源追溯；`source_file` 默认仅存文件名不含路径 |
| part | `source_in_inches` / `source_in_meters` | 来源件做过单位转换 | 单位转换标记，二者互斥 |
| part | `merged_group_id` | 合并组有效 | 合并组标识："Assemble"设定、"Split to objects"消费 |
| part | 文字部件配置键 | 零件带文字 / 浮雕配置 | 文字部件的字体与文本配置（emboss / text_configuration 序列化） |

**差异键（参数覆盖键，改过才保存）**：两层 metadata 中除上述结构键外的其余键全部是参数覆盖键。序列化直接遍历该级内存配置的全部键（`ModelObject::config` / `ModelVolume::config`）原样落盘，而这两级配置在内存中即为稀疏差异（UI 修改该对象 / 零件参数时才写入该键）——因此**文件中未出现某参数键 ≠ 值为空，而是"未修改，沿用上一级"**。覆盖优先级与实测键集见 6.2。

#### 6.1.2 盘节键

| key | 写入 | 含义 | 约定 |
|---|---|---|---|
| `plater_id` | 恒写 | 原始盘号 N（1 起，写侧 = 盘序 + 1） | 与缩略图等 `plate_N` 命名的 N 一致 |
| `plater_name` / `locked` | 恒写 | 盘名 / 编辑器锁定状态 | 展示用 |
| `filament_map_mode` | 恒写 | 耗材映射模式 | **固定值兼容字段（冻结占位，2026-11-27 与切片团队定论）**：恒写 `"Auto For Flush"`（恰为枚举 fmmAutoForFlush 序列化值）；读侧零消费（导入即静默丢弃），内存机制全为死代码 |
| `filament_maps` | 恒写 | 耗材映射 | **固定值兼容字段（冻结占位）**：恒写全 `1`，空格分隔、元素数 = 写出时全局耗材数；`slice_info.config` 逐盘另有同值双写点，两处同步维持常量（Q16 确认）。**不应**据此推断物理喷头 / 料槽映射或真实模式；命名错位佐证：文件 key 为 `filament_maps`（复数）、内存 key 为 `filament_map`（单数），非同一键的序列化 |
| `curr_bed_type` / `print_sequence` / `first_layer_print_sequence` / `other_layers_print_sequence` / `other_layers_print_sequence_nums` / `spiral_mode` | 条件 | 盘级打印选项 | **盘级覆盖才写**（2026-11-27 与切片团队定论，三档语义之 b 档）：用户对该盘**显式选了非"跟随全局"值**时 setter 写入 `m_config`、选"跟随全局"时 erase——key 的存在本身就是"覆盖"语义，缺 key = 跟随全局（属值语义而非泄漏）。`spiral_mode` 不是"检测到花瓶模式才写"：盘级覆盖 Enable 写 true / Disable 写 false / Same as Global 时 erase，**只要做过盘级覆盖、之后每次保存都带这个 key（哪怕值是 false）** |
| `gcode_file` | 条件 | 盘 G-code 的包内路径 | **导出形态 + 切片状态才写**（三档语义之 c 档，归入 6.7 的切片形态）：`SaveStrategy::WithGcode` 策略位开着即写（未切片 / 不在导出范围内的盘写出空值），值非空须同时满足切片有效且盘号在导出选择内；保存工程和通用导出不带此键 |
| `thumbnail_file` / `thumbnail_no_light_file` / `top_file` / `pick_file` | 条件 | 盘级资源路径 | 对应缩略图文件存在才写，按实际存在性读取 |
| `pattern_bbox_file` | 条件 | 盘级首层信息文件引用 | **导出形态 + 切片状态才写**（c 档）：切片有效 + 该盘持有有效首层数据（切片成功后生成）+ 盘号在导出选择内；值为 `Metadata/plate_N.json`（N = 盘号）。保存工程与通用导出不带此键（这两条路径在切片后同样写出 `plate_N.json`，只是没有引用）——引用只出现在嵌 G-code 的形态。文件与引用的写出条件不同步，详见 [plate_N.json：首层信息摘要](plate_n_json.md) |

盘节内的 `<model_instance>`（非 SkipModel 导出且盘非空时逐实例写出，三键恒写）登记该盘包含的实例：`object_id`（对象编号，与 5.2 一一对应）、`instance_id`（对象内实例序号）、`identify_id`（不透明实例标识，写侧取实例运行时对象 ID，**不应**按数组下标解释，与 `slice_info.config` 的标识域不同）。`<assemble>` 节标签恒写，内含 `<assemble_item>` 逐实例条件写出（属性 `object_id` / `instance_id` / `transform` / `offset`）——实例已初始化装配态且数值 sane（矩阵与偏移双检查，损坏数据静默跳过、等价于未初始化，下次加载自愈）。`transform` 为 12 数，与 `3dmodel.model` 的 transform 属性同布局（4×3 行主序，第 4 行为平移）；`offset` 为 3 数爆炸偏移。语义：装配视图（产品内上线的 Assembly View 功能）记录零件在装配体中的原始位姿，与打印摆盘变换解耦。产出方差异：CLI 切片导出恒为空节（空节是常态，解析器应容忍）；GUI 导入模型后保存则每实例带 item——**不应**以 CLI 产物的空节反推功能未用。

### 6.2 参数覆盖优先级（五层栈）

同一参数键可出现在多层，生效值按覆盖优先级合成。**本规范将其显式化为区间条件五层栈**（2026-11-27 与切片团队定论，Blocker 3 闭环）：

| 层 | 载体 | 键域 | 语义 |
|---|---|---|---|
| project（全局） | `project_settings.config`（6.3） | 全量 | 工程级基准值 |
| object（对象覆盖） | `model_settings.config` 对象节 | PrintObjectConfig 键域 | 该对象全部实例生效 |
| part（零件覆盖） | `model_settings.config` 零件节 | PrintRegionConfig 键域 | 仅该零件生效 |
| material | volume 的 material_id → 预设 | — | **3MF 文件中不存在**（reader 从不设置 material_id，仅 AMF 历史链路可达） |
| layer_config_ranges（区间） | `Metadata/layer_config_ranges.xml` | PrintRegionConfig 键域 | **区间内最高**——仅在声明的 Z 区间内生效 |

**优先级声明**：生效值 = project → object → part → layer_config_ranges（区间内），逐层覆盖；同层内重复 key 以末次为准（last-wins）。合成发生在**切片端生效配置解析**而非 3mf 读取——读取端两层分开存放、文件内同 key 并存互不覆盖（对象层 `wall_loops` ×47 与零件层 ×10 实证并存）。

**例外与边界（4 条真实边界，2026-11-27 核验）**：

1. **高度范围修改器是第四层且区间内最高**：region 键域上 `layer_config_ranges > part`，仅在声明的 Z 区间内生效；持久化为独立文件 `Metadata/layer_config_ranges.xml`（6.5），不在 `model_settings.config` 三层体系内。规范只写三层会漏掉这层。
2. **参数修改器（modifier_part）解析基座不同**：非 model_part 的 volume 不走 project → object → part 链，而是以父 region **已合成配置**为基座再叠自身 config，对象层不重复应用——同处零件层，按 subtype 分两种语义（normal_part 走链、modifier_part 走合成基座）。
3. **键域过滤**：优先级只在各层键域内成立。零件层生效键域 = PrintRegionConfig（`extruder` 特殊映射到三个 `*_filament` 键，值 0 视为默认不覆盖）；零件层写非 region 键（如 `layer_height`）被静默丢弃。读取端校验**宜**对此类情况**告警而非报错**。
4. **material 层休眠**：`volume.material_id` 仅在非空时参与合成；3mf reader 从不设置 material_id（全库零命中），仅 AMF 历史链路可达——**3mf 规范直接声明该层不存在**。

**明确排除（非例外）**：锁定盘（`locked` 纯 GUI 编辑门禁，对配置合成零影响）；装配模式（`module_name` 仅作显示列；split 把 part 配置降维并入 object、merge 直接丢弃全部 volume 配置——不是读取期例外，但 **key 所在层可因 split / merge 变换**，规范标注往返语义注意）；盘级 `PartPlate::m_config` 是平行轴不属该体系（6.1.2 已另定义盘级覆盖语义）。

- 覆盖键集合 = `project_settings.config` 键的子集（实测对象层 32 种、零件层 17 种，如 `layer_height`、`wall_loops`、`extruder`、`support_*`、`ironing_*`）。对象层 `extruder` 实测必现——料槽分配机制总会把它写进对象配置；它属差异键而非恒写键（代码上对象层无任何恒写 metadata 键，见 6.1.1）。
- **键空间警示**：结构键（`name`、`matrix`、`source_*` 等）与参数覆盖键共用同一 `metadata key` 命名空间，仅靠所在位置区分语义；新增配置键**不应**与既有结构键撞名（撞名清单维护见附录 D）。
- 本版**不为局部配置时间戳留位**（2026-11-27 与切片团队定论，明确排除）：对象级配置在内存中携带进程内全局内容版本计数器（ModelConfig timestamp，非时钟），仅用于增量切片的细粒度失效与会话内 Undo/Redo 快照去重；**不写入 3mf 也不应写入**——值依赖各进程自身的计数器基准（跨会话不可比），恢复旧值会破坏全局单调性。跨会话的”内容是否变更”判定由 7.1 的版本号体系承担。

### 6.3 全量配置快照：`Metadata/project_settings.config`

JSON，必选。头部元字段：

| 字段 | 值 | 说明 |
|---|---|---|
| `version` | 软件版本（如 `"2.4.0"`） | 生成器版本，非格式版本 |
| `name` | `"project_settings"` | 固定 |
| `from` | `"project"` | 固定 |
| `project_schema_version` | `"1"` | 配置 schema 版本（随 flow-variant 批次于 2.4.0 引入）；写入方式与递增规则见 [3mf_version_management](3mf_version_management.md) §5 |

其后为切片时全部生效参数的扁平键值（实测 500～600 键，按字典序）。**取值形态**（所有标量与数组元素均为字符串，无原生 JSON number / bool / null）：

| 形态 | 写法示例 | 约定 |
|---|---|---|
| 数值 | `"3"`、`"0.2"` | 按字段含义转数字 |
| 布尔 | `"0"` / `"1"` | 与数值同形二义，须按键名语义区分 |
| 百分比 | `"15%"` | 不与绝对值混同 |
| 数组 | `["200","220"]` | 元素仍是字符串；可空字段可含 `"nil"`（≠ 0）；**长度有语义且随机型变化**，解析不应写死长度 |
| 点 / 点列表 | `"10,20"` / `["0x0","270x0"]` | 单点逗号分隔；点列表每项以 `x` 分隔 |
| 枚举 / G-code 片段 | `"monotonic"` | 按原样字符串处理 |
| 空字符串 / 空数组 | `""`、`[]` | 与 `"nil"` 是两种"空" |
| 元素内嵌换行 | `["0,0", "\n0.2,0.4444"]` | 解析前先 trim |

**写入范围**：现状为全量 `FullPrintConfig` 键集落盘、无准入控制（序列化点见 `src/libslic3r/Format/bbs_3mf.cpp`），新增软件参数自动进包。本规范将允许写入的键集定义为**字段白名单**（初始集合 586 键 = 源码定义且落盘 554 + 落盘但未静态定义 30（18 个 filament_ 前缀覆盖键 + 12 个 AxisDefault 循环生成的轴限键）+ 已静态定义但样本未观测 2（预设同步载体 `compatible_machine_expression_group` / `compatible_process_expression_group`，B7 3.7a 裁决转白名单候选、待批准），逐项见附录 D），六类字段一律禁入（SLA 树脂 / CLI 动作参数 / 运行时派生状态 / GUI 废弃候选 / 预设系统内部 / 打印主机连接），新增配置键须先登记字段字典再落盘——准入为**登记制**，执行点在构建期完备性检查（源码定义键 ⊆ 字典收录，未登记即构建失败），运行期不做默认拒绝、仅日志兜底（2026-11-27 与切片团队定论，细则见附录 D）。

**强制禁入项（安全）**：凭据类字段（`print_host`、`print_host_webui`、`printhost_apikey`、`printhost_password`、`printhost_user`、`printhost_port`、`printhost_cafile` 共 7 项，即源码 `full_config_secure()` 的剔除清单）**不应**随包分发，且**应**在**任何 3mf 序列化通道**（主配置、内嵌预设、备份）落盘前剔除——把"任何通道"写死，防止再次旁路。现状定性为 bug（2026-11-27 与切片团队定论）：2018 年设计红线（凭据禁入随包分发）在主配置通道生效（导出取值时经 `full_config_secure()` 剔除），但内嵌预设通道（`machine_settings_N.config`）对打印机预设直接序列化、零剔除——用户一旦配置打印主机，凭据即随 3mf 分发；当前样本值恒空仅因出厂预设不带这些键。`host_type`、`printhost_authorization_type`、`printhost_ssl_ignore_revoke`、`bbl_use_printhost` 为非敏感枚举 / 开关，允许结构性存在。读取端对旧文件中的凭据键无害读回（可作统计 / 告警点）；根治方案（凭据移出打印机预设、独立承载）为长期项。

**保护项（禁止清洗）**：功能匹配键——预设 `name` / `*_settings_id`（重开 3mf 按名恢复预设选择、内嵌预设按名去重）、`printer_model` / `printer_variant`（设备身份与匹配：床模型查找、配置向导过滤、机型特性门、校准历史分类、发送设备匹配）、`inherits`（预设继承链回溯）**不应**在导出 / 清洗时改名或归一化。其值可能包含用户命名（用户以项目名命名的预设透传，或加载端对不上匹配时自动生成的"原名(3mf 文件名)"预设名——两种来源并存）或第三方设备名（多厂商 profile 池的正常产物），属预期行为、具备溯源价值（2026-11-27 与切片团队定论，Q15 修正补充拼接路径）。凭据禁入（上文）、本保护项与其余字段默认透传不做变形，共同构成序列化字段的**三分类分界**：禁入仅限安全敏感字段，清洗仅作用于禁入类——功能匹配键与溯源值不属清洗对象。

预设状态字段（`different_settings_to_system`、`inherits_group`）为条件触发写入的固定系统字段：前者在至少一个所选预设存在相对父系统预设的修改键时写出，后者在至少一个所选预设为带继承父的副本时写出，未触发时整键不出现。回读时 `inherits_group` 逐槽指定覆盖基准预设，`different_settings_to_system` 承担用户修改的标脏保全（清单外键接受预设值覆盖，清单内键保留工程值并标脏，详解见 [project_settings.config](project_settings_config.md) 5.3）。定性（2026-11-27 与切片团队定论）：**有意注入而非泄漏**——由配置拼装层主动注入的 BBS 预设同步持久化载体，读回链路（预设拆回、校验兜底、升级同步保留用户改动）依赖这两个键。**产品裁决（2026-12-02，Q25）：保留"重开工程→预设校验 / 升级"交互**——两键维持白名单候选与条件写入，序列化层**不实行**禁写；后续涉及该链路的变更**应**先回归 validate_presets 对话框路径。

用途：参数回读、复切、问题排查。18 个遗留前缀别名使落盘名 ≠ 源码定义名；另有 12 个宏声明键与 1 个 schema 版本字段。解析工具按落盘名理解（登记见附录 D）。

### 6.4 内嵌预设：`Metadata/*_settings_N.config`

JSON，条件出现：仅当 3mf 内对官方预设做了修改并保存为项目预设时产出。N 从 1 起、按类型各自递增（与盘号无关）。

| 文件 | 预设类型 | 独有字段（相对 project_settings） |
|---|---|---|
| `machine_settings_N.config` | 打印机预设 | `print_host`、`printhost_*` 凭据族（见 6.3 禁入项）、`inherits` 等 |
| `process_settings_N.config` | 工艺预设 | `compatible_printers*`、`inherits` 等 |
| `filament_settings_N.config` | 耗材预设 | `compatible_printers*` / `compatible_prints*`、`inherits` 等 |

头部含 `name`（预设名）、`version`、`from`（固定 `project`）、`is_custom_defined`、`inherits`。正文按键值形态分两种：

| 形态 | 触发条件 | 内容 |
|---|---|---|
| 差异存根（2～3 字段） | 预设保留继承（`inherits` = 父预设名） | 仅用户修改过的字段 + `inherits` |
| 全量快照（105～318 字段） | 继承断裂（`inherits` 为空串，预设被复制 / 深度修改转为自定义） | 全部字段 |

约定：

- **双写与生效值**（2026-11-27 与切片团队定论）：内嵌预设与 `project_settings.config` 数据约 95% 重复（双写）——**冲突时 `project_settings.config` 胜出**（后写覆盖）；内嵌预设定位为"预设回溯基底"（提供继承链、名字与非用户改动键的本机升级基准），**不承担最终值**。GUI 恢复工程的逐键生效值：

| 情形 | 最终值来源 |
|---|---|
| 键在 `different_settings_to_system` 列表（用户改动键） | `project_settings.config` |
| 键不在该列表（预设可对上本机） | 本机系统预设当前值（预设升级语义：新默认值替换文件里的旧默认值） |
| `project_settings.config` 缺失 | 内嵌预设值（整体生效） |
| 两份都缺、本机有同名系统预设 | 本机系统预设 |
| 都对不上 | 新建用户预设，名 = 原名(3mf 文件名) |

CLI 语境下 `project_settings.config` 是唯一来源（内嵌预设不参与合并）。双写不一致现状无任何检测与告警（一致静默复用、不一致静默覆盖）——导出端一致性校验与加载端告警为改进项。恢复工程时按各自用途读取，**不应**把包内最后一个配置文件当作最终配置。
- 预设 `version`（如 2.5.0.66，= 所属 vendor bundle 版本）与软件 `version`、`project_schema_version` 是**三套互不相干的版本号**——三方独立递增，比较只发生在各自消费点，不存在换算关系（见 7.1）。
- 以官方预设解析继承链可完整解释嵌入字段（实测 embedded-only = 0），“嵌入预设 − 官方链 = 用户真实修改量”。

### 6.5 条件性工程数据文件

以下文件仅在对应功能使用且数据非空时写出（均在 `Metadata/` 下）：

| 文件 | 格式 | 出现条件与结构 |
|---|---|---|
| `layer_heights_profile.txt` | 文本 | 启用可变层高时。首行 `layer_heights_profile_format_version=2`；其后每对象一行 `object_id=N\|z1;h1;z2;h2...`（z/h 单位 mm）。v2 的 N 是真实 3MF 对象编号；无版本头的 legacy 文件按对象顺序解释 |
| `layer_config_ranges.xml` | XML | 按 Z 区间设置层高时。`<objects><object id><range min_z max_z><option opt_key>`。此处 `object@id` 是**对象顺序号**（从 1 起），与上一条含义不同 |
| `brim_ear_points.txt` | 文本 | 使用鼠耳裙边时。首行 `brim_points_format_version=0`；每对象一行 `object_id=N\|x y z radius ...`（对象顺序号） |
| `custom_gcode_per_layer.xml` | XML | 存在逐层事件（换色 / 暂停 / 换工具 / 模板 / 自定义）时写出，整包一份（任一盘有事件即写）。结构：根 `<custom_gcodes_per_layer>`，每盘一个 `<plate>`，内含 `<plate_info id="原盘号"/>`、若干 `<layer>` 与收尾 `<mode value="…"/>`。`<layer>` 属性：`top_z`（打印 Z 高度，mm）、`type`（0 换色 / 1 暂停 / 2 换工具 / 3 模板 / 4 自定义）、`extruder`、`color`、`extra`、`gcode`（写侧按类型解析：暂停 → `machine_pause_gcode` 配置值；模板 → `template_custom_gcode`；换工具 → 固定串 `tool_change`；其余 → `extra` 值）。`<mode value>` 为**整盘模式**：`SingleExtruder` / `MultiAsSingle` / `MultiExtruder` |
| `cut_information.xml` | XML | 执行过切割操作时；切割 ID、校验值、连接件数与体积索引 |
| `plate_N.json` | JSON | 该盘持有首层数据时随盘写出（首层数据在切片成功后生成，或从带 `pattern_bbox_file` 引用的文件回读）；写出与保存形态无关——切片后保存的工程同样携带，只是盘节没有引用。盘号从 1 起，与软件版本无关——并非 2.4.0 新增。首层信息摘要：总/对象级首层包围盒与面积（含 brim 与 wipe tower）、床型、喷嘴直径、首挤出器、耗材 id/颜色、`is_seq_print`，自带 `version:2`（恒 2）。与 `slice_info.config`（用量/时间摘要）、plate 节（布局簿记，经 `pattern_bbox_file` 属性引用本文件）职责互补——本文件是三者中唯一携带首层几何的，供打印机端首层检测/校准。与 `slice_info.config` 重叠的字段（耗材 id/颜色、喷嘴、对象名）属非规范化冗余：统计类以 `slice_info.config` 为权威，本文件同名字段仅服务几何消费者、不得当作权威源（2026-11-27 与切片团队定论）。字段约定同 [gcode.3mf 规范](../gcode.3mf/gcode_3mf_standard.md) 6.6，逐字段讲解见 [plate_N.json：首层信息摘要](plate_n_json.md) |

各文件 `object_id` 的含义不相同（真实对象编号 vs 对象顺序号），读取时以各文件自身的格式头为准。

`custom_gcode_per_layer.xml` 补充约定（2026-12-01 按源码核实）：`plate_info@id` 与 `plate_N` 系列同一**原盘号域**（1 起）；写入端无策略门控——携带配置的保存与嵌入 G-code 的导出形态**均会写出**该文件（`.gcode.3mf` 同样携带，见 [gcode.3mf 规范](../gcode.3mf/gcode_3mf_standard.md) 7.3）；旧版兼容——`type` 属性缺失（PrusaSlicer 2.2.0 及更早格式）时读取端按 `gcode` 回退推断（`M600` 换色 / `M601` 暂停 / `tool_change` 换工具 / 其他自定义），`extra` 同步回填（暂停取 `color`、自定义取 `gcode`）。

### 6.6 盘缩略图族与嵌入资源

盘级缩略图族（`plate_N.png` / `plate_N_small.png` / `plate_no_light_N.png` / `top_N.png` / `pick_N.png`）与包级封面（`Auxiliaries/.thumbnails/thumbnail_3mf.png` 等）的约定与 [gcode.3mf 规范](../gcode.3mf/gcode_3mf_standard.md) 6.7、7.4 一致：实际尺寸以 PNG IHDR 为准；缺失降级为默认图，不影响工程恢复。

`Auxiliaries/` 目录（可选）承载包级封面、模型展示图、作者图片与用户附加资源。现状全链无约束：导入端仅按类型过滤（图片 / 文档若干格式）后原样拷贝，无数量与大小校验；写入端递归打包全部文件且图片类以存储（不压缩）方式进包；读取端全量提取——导入端校验可被"载入旧 / 第三方 3MF → 重新保存"旁路（实测单包 12 张用户照片；>600KB 缩略图经查为**生成端质量问题**：封面 240×240 / 小图 252×188 / 中图 680×680 无损 PNG，照片源时中图轻松超限）。

**约束条款**（2026-11-27 与切片团队定论，双层）：**写入端为契约点**——`Auxiliaries` 总量设硬上限，超限时**应**阻止保存并明确报错（列出超限文件；具体数值待产品定夺，建议 ~20MB 量级）——导入端可被绕过，写入端是唯一不可绕过的关卡，消费者（机器 / 云 / 第三方）**可**依赖该上限承诺。导入端为主治理点：数量上限、图片超阈**宜**自动降采样而非拒绝（降采样逻辑已有现成参照）、文档类超限拒绝——实现层推荐条款。缩略图生成端单张上限独立约束（与用户附件限制分开）。读取端不设限。机器侧不消费本目录（FetchModel 仅取模型与配置文件），膨胀主要影响保存 / 备份 / 云上传链路。消费者对未知内容应"允许存在、按需取用、未知则忽略"。

### 6.7 通用导出的配置层

通用导出的菜单语义是"去掉 3mf 私有扩展、便于第三方软件读取"。**现状定性（2026-11-27 与切片团队定论）：清洗未覆盖到 Metadata 层，且不是"回导入需要"的有意设计**——通用导出实现仅为一次转发（复用工程保存管线），保存策略枚举无任何配置层开关，扁平配置与内嵌预设均无条件写入；通用文件可回导恢复配置纯属共享管线的副产品。实测的"3D 几何层清洗"来自三处既有脱敏，全部不在配置层：3D 元数据隐私剥离（设计者标识 / 日期置空、历史品牌前缀键删除，`bbs_3mf.cpp:6631` 起）、扁平配置凭据剔除（`full_config_secure`，**内嵌预设绕过**——见 6.3 强制禁入项）、发布路径的 SVG 本地资源清理。

因此通用文件带出完整切片工程配置，三类泄漏面叠加：**凭据面**（扁平配置已剔除，内嵌打印机预设原样携带——`print_host*` 不经脱敏层）、**预设系统痕迹**（预设校验 / 同步链载体，见 6.3 定性）、**预设元数据**（用户命名 / 设备溯源值——保护项、非泄漏，见 6.3）。

**导出形态两分法**（同一定论）：

- **形态 A · 工程格式**（保存工程 / 备份 / 导出切片文件 / 发送打印）：保留 `Metadata/` 全套——预设校验 / 同步链依赖（见 6.3、6.4）；预设元数据在写入源头治理，**不在导出层截断**。
- **形态 B · 通用几何格式**（通用导出）：**剥离 `Metadata/` 配置层**，仅保留几何引用必需项（3D/、`[Content_Types].xml`、`_rels/`、可选缩略图）；剥离清单含扁平配置、内嵌预设、逐层自定义 G-code、盘结构、附加资源与切片摘要。**通用导出 = 几何交换格式，不承诺配置回导入保真**——凭据 / 痕迹 / 元数据三类面随剥离一次性解决，无需逐项打补丁。

**边界条款**：两形态共用保存管线时，`Metadata` 写入**应**由保存策略位显式声明，**不应**隐式默认携带；新增 `Metadata/` 文件时**应**声明归属形态。通用文件回导入本程序将落第三方分支仅导网格——与 7.3 的 Prusa 裁决互相闭环（两个入口降级到同一语义，均为声明过的可接受降级）。

## 7 版本与兼容

### 7.1 五层版本标识

工程 `.3mf` 同时携带五层版本，各管一段语义：

| # | 版本层 | 载体 | 当前值 | 主要用途 |
|---|---|---|---|---|
| 1 | 文件格式版本 | `3dmodel.model` 内 `<metadata name="Snapmaker_Orca:3mfVersion">` | 1（兼容上限 2） | 子模型格式识别；超限检查已禁用 |
| 2 | 生成器（应用）版本 | `<metadata name="Application">Snapmaker_Orca-x.y.z` | 随构建 | 同族判别；旧版热床迁移门槛（<1.5.9） |
| 3 | 配置 schema 版本 | `project_settings.config` 内 `project_schema_version` | 1 | 新版文件升级提示（提示不拦截）；递增规则见 [版本管理细则](3mf_version_management.md) §5 |
| 4 | 子格式版本头 | 各内嵌文件首行 / 字段（`layer_heights_profile_format_version=2`、`brim_points_format_version=0`、`plate_N.json` 的 `version:2` 等） | 2 / 0 / 2 不等 | 对应解析器分支 |
| 5 | 预设版本 | 内嵌预设 JSON `version`；vendor profile `version` | 4 段（BBS 扩展，解析器接受 2–4 段） | 预设数据集版本；准入硬门与更新判定 |

另有 `slice_info.config` 的调试头 `X-SM-Client-*`（全宽版本格式），仅诊断用。

### 7.2 写入端约定

每次保存**应**：

1. 写 `Snapmaker_Orca:3mfVersion` = 1（**不应**停写，子模型识别依赖，见 5.3）；
2. 写 `Application` = `Snapmaker_Orca-<软件版本>`，不借用同族软件前缀——使其他切片器不把本文件当作同族工程；
3. 剥除 `BambuStudio:` / `bamboo_slicer:` 前缀元数据键（历史键只作读取兼容）；
4. 隐私键（`DesignerUserId` / `CreationDate` / `ModificationDate`）恒置空；
5. 条件性文本文件带首行版本头（格式演进走版本头，不隐式变更）。

历史教训：格式版本 v2 曾启用后回滚至 1（兼容上限仍为 2，下次变更**应**直接用 3）；版本号一旦发布，回滚成本极高。

### 7.3 读取端行为

**双管线与 Prusa 兼容范围**（2026-11-27 与切片团队定论）：`project_settings` 序列化以 **BBS 路径为唯一规范通道**。Prusa 管线（`3mf.cpp`）不是对等的第二条路径，而是挂在 GUI 工程打开单一入口上的历史旁路：判据极窄——包内**无** `3D/_rels/3dmodel.model.rels` **且** `Application` 含 `PrusaSlicer` 才走 Prusa 分支（GUI 入口可经 `Slic3r_PE.config` 导入配置；带 rels 的 Prusa 文件跳过检测、落 BBS 管线第三方分支仅导网格）；CLI 与校准入口无 Prusa 分支，一律仅几何（配置丢弃）。**写侧事实上已是 BBS 唯一**：`Slic3r_PE.config` 唯一写出点的条件恒不满足（唯一调用方仅做模型修复的网格往返），携带配置的保存全部走 `project_settings.config`。Prusa 格式仅作历史读入旁路，**不承诺配置保真、不应为其新增字段映射**——handle_legacy 的 Prusa 专属迁移条目冻结（本体保留，BBS 自身加载同样经过该键名迁移层）；若后续收窄 GUI 的 Prusa 分支（配置导入降级为仅几何，与 CLI 现状对齐、属优雅降级），应以 Prusa 样本回归第三方分支的 mesh-only 导入。

**同族判别只看 `Application` 前缀**（`Snapmaker_Orca-` / `BambuStudio-`）；版本键命中不再置该标志。判别结果决定后续行为：同族文件全量加载；通用 Core 文件（`From_Other`）仅加载几何并触发多实例拆分。

**版本门现状（审计结论）**：当前**没有任何一道"版本过新即拒载"的硬门槛**——格式版本超限检查、生成器主版本门、未识别键弹窗等均已注释或禁用（见 [3mf_version_management](3mf_version_management.md) §6）。仍在岗的版本行为仅三处：Prusa 判别（历史旁路，见 7.3）、`<1.5.9` 热床尺寸迁移、`project_schema_version` 升级提示（提示，不拦截）。

**配置加载失败语义（关键风险）**：`load_from_json` 遇未知键抛异常后整体中止（后续键不再处理）。落点分三种：主配置 `project_settings.config` 失败时包仍能打开，但该文件已解析键之后的内容（含预设标识 / 状态键）丢失，预设挂载回退默认，且无用户可见提示；内嵌预设失败时静默跳过该预设；对象 / 零件级覆盖（`model_settings.config` 内的裸键值）的 `set_deserialize` 异常无捕获穿透，中止整个导入。即"新增配置键 = 旧版主配置静默丢配置，或对象 / 零件级直接打不开新文件"，这是发布窗口必须冻结新键的原因（改进方向：逐键容忍，见 [3mf_version_management](3mf_version_management.md) §7、§10）。

### 7.4 兼容性矩阵

实际生效行为（✅ 正常 / ⚠️ 降级或有条件 / ❌ 拒载）：

| 场景 | 行为 | 机制 |
|---|---|---|
| 旧版文件 → 新程序 | ✅ 尽力迁移 | 无版本视为 0；legacy 改名表；数组折叠 |
| 新版文件 → 旧程序（未知新键，主配置） | ⚠️ **配置静默丢失** | `load_from_json` 中止；包仍可打开，几何 / 盘信息正常，后续键丢失、无提示 |
| 新版文件 → 旧程序（未知新键，对象 / 零件级） | ❌ **打不开** | 反序列化异常穿透，导入中止 |
| 新版文件 → 旧程序（已知键值变化） | ⚠️ 取决于反序列化 | 标量读双值取前缀（静默丢尾）；向量遇 `nil`（≤2.3.6）抛异常 |
| schema 升版文件 → 旧程序（≥2.4.0） | ⚠️ 弹提示继续加载 | `handle_newer_3mf_schema`；≤2.3.x 无此代码，无感知 |
| 同族软件 3mf → 本程序 | ✅ 完整加载 | `Application` 前缀判别；`nil` 已容忍（2026-09 修复） |
| 本程序 3mf → 同族软件 | ✅ 按外来项目处理 | `Application` 不再写 `BambuStudio-` |
| PrusaSlicer 3mf → 本程序 | ✅ 几何（GUI 窄分支可导入配置，不承诺保真） | 历史读入旁路；BBS 路径唯一（7.3） |
| 通用 3MF Core → 本程序 | ✅ 仅几何 | `From_Other`；多实例拆分 |
| 本程序 → PrusaSlicer / 通用查看器 | ✅ Core 几何可读 | 通用导出 / Core 兼容几何层 |

### 7.5 变更检查清单

改动 3mf 相关代码 / 格式时逐项核对（细则见 [3mf_version_management](3mf_version_management.md) §9）：

| 项 | 要点 |
|---|---|
| A 新增配置键 | 先登记字段字典（附录 D 准入）；评估前向破坏（旧版静默丢配置或对象 / 零件级打不开）；读取路径不假设键存在 |
| B 修改键类型 | 标量↔向量双向检查；对象 / 零件级覆盖是暴露面；枚举只增不删，改名走 legacy 改名表 |
| C 改内嵌文件结构 | 新增文件安全（登记 Content_Types 与读取路由）；删改既有文件名 / 元素名禁止；平面文本演进加首行版本头 |
| D 动 schema | 仅"旧程序无法正确理解新文件"的不兼容变更才递增；提示不拦截，正确性靠读端迁移 |
| E 品牌 / 判别键 | 版本键不可停写；新增品牌同步扩展三键等价表与 `Application` 前缀判别 |
| F 发布前回归 | 新版开：自家旧版、同族软件各代、Prusa、MakerWorld 件、通用 Core；旧版开新版件须有明确错误信息而非静默半载 |

## 8 一致性要求

### 8.1 生产者要求

生产者生成的工程包**应**：

1. 遵循第 4 章的目录层次、压缩方式与 ZIP64 约定；写出 4.2 规定的 `[Content_Types].xml`（不扩充）与 `_rels/.rels`；
2. 主模型遵循 5.1 摘录的 Core 约束（`unit="millimeter"`、流形网格、一致朝向、3×4 变换）；
3. 直接保存形态正确声明生产扩展并以 `p:path` + 关系文件登记外拆部件；通用导出形态不写任何私有扩展（几何层）；
4. 写出 `Application` 与 `Snapmaker_Orca:3mfVersion` 元数据（7.2 全部约定）；
5. 保持编号一一对应：`3dmodel.model` 对象编号 ↔ `model_settings.config` 对象编号 ↔ 外拆文件 `<obj_id>`；按**原始盘号**命名 `plate_N` 系列资源；
6. 三层覆盖仅写差异键（覆盖层为稀疏差异，不重复全局值）；
7. `project_settings.config` 仅写白名单内键（附录 D）；字典 `approval` 非 `approved` 的键只作候选，不得作为规范已批准依据；凭据类字段序列化前剔除（6.3 禁入项）；
8. 条件性文件带各自的版本头（6.5）；内嵌预设按 6.4 两形态之一写出；
9. 隐私键置空、历史品牌键剥除（7.2）。

### 8.2 消费者要求

消费者**应**：

1. 按普通 ZIP 解包，先读 `[Content_Types].xml` 与 `_rels/.rels`，不因未声明扩展名拒绝已知文件；
2. 通过关系文件 + `p:path` 定位外拆网格，通过包级关系定位主模型，**不应**按目录文件名猜测部件；
3. 按 `unit` 换算坐标，不假定毫米；
4. 按 part > object > project 合成三层覆盖（6.2；现状为隐式规则，待定）；
5. 对缺失的可选资源（缩略图、预设、条件性文件、Auxiliaries 内容）保持容忍，未知则忽略；
6. **不应**凭 `.config` 扩展名假定统一格式（6.3 JSON / 6.1 XML）；
7. **不应**将 `filament_maps`、`identify_id`、`plate_N.json` 的 `id` 当作物理喷头 / 料槽编号使用；
8. 对声明了不支持的必需扩展且影响模型解释的包，报告不支持而非静默丢弃几何。

消费者**宜**：对未知配置键逐键容忍并记录（当前实现整体中止，属已知缺陷而非约定，见 7.3）；`project_schema_version` 高于自身支持时提示升级。

### 8.3 校验模型

工程常规形态（直接保存 / 通用导出）无 G-code / MD5 执行数据——那是 `.gcode.3mf` 的四层校验，见 [gcode.3mf 规范](../gcode.3mf/gcode_3mf_standard.md) 8.3（自动备份形态嵌 G-code，见附录 B）。工程包完整性校验分三层：

| 层级 | 机制 | 能发现 | 局限 |
|---|---|---|---|
| ZIP 传输层 | 每条目自带 CRC32，解压时自动校验 | 传输 / 存储损坏 | 重打包即可通过 |
| 结构层 | 编号交叉验证：`3dmodel.model` 对象编号 ↔ `model_settings.config` 对象节 ↔ 外拆文件 `<obj_id>` ↔ 关系文件 Target + ZIP 条目实际存在 | 编号错配、部件缺失、外拆登记错乱 | 须显式核对，不应按 XML 节点顺序配对 |
| 配置层（可选） | 键字典校验（`index/field_dictionary.json`）：键 ∈ 白名单、取值形态合法、覆盖键允许集合 | 白名单外键、形态错误、撞名 | 语义正确性不在此层（依赖字段字典维护） |

另可参考 `<mesh_stat>` 网格修复统计做几何健康诊断（诊断信息，非校验）。

### 8.4 版本与兼容

| 情况 | 读取约定 |
|---|---|
| 模型版本键 | 当前写 `Snapmaker_Orca:3mfVersion`；应兼容 `BambuStudio:3mfVersion`、`bamboo_slicer:Version3mf`（三键等价） |
| 版本五层分开读取 | 格式版本 / 生成器版本 / schema 版本 / 子格式版本头 / 预设版本互不相干（7.1），**不应**用其一推断其余 |
| 未知配置键 | 目标态：逐键容忍并记录；现状：主配置丢配置、对象 / 零件级中止（已知缺陷，见 7.3） |
| legacy 层高文件 | 无版本头的 `layer_heights_profile.txt` 按对象顺序解释，不套用 v2 对象编号 |
| `Content_Types` 不完整 | 已知配置文件未全覆盖；按实际内容格式读取 |
| 通用 Core 文件（无版本键） | 仅加载几何，多实例对象拆分；**不应**期待配置层存在 |
| 未知的必需扩展 | 影响模型解释时报告不支持 |

## 附录 A（资料性）与 3MF Core / Production Extension 的对照

| 维度 | 官方标准 | 本规范工程文件 | 说明 |
|---|---|---|---|
| 容器 | Core：OPC（ISO/IEC 29500-2）ZIP 包 | 完全遵循 | `[Content_Types].xml`、`_rels`、ZIP64 |
| 模型语言 | Core：`model`/`resources`/`build`、mesh、3×4 transform | 完全遵循，`unit` 固定 millimeter | 通用导出形态即纯 Core 文件 |
| 生产扩展 | Production Extension：`p:UUID` 追踪、`p:path` 外部部件 | 直接保存形态采用 | UUID 为确定性合成（非随机）；外拆网格依赖 `p:path` 引用机制 |
| `Metadata/` 配置层 | Core 未定义 | 厂商自有层（主管线） | 属 Core 允许的包内附加部件 + 厂商扩展模式（gcode.3mf 规范附录 A 已引用的 §2.2.1 厂商约定同族） |
| 工具曲线命名 | Core §2.2.1 厂商约定（`.vendor.3mf` 模式） | `.3mf`（工程）/ `.gcode.3mf`（执行产物） | 双扩展名沿用厂商命名模式 |
| 与同族软件关系 | — | 同族格式，读端全兼容、写端去品牌 | 见 7.2 品牌键剥除与 7.4 矩阵 |

结论：几何层"站在标准内"，配置层"站在标准允许的扩展区"。与 Toolpath 扩展路线的对照见 [gcode.3mf 规范](../gcode.3mf/gcode_3mf_standard.md) 附录 A。

## 附录 B（资料性）保存形态与策略位

三种保存路径与策略位掩码（源码 `src/libslic3r/Format/bbs_3mf.hpp` 的 `SaveStrategy`）：

| 形态 | 入口 | 策略组合 | 产物特征 |
|---|---|---|---|
| 直接保存工程 | 保存工程（`Snapmaker_Orca.cpp` 保存链） | `SplitModel \| ShareMesh \| UseLoadedId` | 外拆网格 + 生产扩展 + UUID |
| 通用导出 | 菜单 Export Generic 3MF（`Plater::export_core_3mf`） | `Silence` | 网格内嵌、无任何私有扩展（几何层） |
| 自动备份 | 定时备份 | `Backup = WithGcode \| Silence \| SkipStatic \| SplitModel` | 外拆 + 嵌 G-code 的完整快照 |

`SaveStrategy` 相关位：`Zip64`（ZIP64 容量）、`ProductionExt`（生产扩展）、`WithGcode`（嵌 G-code，工程直接保存不带）、`SplitModel`（外拆，隐含 `ProductionExt`）、`ShareMesh`（重复网格共享外拆文件）、`SkipModel`（仅写盘节——`.gcode.3mf` 导出用）、`SkipStatic` / `Silence` / `UseLoadedId`（行为开关）。备份 / 恢复对应 `LoadStrategy::Restore`。

## 附录 C（资料性）示例文件剖析

### C.1 对照样本：同一工程两种导出

同一工程（Snapmaker_Orca-2.4.0）分别直接保存与通用导出，逐一 MD5 对比：

| 维度 | 直接保存 | 通用导出 |
|---|---|---|
| 包内条目数 | 15 | 11 |
| 网格存储 | 外拆 `3D/Objects/立方体_1.model`（对象名入文件名，中文实测） | 内嵌 `3D/3dmodel.model` |
| `3D/_rels/3dmodel.model.rels` | 有（登记 3 个外部部件） | 无 |
| 生产扩展 + UUID | 有（`requiredextensions="p"`，对象/组件/实例全带） | 无（`xmlns:p` 未声明） |
| `Metadata/` 8 个公共文件 | **字节级完全相同** | 同左 |

结论：两种形态的差异全部集中在 3D 几何层；"通用导出未清洗配置层"由此实证（6.7，待定）。

### C.2 样本统计（7 个实测导出样本）

- `model_settings.config`：对象 130 个、零件 515 个、盘 42 个；`assemble_item` 0 次；
- 对象层覆盖键 32 种（`wall_loops`×47）、零件层 17 种（`extruder`×396）——三层覆盖实证见 6.2；
- `project_settings.config`：584 键（554 定义且落盘 + 30 落盘无静态定义），同版本样本间差异仅 2 个偶发痕迹字段；
- `slice_info.config`：仅 HTTP 风格 header，无实质内容（保存工程时不写盘段，空壳属合法状态，与是否切过片无关，见 6.5）；
- 条件性文件覆盖：`custom_gcode_per_layer.xml`×2、`layer_heights_profile.txt`×1、`brim_ear_points.txt`×1、`Auxiliaries/` 用户图片×2、`plate_N.json`（2.4.0 样本）。

## 附录 D（规范性）字段字典与写入白名单

`project_settings.config` 的完整键值以配置字段字典为准（源码静态定义 787 项 × 实测落盘 584 项对账，含类型、默认值状态、落盘观测、别名与六类归属）。逐项清单见仓库根 [index/field_dictionary.json](../../../index/field_dictionary.json)（源数据 [field_dictionary.csv](../../../tools/kb_index/field_dictionary.csv)，生成脚本 `tools/kb_index/build_field_dictionary.py`）。内嵌预设 `*_settings_N.config` 的预设系统内部字段另见[打印配置文件命名与继承规范](../../preset/configuration_files.md)。切片参数的逐键讲解见[设置参数文档](../../settings/printer/printer_overview.md)（printer / filament / process 三目录）。

**字典状态**：`sample_observed` 只表示样本中出现，不等于批准写入。**586 项白名单候选**：584 项已于 2026-11-27 由维护者整体批准（`approval=approved`；适用版本经 tag 矩阵校准：576 键"全部"——存在于所有已知版本（2.3.6≡v2.3.5 零增量互验），8 键 `2.4.0`（flow-variant 批次 tag 精确集合）），2 项 `pending`（`compatible_machine_expression_group` / `compatible_process_expression_group`——预设同步载体，结构上可写入但 7 样本未观测，B7 3.7a 裁决转白名单候选待批准）——**冻结为 v1 基线前须先通过"带用户预设工程重开"回归**（见下文准入条款；冻结后走增量准入流程）；**禁入 231 项全部定论 `rejected`**（2026-12-02 B7 按类确认：SLA 79 / CLI 64 / 运行时 54 / GUI 10 / 预设内部 17 / 凭据 7），无 `banned_draft` 遗留。只有 `approved` 项可作为写入白名单依据。

**白名单初始集合**：554 项"源码定义且样本落盘" + 30 项"落盘但未静态定义" + 2 项"已静态定义但样本未观测"（`compatible_machine_expression_group` / `compatible_process_expression_group`——预设同步载体，B7 3.7a 裁决转白名单候选、`pending`），分三组（2026-11-27 与 2026-12-02 定论，勿混）：**18 项 filament_ 前缀覆盖键**（如 `filament_retraction_length` ↔ `retraction_length`——由 PrintConfigDef 构造期克隆循环以 `filament_` 前缀派生自同名源键，Nullable 类型、nil 回退源键值；非序列化层别名表）+ **12 项 machine_max 轴限键**（`machine_max_{acceleration,jerk,speed}_{x,y,z,e}`——def 由 AxisDefault 循环生成（键名运行时拼接）、C++ 成员经类宏声明；非别名，落盘名 = 定义名。静态默认为兜底，实际落盘值由 machine 预设提供且可与静态默认不同——双层结构，2026-11-27 B4 深化修订）+ **2 项预设同步载体**（`compatible_*_expression_group`——源码 def 注释明言写入 project_file，`full_fff_config` 非空时注入，与 `inherits_group` 同一机制）。`project_schema_version` 原计入未静态定义组，2026-11-27 经源码核实更正——其 ConfigDef 位于 PrintConfig.cpp（键名经注册表变量传入，字面量提取漏检）。

**覆盖与别名机制现状**（2026-11-27 与切片团队定论）：无统一机制，四套并存——`ConfigOptionDef::aliases` 正统加载期别名（全库仅 1 处）、filament_ 前缀克隆循环（18 键专用）、handle_legacy 键名迁移链、flow-variant 值分段列表。新增 retract 覆盖参数需手工同步约 5 处（克隆循环 + 键集列表 + 预设白名单 + UI 两份列表），无编译期一致性保障。新增真别名**宜**走 `def->aliases`（唯一有加载期反查支持的机制）；迁移链与分段列表为独立的"改名 / 分段"机制，与本 30 键登记互斥。

**六类禁入**（源码定义但不允许进项目文件）：

| 类别 | 数量 | 例 |
|---|---|---|
| SLA 树脂流程专用 | 79 | `pad_*`、`hollowing_*`、曝光 / 校正类 |
| CLI 动作参数 | 64 | `load_*`、`export_*`、`cut_*`、`rotate/scale/split`、`makerlab_name` 等 |
| 运行时派生状态 | 54 | `print_time`、`total_*`、`extruded_*`（结果非设置） |
| GUI 内部 / 废弃候选 | 10 | `adaptive_layer_height`、`thumb0`、`tree_support_with_infill`（死代码确认）与 GUI 显示层键（`first_layer_sequence_choice`） |
| 预设系统内部 | 17 | `compatible_printers(_condition)`、`compatible_prints(_condition)`、`inherits`、`uptodate_*`（`compatible_*_expression_group` 2 项已按 B7 3.7a 转白名单候选） |
| 打印主机连接（凭据） | 7 | `print_host`、`print_host_webui`、`printhost_apikey` 等 7 项（安全禁入） |
| **合计** | **231** | 源码定义但样本未落盘（2026-12-02 B7 按类确认禁入） |

计数以 [index/field_dictionary.json](../../../index/field_dictionary.json) 的 `stats.by_category` 为准（2026-12-02：79 / 64 / 54 / 10 / 17 / 7 = 231；其中 15 项按切片团队 Q2 回复自 GUI 类更正至 CLI 12 / SLA 1 / 运行时 2；预设内部 2 项按 B7 3.7a 转白名单候选。Q2 逐项定论见内部问题清单附表 A）。

**准入流程**（2026-11-27 与切片团队定论，登记制）：新增工艺参数**应**先登记字段字典（含类型、默认值、覆盖层允许性、与结构键撞名检查、消费方清单），登记后方可进入落盘白名单。**执行点为构建期完备性检查**：源码定义键集 ⊆ 字典收录集，未登记的新参数使构建失败（准入等效、零运行期风险）；运行期不做默认拒绝，仅日志兜底——运行期拒绝会使未登记参数静默不落盘，用户保存的工程重开时即回退预设默认值（数据丢失）。新增参数检查单七门：定义 → 字典登记 → UI 控件 → 序列化完备性（构建期门禁）→ 3MF 往返回归（含带用户预设工程重开的预设校验链）→ Profiles 子模块预设同步 → 多机型测试（与切片团队"新增一个工艺配置需要做哪些事"合并维护，细则见内部问题清单 Q18）。**初始集冻结前应先过"带用户预设工程重开"回归**——`different_settings_to_system` / `inherits_group` 等被预设校验与升级链消费（见 6.3 定性），像泄漏的字段可能是链路载体。字典未收录的键按 6.3 的形态约定处理；2.4.0 新增的 8 个字段已在字典中登记（`observed_versions: 2.4.0`、`applicable_versions: 2.4.0`）——flow-variant 批次（feature_high_flow_merge 分支 2026-08-18 首发全部 8 键，经 release_2_3_7 与 squash 回流进入 main；tag 实证 2.3.6 不含、v2.4.0 含；8 字段构成 schema 标记 + 流量类型 + 分段值 + 分段步长的功能闭环）。

## 附录 E（资料性）与 gcode.3mf 规范的分工

| 内容 | 本规范 | [gcode.3mf 规范](../gcode.3mf/gcode_3mf_standard.md) | 以谁为准 |
|---|---|---|---|
| OPC 骨架 / Content_Types / 关系约定 | 4.2（引用对方 4.2） | 4.2 | 两文一致，任一 |
| 模型部件（SkipModel 元数据壳） | 5（完整工程几何） | 5（空壳定位） | 各管各形态 |
| 盘索引 plate 节 | 6.1.2 | 6.2 | 键表一致；实例节仅工程包出现 |
| 配置取值形态 / project_settings | 6.3 | 7.1 | **本规范**（共享约定 owner） |
| 内嵌预设 | 6.4 | 7.2 | 本规范 |
| 条件性工程数据文件 | 6.5 | 7.3 | 本规范 |
| 盘缩略图 / Auxiliaries | 6.6 | 6.7 / 7.4 | 两文一致 |
| G-code / MD5 / slice_info 摘要 | —（不涉及） | 6.3～6.5 | gcode 规范 |
| 版本五层 | 7.1 | 8.4（子集） | 本规范 |
| 一致性与校验 | 8 | 8 | 各自包型适用 |

工程 `.3mf` 以 SkipModel 之外的全量策略保存，与 `.gcode.3mf` 互不可替代：前者恢复工程，后者执行打印。两规范的版本演进**应**同步评审（7.5 变更清单对两者同时生效）。

## 参考文献

- 3MF Consortium, *3MF Core Specification* 1.4.0（2025-02-06）
- 3MF Consortium, *3MF Production Extension*
- 3MF Consortium, *3MF Toolpath Extension — Specification & Reference Guide* 1.0.0 RC（2026-09-03）（路线对照）
- GB/T 1.1—2020《标准化工作导则 第 1 部分：标准化文件的结构和起草规则》（体例参考）
- 深度调研：[3MF 版本管理细则](3mf_version_management.md)
