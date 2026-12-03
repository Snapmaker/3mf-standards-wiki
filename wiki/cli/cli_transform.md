# CLI 变换选项（排版、旋转与复制）

← [Wiki 首页](../home.md)

变换选项在切片或导出之前改变模型的几何和摆放：自动排版、自动朝向、旋转、缩放、单位换算、贴床、合并和复制。选项语法见 [CLI 模式](cli_mode.md)。

> [!IMPORTANT]
> **按命令行顺序执行**
> 变换按选项在命令行中出现的顺序应用，而不是按本页的排列顺序。`--rotate 90 --scale 2` 先旋转再缩放；`--scale 2 --rotate 90` 先缩放再旋转。多数组合最终结果相同，同时使用多个变换时仍建议明确顺序。

> [!NOTE]
> **以 `--help` 为准**
> 命令行选项会随版本变化。本页按当前软件版本整理，实际可用选项以 `--help` / `-h` 的输出为准。

## 目录

- [选项一览](#选项一览)
- [排版与朝向](#排版与朝向)
- [旋转与缩放](#旋转与缩放)
- [单位与贴床](#单位与贴床)
- [合并与复制](#合并与复制)
- [与上游文档的差异](#与上游文档的差异)

## 选项一览

| 选项 | 参数 | 作用 |
|---|---|---|
| `--arrange` | `0` / `1` / 其他 | 排版：`0` 关闭，`1` 强制开启，其他值自动判断 |
| `--orient` | `0` / `1` / 其他 | 自动朝向：`0` 关闭，`1` 强制开启，其他值自动判断 |
| `--rotate` | 角度（度） | 绕 Z 轴旋转所有对象 |
| `--rotate-x` | 角度（度） | 绕 X 轴旋转所有对象 |
| `--rotate-y` | 角度（度） | 绕 Y 轴旋转所有对象 |
| `--scale` | 倍率（大于 0） | 按倍率缩放所有对象 |
| `--convert-unit` | 开关 | 识别米/英寸模型并换算为毫米 |
| `--ensure-on-bed` | 开关 | 把低于打印板的对象抬到板上 |
| `--assemble` | 开关 | 把所有载入模型合并成一个对象 |
| `--repetitions` | 份数 | 在单盘上复制整个模型 |

## 排版与朝向

- `--arrange 0`：不自动排版，保留模型原有位置。
- `--arrange 1`：强制自动排版。
- `--arrange` 取其他值：由软件按当前情况自动决定是否排版。

`--orient` 的取值含义相同：`0` 不自动朝向，`1` 强制自动朝向，其他值自动判断。排版和朝向都会改变对象在打印板上的位置或姿态，适合批处理时统一整理输入模型。

```bash
snapmaker-orca a.stl b.stl --orient 1 --arrange 1 --slice 0 --outputdir out
```

## 旋转与缩放

```bash
snapmaker-orca model.stl --rotate 90 --scale 2 --slice 0 --outputdir out
```

- `--rotate` 绕 Z 轴（垂直方向）旋转，`--rotate-x` / `--rotate-y` 分别绕 X / Y 轴旋转，单位都是度。
- `--scale` 接受大于 `0` 的倍率；`0` 或负数会报错。缩放同时作用于 X/Y/Z 三个方向。
- 旋转和缩放作用于所有载入对象，不修改原始模型文件。

## 单位与贴床

- `--convert-unit`：检测按米或英寸保存的模型，自动换算为毫米。适合处理来源不明的 STL。
- `--ensure-on-bed`：把部分低于打印板的对象整体抬高，使其坐在打印板上。

```bash
snapmaker-orca model.stl --convert-unit --ensure-on-bed --export-stls out/stl
```

## 合并与复制

- `--assemble`：把所有载入模型合并成一个对象，后续动作对它整体生效。不能与 `--clone-objects` 同用。
- `--repetitions <份数>`：把整个模型在单盘上复制指定份数。必须配合 `--slice i` 指定单个盘；`--slice 0`（全部盘）会报错。份数小于等于 `1` 时不做复制。

```bash
snapmaker-orca model.3mf --slice 1 --repetitions 4 --export-3mf repeated.3mf
```

## 与上游文档的差异

上游命令行文档中的 `--repair`、`--cut` / `--cut-x` / `--cut-y`、`--split`、`--center`、`--align-xy`、`--scale-to-fit`、`--copy`、`--duplicate-grid` 等选项在当前软件版本中不可用：`--help` 不列出，传入会提示 `Invalid option`。需要的切割、修复和摆正操作请在图形界面 Prepare 页完成；复制整盘模型用 `--repetitions`。
