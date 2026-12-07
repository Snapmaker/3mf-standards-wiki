# 回抽校准（Retraction test）

← [Wiki 首页](../home.md)

> [!IMPORTANT]
> **文档状态：草案，尚未经过技术文档评审。**
> 适用软件：Snapmaker Orca 2.4.x。与软件实际行为不一致时，以软件实际行为为准。

回抽是喷嘴停止挤出、准备空驶之前，把耗材往回拉一段，避免熔融耗材从喷嘴口继续流出。回抽不足会拉丝、留料瘤；回抽过多会增加打印时间，还可能磨伤耗材或堵头。`Calibration → Retraction test` 会打印一座回抽塔，每个高度段使用不同的回抽长度，用来找「拉丝最少的最短回抽长度」。

## 目录

- [回抽塔是什么](#回抽塔是什么)
- [开始之前](#开始之前)
- [打印与读结果](#打印与读结果)
- [要调哪些参数](#要调哪些参数)
- [打印机设置与耗材覆盖](#打印机设置与耗材覆盖)
- [保存与复查](#保存与复查)

## 回抽塔是什么

回抽塔是一座竖直塔，从下到上每一段用不同的回抽长度打印。打完比较各段的拉丝和渗料，再把这个长度填回参数。

测试只改变回抽长度，回抽速度、Z-hop、擦拭等参数保持不变。目标是「最短且干净」：在干净的前提下选较小的值，减少回抽时间和磨料风险。

## 开始之前

- 耗材已烘干。受潮耗材本身就会拉丝，会把测试结果带偏。
- 已完成[温度校准](temp_calib.md)、[流量比例校准](flow_ratio_calib.md)和 [Pressure Advance 校准](pressure_advance_calib.md)。PA 和流量比例都会改变喷嘴内压力，先调好再测回抽，结果更可靠。
- 喷嘴安装到位、没有漏料，喷嘴口干净。
- 已选中要校准的耗材和打印机预设。回抽表现和耗材、喷嘴、挤出机结构都有关。
- 打印板附着正常，回抽塔不能倒。

## 打印与读结果

1. 在顶部 `Calibration` 菜单选择 `Retraction test`。
2. 填起始回抽长度、结束回抽长度和步长。默认是 0 mm 到 2 mm，步长 0.1 mm。
3. 点 OK，软件会新建一个测试项目并放入回抽塔。切片后发送打印。
4. 打完从下往上比较各段，找拉丝、渗料最少的一段，量出它距塔底的高度。
5. 在 G-code 预览里搜索 `Calib_Retraction_tower` 注释，它给出该层的 Z 高度和对应的回抽长度。

如果塔底就已经干净，不必继续往上加长度，取能保持干净的最小值即可。如果塔顶仍大量拉丝，先别继续加长度，先检查耗材是否受潮、喷嘴是否漏料或温度是否过高。

> [!WARNING]
> **看专用注释，不看 `; retract`**
> `; retract` 不一定等于实际回抽长度，它不包含「擦拭前回抽」等设置。判断长度请用 `Calib_Retraction_tower` 注释。

## 要调哪些参数

回抽塔只测长度。其他参数要在长度确定后单独试：

| 参数 | 作用 | 什么时候动 |
|---|---|---|
| [回抽长度](../settings/printer/extruder/retraction_length.md) | 每次回抽把耗材拉回多少 | 回抽塔选出的主值 |
| [回抽速度](../settings/printer/extruder/retraction_speed.md) | 拉回的快慢 | 长度合适仍渗料时微调；太快可能磨料打滑 |
| [Z-hop 高度](../settings/printer/extruder/z_hop.md) | 回抽时抬升喷嘴，避免蹭到已打印表面 | 喷嘴容易蹭件时开；它保护表面，但不能替代合适的回抽长度 |
| [擦拭](../settings/printer/extruder/wipe.md) | 回抽时沿最后一段挤出路径移动，擦掉喷嘴口余料 | 有料瘤时开；配合[擦拭距离](../settings/printer/extruder/wipe_distance.md)和[擦拭前回抽比例](../settings/printer/extruder/retract_before_wipe.md)使用 |

Z-hop 的抬升方式由 [Z-hop 类型](../settings/printer/extruder/z_hop_types.md)决定。

## 打印机设置与耗材覆盖

回抽参数有两套入口，建议只在一个地方维护：

- **打印机 → Extruder N → Retraction**：机器级默认值，使用这台打印机的所有耗材都生效。
- **耗材 → Setting Overrides → Retraction**：某个耗材自己的覆盖值。只有勾选字段前的复选框才会启用；不勾选就跟随打印机值。

怎么选：

- 如果这是这台机器上的通用回抽设置，改打印机预设。
- 如果只有这种耗材需要不同的回抽长度、速度或 Z-hop，勾选耗材覆盖，只改这个耗材。
- 两处都填时，勾选覆盖后以耗材值为准；不要让同一个值在两处各维护一份。

机制说明见 [Setting Overrides](../settings/filament/setting_overrides/setting_overrides_reference.md)。对应的耗材覆盖字段有 [`filament_retraction_length`](../settings/filament/setting_overrides/filament_retraction_length.md)、[`filament_retraction_speed`](../settings/filament/setting_overrides/filament_retraction_speed.md) 和 [`filament_z_hop`](../settings/filament/setting_overrides/filament_z_hop.md)。

## 保存与复查

- 改的是打印机参数：保存打印机预设。
- 改的是耗材覆盖：保存耗材预设。
- 保存后正常切片，确认回抽值确实写进了 G-code。
- 换耗材、换喷嘴或大幅调整温度后，回抽表现会变化，建议重测。
- 如果整座塔都拉丝，先排除耗材受潮、喷嘴漏料和温度过高，再考虑加大回抽长度。PLA、ABS 这类不易渗料的材料，可能很小的回抽长度就已经干净，不必追求更大的值。
