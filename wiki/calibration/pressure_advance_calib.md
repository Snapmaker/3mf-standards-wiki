# Pressure Advance 校准

← [Wiki 首页](../home.md)

> [!IMPORTANT]
> **文档状态：草案，尚未经过技术文档评审。**
> 适用软件：Snapmaker Orca 2.4.x。与软件实际行为不一致时，以软件实际行为为准。

Pressure Advance（PA）补偿喷嘴内部的压力滞后：打印头加速时挤出会落后，减速时又会多挤。PA 调好后，转角更方正、线尾和接缝更干净，高速打印的表面也更均匀。PA 与温度、流量比例强相关，应在两者校准之后再做。

## 目录

- [这个校准解决什么问题](#这个校准解决什么问题)
- [开始之前](#开始之前)
- [打印测试](#打印测试)
- [读结果](#读结果)
- [填哪个参数](#填哪个参数)
- [常见问题](#常见问题)

## 这个校准解决什么问题

熔体在喷嘴和热端里是可压缩的。打印头突然加速时，实际挤出量要过一小段时间才跟上；突然减速时，压力又会让多余材料继续挤出。表现包括：

- 转角外侧鼓包、内侧缺料
- 线尾/接缝处出现小凸起或拉丝
- 高速段和低速段表面不一致
- 换向处出现振纹或“墨滴”

PA 让固件在加速时提前多挤、减速时提前少挤，从而抵消这段滞后。不同耗材、不同温度、不同喷嘴和不同挤出机（直驱/远程）需要的 PA 都不同。

## 开始之前

- 已完成[温度校准](temp_calib.md)和[流量比例校准](flow_ratio_calib.md)。温度或流量不准时，PA 测试看到的缺陷可能来自前两者。
- 固件支持 PA：
  - Klipper 使用 `SET_PRESSURE_ADVANCE`
  - Marlin 使用 `M900`（Linear Advance），且固件里要启用
  - 其他固件以实际支持为准
- 已选择正确的打印机、喷嘴、耗材和工艺预设。
- 耗材已烘干，喷嘴干净；PA 测试对拉丝和渗料很敏感。
- 知道挤出机类型：直驱（DDE）还是远程（Bowden）。对话框里的 `Extruder type` 要选对，默认范围会随之变化。

## 打印测试

1. 在顶部 `Calibration` 菜单选择 `Pressure advance`。
2. 选择 `Extruder type`：`DDE`（直驱）或 `Bowden`（远程）。
3. 选择 `Method`：`PA Tower`、`PA Line` 或 `PA Pattern`。
4. 填写测试范围：
   - `Start PA`：起点，默认 `0.0`
   - `End PA`：终点；直驱默认 `0.1`（Pattern 为 `0.08`），远程默认 `1.0`
   - `PA step`：步长；直驱默认 `0.002`（Pattern 为 `0.005`），远程默认 `0.02`（Pattern 为 `0.05`）
   - `Accelerations` / `Speeds`：仅 `PA Pattern` 可填，逗号分隔；留空则用默认值
   - `Print numbers`：在测试件上打印对应数值，便于对照
5. 点 OK，软件新建测试项目；切片后打印。

### PA Tower

塔身从下到上按 `Start PA` 到 `End PA` 逐步升高，每毫米高度对应一个 `PA step`。打印后找出转角、接缝最干净的高度，用：

```text
PA = Start PA + PA step × 高度(mm)
```

例如起点 `0`、步长 `0.002`、最佳高度 `8 mm`，则 PA = `0 + 0.002 × 8 = 0.016`。塔会被裁到设定范围，顶部不会超过 `End PA`。

### PA Line

一组并排线条，每条对应一个 PA 值。打印快、耗材少，但结果依赖首层质量；首层不平或附着不好时容易误判。选线条最均匀、转角最干净的一条。

### PA Pattern

Ellis 风格的转角图案，可在一个项目中放多组测试，并分别设置加速度和速度。适合高速打印机和需要分速度段确认的情况。选转角填充最均匀、没有鼓包或空隙的图案。

## 读结果

- **转角鼓包**：PA 偏低，熔体在减速时多挤。
- **转角缺料/圆角**：PA 偏高，加速时提前量过大。
- **线尾/接缝凸起**：PA 偏低或回抽/擦拭配合不好。
- **表面出现周期性纹路**：PA 与加速度/速度不匹配；Pattern 方法可以分速度段看。
- **整段都不均匀**：先回到温度和流量比例，不要继续加 PA。

选“转角最方正、线宽最均匀、没有明显鼓包或空隙”的值。不要追求单点完美；在最佳值附近取中间，避免过拟合。

## 填哪个参数

- [`pressure_advance`](../settings/filament/filament/pressure_advance.md)：耗材级 PA 值，测试结果填这里。
- [`enable_pressure_advance`](../settings/filament/filament/enable_pressure_advance.md)：该耗材是否启用 PA；关闭时上面的值不生效。
- [`adaptive_pressure_advance`](../settings/filament/filament/adaptive_pressure_advance.md)：按流量/速度自适应调整 PA。它不能替代基础 PA 校准；先校准固定值，再决定是否启用自适应。
- 换喷嘴、换耗材、温度大幅变化或挤出机硬件改动后，重新校准。

保存耗材预设后再正常打印。

## 常见问题

- **所有测试件都拉丝**：先烘干耗材、检查温度和回抽；PA 不能消除耗材受潮造成的拉丝。
- **塔/线条第一层就失败**：检查打印板附着和首层高度；Line 方法尤其依赖首层。
- **PA 调到很大才有改善**：可能流量比例或温度不对，也可能固件没有真正启用 PA。
- **远程挤出机范围很大**：Bowden 的 PA 通常在 `0.2–1.0` 量级，默认终点 `1.0` 是合理起点；直驱通常在 `0–0.1`。
- **Klipper 报错**：确认固件启用了 `SET_PRESSURE_ADVANCE`，且没有与其他 PA 宏冲突。
- **Marlin 无效**：确认 `LIN_ADVANCE` 已编译进固件；部分机型默认未启用。

## 相关页面

- [温度校准](temp_calib.md)
- [流量比例校准](flow_ratio_calib.md)
- [最大体积速度校准](volumetric_speed_calib.md)
- [回抽测试](retraction_calib.md)
- [耗材 Pressure Advance](../settings/filament/filament/pressure_advance.md)
- [启用 Pressure Advance](../settings/filament/filament/enable_pressure_advance.md)
