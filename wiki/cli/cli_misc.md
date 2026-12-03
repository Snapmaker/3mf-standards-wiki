# CLI 其他选项（设置、输出与帮助）

← [Wiki 首页](../home.md)

除动作和变换之外，命令行还提供一组运行选项：载入预设、选择或复制对象、指定输出目录和数据目录、调整日志级别、写入 3mf 元数据以及控制打印行为。选项语法和设置覆盖规则见 [CLI 模式](cli_mode.md)。

> [!NOTE]
> **以 `--help` 为准**
> 命令行选项会随版本变化。本页按当前软件版本整理，实际可用选项以 `--help` / `-h` 的输出为准。当前版本不提供 `--help-fff` / `--help-sla`。

## 目录

- [选项一览](#选项一览)
- [载入设置与耗材](#载入设置与耗材)
- [选择与复制对象](#选择与复制对象)
- [输出目录与日志](#输出目录与日志)
- [排版行为](#排版行为)
- [3mf 元数据](#3mf-元数据)
- [打印行为](#打印行为)
- [帮助与版本](#帮助与版本)
- [与上游文档的差异](#与上游文档的差异)

## 选项一览

| 选项 | 参数 | 作用 |
|---|---|---|
| `--load-settings` | `"工艺.json;机器.json"` | 载入工艺 / 打印机设置 |
| `--load-filaments` | `"耗材1.json;耗材2.json"` | 载入耗材设置 |
| `--uptodate-settings` | `"工艺.json;机器.json"` | 配合 `--uptodate` 使用的当前版本设置 |
| `--uptodate-filaments` | `"耗材1.json;耗材2.json"` | 配合 `--uptodate` 使用的当前版本耗材 |
| `--load-custom-gcodes` | JSON 文件 | 载入换料 G-code 定义 |
| `--load-filament-ids` | `"1,2,1"` | 为每个输入对象指定耗材编号 |
| `--skip-objects` | `"3,5,10"` | 跳过指定编号的对象 |
| `--clone-objects` | `"1,3,1"` | 为每个输入文件指定复制份数 |
| `--load-assemble-list` | 配置文件 | 从配置文件载入整盘对象与摆放 |
| `--datadir` | 目录 | 本次运行使用的配置数据目录 |
| `--outputdir` | 目录 | 导出文件的输出目录 |
| `--debug` | `0`–`5` | 日志级别，默认 `1`（error） |
| `--allow-multicolor-oneplate` | 开关，默认开 | 允许不同耗材/颜色排到同一盘 |
| `--allow-rotations` | 开关，默认开 | 排版时允许旋转对象 |
| `--avoid-extrusion-cali-region` | 开关，默认关 | 排版时避开挤出校准区域 |
| `--makerlab-name` | 名称 | 写入 3mf 的 MakerLab 名称 |
| `--makerlab-version` | 版本 | 写入 3mf 的 MakerLab 版本 |
| `--metadata-name` | `"名称1;名称2"` | 自定义 3mf 元数据字段名 |
| `--metadata-value` | `"值1;值2"` | 自定义 3mf 元数据字段值 |
| `--enable-timelapse` | 开关，默认关 | 按使用延时摄影处理本次切片 |
| `--skip-modified-gcodes` | 开关，默认关 | 跳过 3mf 内嵌的修改版 G-code |
| `--allow-newer-file` | 开关，默认关 | 允许切片更高版本软件保存的 3mf |

## 载入设置与耗材

- `--load-settings "工艺.json;机器.json"`：载入工艺和打印机设置，多个文件用分号分隔；重复传该选项会继续累加。
- `--load-filaments "耗材1.json;耗材2.json"`：载入耗材设置，同样用分号分隔。
- `--uptodate-settings` / `--uptodate-filaments`：与 `--uptodate` 一起使用，为载入的 3mf 提供当前版本的工艺、机器和耗材预设。耗材数量需要与当前耗材槽数一致。
- `--load-custom-gcodes <文件>`：载入换料 G-code 定义。
- `--load-filament-ids "1,2,1"`：按输入对象逐个指定耗材编号，列表长度必须等于输入文件数；必须与 `--load-filaments` 同用。载入 3mf 时不能使用。

```bash
snapmaker-orca model.3mf --load-settings "process.json;machine.json" --load-filaments "f1.json;f2.json" --slice 0 --export-3mf out.3mf
```

## 选择与复制对象

- `--skip-objects "3,5,10"`：跳过指定编号的对象。编号对应 3mf 或切片日志中的对象编号。
- `--clone-objects "1,3,1"`：按输入文件逐个指定复制份数，列表长度必须等于输入文件数；必须与 `--load-filaments` 同用，单个值最大 `512`。载入 3mf 时不能使用，也不能与 `--assemble` 同用。
- `--load-assemble-list <文件>`：从配置文件直接载入整盘对象、摆放和参数，此时不能再给位置参数形式的模型文件，也不能使用任何[变换选项](cli_transform.md)。

```bash
snapmaker-orca a.stl b.stl --load-filaments "f1.json;f2.json" --clone-objects "2,1" --slice 0 --outputdir out
```

## 输出目录与日志

- `--datadir <目录>`：本次运行改用指定目录读写配置数据，便于维护独立配置集。
- `--outputdir <目录>`：导出文件的输出目录。切片 G-code 写入 `plate_<盘号>.gcode`，`--export-3mf` 的文件也写入该目录。请先确保目录存在。
- `--debug <0-5>`：日志级别，`0` fatal、`1` error、`2` warning、`3` info、`4` debug、`5` trace，默认 `1`。日志输出到标准输出；当前版本没有单独的日志文件选项。

```bash
snapmaker-orca model.3mf --outputdir out --debug 3 --slice 0
```

## 排版行为

以下选项影响 `--arrange` 的排版结果：

- `--allow-multicolor-oneplate`：允许不同耗材或颜色的对象排到同一盘，默认开启；可用 `=0` 关闭。
- `--allow-rotations`：排版时允许旋转对象以节省空间，默认开启。
- `--avoid-extrusion-cali-region`：排版时避开打印板上的挤出校准区域，默认关闭。

## 3mf 元数据

- `--makerlab-name <名称>`、`--makerlab-version <版本>`：生成 3mf 时写入 MakerLab 来源信息。
- `--metadata-name "名称1;名称2"`、`--metadata-value "值1;值2"`：追加自定义元数据，两个列表按位置一一对应，用分号分隔。

```bash
snapmaker-orca model.3mf --makerlab-name my-tool --makerlab-version 1.0 --metadata-name "job;owner" --metadata-value "A123;team" --export-3mf out.3mf
```

## 打印行为

- `--enable-timelapse`：按使用延时摄影处理本次切片，默认关闭。
- `--skip-modified-gcodes`：跳过打印机或耗材预设写进 3mf 的修改版 G-code，默认关闭。
- `--allow-newer-file`：允许切片由更高版本软件保存的 3mf，默认关闭。

## 帮助与版本

- `--help` / `-h`：打印命令行选项列表，首行同时给出版本信息。
- 当前版本没有 `--version` 选项，需要版本号时看 `--help` 首行或图形界面的关于页面。
- `--help-fff` / `--help-sla` 在当前版本不可用；完整的打印参数列表请查阅对应的设置页文档。

## 与上游文档的差异

上游命令行文档中的 `--export-statistics`、`--logfile`、`--align-to-y-axis`、`--allow-mix-temp` 等选项在当前软件版本中不可用：`--help` 不列出，传入会提示 `Invalid option`。

`--downward-check` / `--downward-settings` 是打印机向下兼容检查的入口，但当前版本的 `--downward-check` 需要跟一个参数且随后会被拒绝，检查功能暂不可用，本页不展开；待该功能可用后再补充用法。
