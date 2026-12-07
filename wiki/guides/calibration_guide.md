# 校准指南：从新耗材到可用预设

← [Wiki 首页](../home.md)

> [!IMPORTANT]
> **文档状态：草案，尚未经过技术文档评审。**
> 适用软件：Snapmaker Orca 2.4.x。与软件实际行为不一致时，以软件实际行为为准。

这是一份按顺序执行的校准指南：从一卷新耗材开始，经过温度、流量、Pressure Advance、最大体积速度和回抽，最后得到一套可信的耗材/工艺参数。每个测试的具体操作、判读和填值位置在对应页面；本篇只讲整体流程和取舍。

## 目录

- [先判断要不要校准](#先判断要不要校准)
- [推荐顺序](#推荐顺序)
- [一次校准需要准备什么](#一次校准需要准备什么)
- [每步的结果填到哪里](#每步的结果填到哪里)
- [进阶校准什么时候做](#进阶校准什么时候做)
- [记录与复现](#记录与复现)

## 先判断要不要校准

出现下面情况时，值得做一轮校准：

- 新耗材、换品牌/颜色/批次，打印效果明显不同
- 换喷嘴、热端或挤出机后，流量或温度明显偏了
- 有稳定的缺陷：缺料、层间不牢、转角堆料、拉丝、表面粗糙
- 需要把尺寸/配合做到较紧的公差

如果现有预设一直打印正常，不必为了“校准”而校准。先排除机械问题（喷嘴堵塞、挤出机打滑、打印板附着、耗材受潮），否则校准结果会被机械问题带偏。

## 推荐顺序

按下面的顺序做。后一项依赖前一项的结果；跳着做通常要返工。

| 顺序 | 校准 | 主要目的 | 页面 |
|---|---|---|---|
| 1 | 温度 | 确定材料的打印温度窗口，后续测试都以它为基准 | [温度校准](../calibration/temp_calib.md) |
| 2 | 流量比例 | 修正实际挤出量，让尺寸和表面接近目标 | [流量比例校准](../calibration/flow_ratio_calib.md) |
| 3 | Pressure Advance | 修正喷嘴压力波动，改善转角和线尾 | [Pressure Advance 校准](../calibration/pressure_advance_calib.md) |
| 4 | 最大体积速度 | 找到热端的安全流量上限，给速度设限 | [最大体积速度校准](../calibration/volumetric_speed_calib.md) |
| 5 | 回抽 | 减少拉丝和渗料，改善停靠/空驶 | [回抽校准](../calibration/retraction_calib.md) |

> [!NOTE]
> **菜单顺序不是执行顺序**
> `Calibration` 菜单里的排列与建议顺序不同，按上表执行。

> [!NOTE]
> **流量比例和 PA 会互相影响**
> 流量比例改动较大时，回头复查一次 Pressure Advance；PA 改动很大时，也建议复查流量比例。

## 一次校准需要准备什么

- 耗材已烘干，打印板干净、附着可靠。
- 已选中正确的打印机、喷嘴、耗材和工艺预设。
- 挤出机在固件里的 E 步 / rotation distance 已校准；这一项不在切片软件里做。
- 喷嘴无堵塞、无漏料，安装到位。
- 留出足够时间：每项测试都要打印、冷却、判读，再改参数。
- 一次只改一个变量；改完保存预设，再进入下一项。

校准会新建专用测试项目，里面带测试用的临时设置。测试完成后请新建项目再打印正式模型，不要把校准项目当正式工程继续用。

## 每步的结果填到哪里

| 校准 | 结果主要填到 |
|---|---|
| 温度 | 耗材预设的 `nozzle_temperature` / `nozzle_temperature_initial_layer` |
| 流量比例 | 耗材预设的 `filament_flow_ratio` |
| Pressure Advance | 耗材预设的 `pressure_advance`（多工具时分别填） |
| 最大体积速度 | 耗材预设的 `filament_max_volumetric_speed` |
| 回抽 | 打印机/耗材的回抽参数（长度、速度、Z-hop 等） |

填完后保存为用户预设；只保存工程不会更新预设库。

## 进阶校准什么时候做

打印机侧的进阶校准不必每次换耗材都做，通常在换硬件或出现持续振纹/垂纹时做：

- [Cornering 校准](../calibration/cornering_calib.md)：Junction Deviation 测试。主要面向 Marlin 2；**Snapmaker U1 使用 Klipper，固件不使用 junction deviation，这个测试不会改变 U1 的转角行为**。
- [VFA 校准](../calibration/vfa_calib.md)：速度扫掠找振纹区间，配合共振规避使用。

Input Shaping、Adaptive Pressure Advance、Tolerance 等向导在当前版本没有对应菜单入口；需要时手动处理，不要照搬其他版本的流程。

## 记录与复现

建议为每卷耗材记录：

- 品牌、材料、颜色、批次、烘干条件
- 温度、流量比例、PA、最大体积速度、回抽
- 使用的喷嘴直径和打印板类型
- 校准日期和测试结果照片（可选）

同一卷耗材换喷嘴或换打印板时，至少复查温度和最大体积速度；换材料类型时整套重做。记录能让下次换料时快速回到可用参数，而不是从头试。

## 相关页面

- [校准总览](../calibration/calibration_overview.md)
- [温度校准](../calibration/temp_calib.md)
- [流量比例校准](../calibration/flow_ratio_calib.md)
- [Pressure Advance 校准](../calibration/pressure_advance_calib.md)
- [最大体积速度校准](../calibration/volumetric_speed_calib.md)
- [回抽校准](../calibration/retraction_calib.md)
- [Cornering 校准](../calibration/cornering_calib.md)
- [VFA 校准](../calibration/vfa_calib.md)
