# 流量比例校准（Flow ratio）

← [Wiki 首页](../home.md)

> [!IMPORTANT]
> **文档状态：草案，尚未经过技术文档评审。**
> 适用软件：Snapmaker Orca 2.4.x。与软件实际行为不一致时，以软件实际行为为准。

流量比例决定实际挤出多少材料。比例偏低会欠挤出、层间有缝、强度不足；比例偏高会过挤出、表面粗糙、尺寸偏大。流量比例不准时，后面的 Pressure Advance 和回抽测试也会被误导，所以它应排在温度之后、PA 之前。

## 目录

- [这个校准解决什么问题](#这个校准解决什么问题)
- [开始之前](#开始之前)
- [YOLO（推荐）](#yolo推荐)
- [两遍法（Pass 1 / Pass 2）](#两遍法pass-1--pass-2)
- [填哪个参数](#填哪个参数)
- [常见问题](#常见问题)

## 这个校准解决什么问题

切片器用流量比例修正“理论挤出量”和“实际挤出量”之间的偏差。偏差来自耗材直径、挤出机标定、热端阻力、材料本身等因素。校准就是打印一组不同流量修正量的试块，挑出表面最好的一块，把修正量换算成新的流量比例。

流量比例是耗材级参数，通常填到耗材预设的 [`filament_flow_ratio`](../settings/filament/filament/filament_flow_ratio.md)。工艺里的 [`print_flow_ratio`](../settings/process/quality/print_flow_ratio.md) 是对象级总比例，一般保持 `1`，不要用它替代耗材校准。

## 开始之前

- 已完成[温度校准](temp_calib.md)。温度不对时，流量试块的高低差会被温度效应掩盖。
- 耗材已烘干，喷嘴干净、无堵塞、无漏料。
- 选择正确的打印机、喷嘴、耗材和工艺预设；测试基于当前耗材的流量比例，所以要先选对耗材。
- 打印板附着可靠，试块不能翘边或脱落。
- 记录当前耗材的流量比例（例如 `0.98`），后面要用它做换算。

## YOLO（推荐）

YOLO 是一次打印、直接加减修正量的方法，适合大多数情况。

1. 在顶部 `Calibration` 菜单打开 `Flow rate`，选择 `YOLO (Recommended)`（步长 `0.01`）或 `YOLO (perfectionist version)`（步长 `0.005`）。
2. 软件会新建一个测试项目，里面是一组流量修正量不同的试块。切片后打印。
3. 逐块看顶面：
   - 顶面最平滑
   - 图案线条之间没有可见缝隙
   - 内圈螺旋和外圈之间没有明显分界线或堆积
4. 选中最平滑、缝隙最少的一块，记下它的修正量（例如 `+0.01`）。
5. 用 **旧流量比例 ± 修正量** 得到新值：
   - 旧值 `0.98`，选中 `+0.01` → 新值 `0.99`
   - 旧值 `0.98`，选中 `-0.01` → 新值 `0.97`
6. 把新值填进耗材预设的 `filament_flow_ratio`，保存预设。

> [!TIP]
> 如果两块看起来都差不多，选更接近旧值的一块，避免一次调整过大。YOLO 的修正范围通常是 `-0.05` 到 `+0.05`；如果最佳块落在边缘，说明偏差较大，先检查挤出机标定、耗材直径和温度。

## 两遍法（Pass 1 / Pass 2）

两遍法是旧方法，用百分比修正，分粗调和细调两次。

1. 在 `Calibration → Flow rate` 选择 `Pass 1`，打印一组修正量为百分比的试块。
2. 选出顶面最平滑的一块，记下百分比修正量（例如 `+5`）。
3. 用 **旧流量比例 × (100 + 修正量) / 100** 计算新值：
   - `0.98 × (100 + 5) / 100 = 1.029`
4. 把新值填进 `filament_flow_ratio`，保存预设。
5. 再做 `Pass 2`，试块的修正量范围更窄，重复“选块 → 换算 → 保存”。
6. 两遍结果接近时即可停止；不要在单次结果上反复来回调。

> [!NOTE]
> Pass 1 / Pass 2 的试块数量和修正范围由软件生成，具体以当前版本对话框为准；不同版本可能略有差异。YOLO 更省材料和时间，优先用 YOLO。

## 填哪个参数

- [`filament_flow_ratio`](../settings/filament/filament/filament_flow_ratio.md)：耗材级流量比例，校准结果填这里。
- [`print_flow_ratio`](../settings/process/quality/print_flow_ratio.md)：对象级总比例，通常保持 `1`；只有同一个耗材在不同对象上需要不同总流量时才改。
- [`line_width`](../settings/process/quality/line_width.md) / [`filament_diameter`](../settings/filament/filament/filament_diameter.md)：流量计算的基础。线宽或耗材直径明显不对时，先修正基础值，不要用流量比例硬补。

改完后保存耗材预设。流量比例变化会影响 PA 和回抽表现；如果改动超过约 2%，建议重新做 [Pressure Advance 校准](pressure_advance_calib.md)。

## 常见问题

- **所有试块都粗糙/有缝**：先查温度、喷嘴堵塞、挤出机打滑和耗材直径，不要只调流量。
- **最佳块在量程边缘**：偏差较大；检查 E 步/rotation distance、耗材直径设置和挤出机标定。
- **顶面好但侧壁有纹**：可能是 PA、温度或冷却问题，不一定是流量比例。
- **不同试块差异很小**：说明当前流量已经接近合适，选中间值即可。
- **换了新耗材/新喷嘴**：重新校准；不同颜色和不同批次的耗材也可能有差异。

## 相关页面

- [温度校准](temp_calib.md)
- [Pressure Advance 校准](pressure_advance_calib.md)
- [最大体积速度校准](volumetric_speed_calib.md)
- [耗材流量比例](../settings/filament/filament/filament_flow_ratio.md)
- [对象流量比例](../settings/process/quality/print_flow_ratio.md)
