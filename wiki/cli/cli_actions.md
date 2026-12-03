# CLI 动作选项（切片、导出与检查）

← [Wiki 首页](../home.md)

命令行切片时，动作选项决定软件对载入的模型做什么：切片、导出工程或模型、查看模型信息、升级 3mf 内的配置。只给变换选项而不给动作选项时，软件会启动图形界面；要执行命令行任务，至少要有一个动作选项。选项语法、布尔/数值写法和设置覆盖规则见 [CLI 模式](cli_mode.md)。

> [!NOTE]
> **以 `--help` 为准**
> 命令行选项会随版本变化。本页按当前软件版本整理，实际可用选项以 `--help` / `-h` 的输出为准。当前版本不提供 `--help-fff` / `--help-sla`。

## 目录

- [动作选项一览](#动作选项一览)
- [切片与 G-code](#切片与-g-code)
- [导出工程 3mf](#导出工程-3mf)
- [切片缓存](#切片缓存)
- [导出 STL](#导出-stl)
- [导出设置](#导出设置)
- [查看模型信息](#查看模型信息)
- [升级 3mf 配置](#升级-3mf-配置)
- [切片限制与检查](#切片限制与检查)
- [其他动作](#其他动作)
- [与上游文档的差异](#与上游文档的差异)

## 动作选项一览

| 选项 | 参数 | 作用 |
|---|---|---|
| `--slice` | `0` 或盘号 `i` | 切片：`0` 全部盘，`i` 第 `i` 盘 |
| `--export-3mf` | 文件名，默认 `output.3mf` | 导出工程 3mf |
| `--export-slicedata` | 目录，默认 `cached_data` | 导出切片缓存 |
| `--load-slicedata` | 目录，默认 `cached_data` | 载入切片缓存，跳过重新切片 |
| `--export-stl` | 无 | 每个对象导出一个 STL |
| `--export-stls` | 目录 | 每个对象导出一个 STL 到指定目录 |
| `--export-settings` | 文件名，默认 `output.json` | 导出当前生效的设置 |
| `--min-save` | 开关 | 导出 3mf 时精简体积 |
| `--info` | 开关 | 输出模型信息，不切片 |
| `--uptodate` | 开关 | 把载入 3mf 内的配置升级到当前版本 |
| `--load-defaultfila` | 开关 | 未显式载入耗材时用首个耗材顶替 |
| `--mtcpp` | 整数，默认 `1000000` | 每盘允许的最大三角面数 |
| `--mstpp` | 秒，默认 `300` | 每盘允许的最长切片时间 |
| `--no-check` | 开关 | 跳过 G-code 路径冲突等检查 |
| `--normative-check` | 开关，默认开 | 执行规范项检查 |
| `--pipe` | 管道名 | 把切片进度写入命名管道（Linux 构建） |

## 切片与 G-code

`--slice` 负责切片并生成 G-code：

- `--slice 0`：切片全部盘。
- `--slice i`：只切片第 `i` 盘；`i` 超过盘数会报错。

```bash
snapmaker-orca model.3mf --slice 0 --outputdir out
```

指定 `--outputdir` 时，每盘 G-code 写入 `<outputdir>/plate_<盘号>.gcode`；不指定时写入临时/备份目录，主要供 `--export-3mf` 内嵌，不适合当作交付文件。当前版本没有独立的 `--export-gcode` 选项，切片即导出 G-code。

同时给多个动作时，按命令行出现顺序执行。例如先切片再导出工程，G-code 会随工程一起写入 3mf。

## 导出工程 3mf

```bash
snapmaker-orca model.3mf --load-settings "process.json;machine.json" --slice 0 --export-3mf project.3mf --outputdir out
```

- 参数是文件名，默认 `output.3mf`；设置 `--outputdir` 时写入该目录。
- 与 `--slice` 同时使用时，切好的 G-code 会一起嵌入工程。
- `--min-save` 配合 `--export-3mf` 使用，去掉不影响打印的附加数据以减小体积。

## 切片缓存

- `--export-slicedata <目录>`：把切片结果缓存到目录，默认 `cached_data`。
- `--load-slicedata <目录>`：直接载入已有缓存，不再重新切片。

两者不能同时使用；`--load-slicedata` 也不能与 `--repetitions` 同用。

```bash
snapmaker-orca model.3mf --slice 0 --export-slicedata cache --outputdir out
snapmaker-orca --load-slicedata cache --export-3mf cached.3mf
```

## 导出 STL

两个选项都按对象导出 STL，文件名形如 `obj_<序号>_<名称>.stl`：

- `--export-stl`：不接参数，写入输出目录下的 `stl/` 子目录；未设置 `--outputdir` 时写入当前目录的 `stl/`。
- `--export-stls <目录>`：写入指定目录。

```bash
snapmaker-orca model.3mf --export-stls out/stl
```

## 导出设置

`--export-settings <文件>` 把当前生效的工艺、打印机和耗材设置导出为 JSON，默认文件名 `output.json`。文件路径按参数原样使用。

```bash
snapmaker-orca model.3mf --load-settings "process.json;machine.json" --export-settings settings.json
```

## 查看模型信息

`--info` 在标准输出打印每个对象的尺寸、包围盒、三角面数、是否流形、体积等信息，不执行切片。信息基于未修复的模型，适合在批处理前做快速检查。

```bash
snapmaker-orca model.stl --info
```

## 升级 3mf 配置

`--uptodate` 把载入 3mf 内嵌的配置值更新到当前软件版本的默认值和字段结构。通常会配合 `--uptodate-settings` / `--uptodate-filaments` 指定当前版本的工艺、机器和耗材预设，见 [CLI 其他选项](cli_misc.md#载入设置与耗材)。

```bash
snapmaker-orca old.3mf --uptodate --uptodate-settings "process.json;machine.json" --export-3mf updated.3mf
```

## 切片限制与检查

- `--mtcpp <数量>`：每盘三角面数上限，默认 `1000000`；超过则报错。
- `--mstpp <秒>`：每盘切片时间上限，默认 `300` 秒；超过则报错。
- `--no-check`：跳过 G-code 路径冲突等有效性检查。
- `--normative-check`：执行规范项检查，默认开启；可用 `--normative-check=0` 关闭。

这些选项只影响切片过程，不改变模型或导出格式。

## 其他动作

- `--load-defaultfila`：对没有显式载入耗材的对象，使用第一个耗材作为默认耗材。
- `--pipe <管道名>`：把切片进度写入命名管道，便于外部工具集成；当前实现只在 Linux 构建中生效，Windows 构建可解析但不产生管道输出。

## 与上游文档的差异

上游命令行文档中的 `--export-gcode`、`--export-svg`、`--repair`、`--export-obj` 等选项在当前软件版本中不可用：`--help` 不列出，传入会提示 `Invalid option`。切片通过 `--slice` 完成，G-code 由 `--outputdir` 写出或嵌入 `--export-3mf` 导出的工程；模型修复没有独立命令行入口。
