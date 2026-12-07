# VFA 校准

← [Wiki 首页](../home.md)

> [!IMPORTANT]
> **文档状态：草案，尚未经过技术文档评审。**
> 适用软件：Snapmaker Orca 2.4.x。与软件实际行为不一致时，以软件实际行为为准。

VFA（Vertical Fine Artifacts，垂直细纹）是竖直墙面上细密的波纹、条纹或局部粗糙。它通常由电机共振、皮带和同步轮、机架振动在特定速度下被激发，与耗材关系不大。VFA 校准打印一座按高度逐段提速的单壁塔，帮你找出哪些速度会诱发纹路。

## 目录

- [这个校准解决什么问题](#这个校准解决什么问题)
- [开始之前](#开始之前)
- [打印测试](#打印测试)
- [读结果](#读结果)
- [怎么用结果](#怎么用结果)
- [常见问题](#常见问题)
- [相关页面](#相关页面)

## 这个校准解决什么问题

- **VFA 不是转角振纹（ringing）**：ringing 出现在转角之后的墙面，通常用输入整形处理；VFA 是整面墙上的细密纹理，与打印速度强相关。
- **常见来源**：电机在共振转速附近振动（MRR，Motor Resonance Rippling）、皮带张力不对、同步轮顶丝松动、导轨或机架刚性不足、机器放置不稳。
- **典型表现**：同一面墙在不同高度粗细不一；某些速度段出现周期性细纹，换一个速度就消失；换机器摆放位置或加速度后区间改变。

VFA 测试扫描的是外壁速度，不改变耗材和温度，所以结果主要反映打印机和运动参数。同一台机器、同一套运动参数测一次即可，不必每卷耗材重做；但表面是否容易看清取决于耗材光泽和颜色。

## 开始之前

- 先做机械检查：皮带张力、同步轮顶丝、导轨和轴承、电机安装、机器是否放平。机械问题会让任何速度都出现纹路，先修再测。
- 使用不透明、有光泽、颜色较深的耗材，斜光下观察最容易看出细纹。
- 温度、流量比例已基本校准，避免把挤出缺陷当成 VFA。
- 测试沿用当前工艺预设的加速度。加速度会改变共振区间；如果你平时用不同加速度打印，按常用值分别测，或至少在常用加速度下测。
- 测试项目会自动关闭共振规避和悬垂降速，避免外壁速度被这些功能改写。不要在这些临时设置上继续调整；测完新建项目。

## 打印测试

1. 在顶部 `Calibration` 菜单选择 `VFA`。
2. 填写速度范围：
   - `Start speed`：起点，默认 `40 mm/s`。必须大于 `10 mm/s`。
   - `End speed`：终点，默认 `200 mm/s`。至少比 `Start speed` 高一个 `Step`。
   - `Step`：每段的速度增量，默认 `10 mm/s`。
3. 范围要覆盖你平时用到的所有外壁速度。默认 `40–200 mm/s` 是通用起点；常打印更高速度时把 `End speed` 提高。
4. 点 OK，软件新建测试项目并放入 VFA 测试塔；切片后打印。

### 塔身怎么分段

- 塔身从下往上每 `5 mm` 换一个速度，最下面一段是 `Start speed`，每往上一段加一个 `Step`。
- 默认 `40 / 200 / 10 mm/s` 时共 17 段、塔高约 `85 mm`：最下面一段 `40 mm/s`，最上面一段 `200 mm/s`；`0.2 mm` 层高时每段约 25 层。
- 第 k 段（从下往上，k 从 1 数）的速度：

```text
速度 = Start speed + (k − 1) × Step
```

- 测试塔是单壁、螺旋（vase）模式，带 `3 mm` brim，没有填充和顶面，墙面完全暴露，便于观察。
- 请求速度还会被耗材的最大体积速度、机器限值和加速度截断。如果某一段实际达不到标称速度，把 `End speed` 降到耗材能稳定挤出的范围内重测。
- `Start speed`、`End speed`、`Step` 尽量取整，让 `(End − Start)` 能被 `Step` 整除，分段最整齐；否则最顶上可能出现半段。

## 读结果

1. 在光线斜照下从下往上观察塔身，找出明显更粗糙、出现细密竖纹或周期性波纹的段。
2. 数段号：最下面一段是第 1 段（`Start speed`），往上每 `5 mm` 加 1。按上面的公式换算成速度。
3. 记下问题区间的起点和终点速度，例如“`90–130 mm/s` 明显变差，`80 mm/s` 以下干净”。区间边界可能有一两段的过渡，取值时留一点余量。
4. 塔的四个面角度不同，同一速度在不同面的表现可能不一样。以多个面都出现纹路的速度为准；只在单个面出现的轻微纹理可能是模型角度造成的。

> [!TIP]
> **看不清楚时**
> 换深色高光耗材，或在斜射光下拍照对比；把范围收窄、`Step` 改成 `5 mm/s` 再打一座，能更精确地定位区间。

## 怎么用结果

优先用打印机的共振规避功能，把问题速度段整体降速到干净速度：

- [`resonance_avoidance`](../settings/printer/motion_ability/resonance_avoidance.md)：打开共振规避。
- [`max_resonance_avoidance_speed`](../settings/printer/motion_ability/max_resonance_avoidance_speed.md)：填问题区间的上限速度。
- [`min_resonance_avoidance_speed`](../settings/printer/motion_ability/min_resonance_avoidance_speed.md)：填问题区间下方一个干净的速度。

例如问题区间是 `90–130 mm/s`、`80 mm/s` 干净：`max` 填 `130`，`min` 填 `80`。这样外壁请求速度在 `130 mm/s` 及以下时会被降到 `80 mm/s`，高于 `130 mm/s` 的外壁不受共振规避影响。`min` 要低于 `max`，并且选带内下方确实干净的速度；`min` 太高会让规避失效。

如果问题区间一直延伸到常用速度的上限，共振规避救不了高于 `max` 的墙；这时直接把工艺里的 [`outer_wall_speed`](../settings/process/speed/outer_wall_speed.md) 设到干净速度，或降低打印速度。

其他可尝试的方向：

- **加速度**：VFA 区间会随加速度移动。可以调整 [`outer_wall_acceleration`](../settings/process/speed/outer_wall_acceleration.md) 或 [`default_acceleration`](../settings/process/speed/default_acceleration.md) 后重测，找一组不振的速度/加速度组合；不要只改速度而忽略加速度。
- **机械**：皮带张力、同步轮顶丝、电机座和机架刚性。整座塔都粗糙时，先修机械，不要靠降速掩盖。
- **输入整形**：如果固件支持，输入整形可以降低振动。它是另一项独立的进阶校准（`Calibration` → `Input Shaping`），本页不展开。

共振规避属于打印机特性，填好后保存在打印机预设；工艺和耗材预设仍可复用到其他机器。

## 常见问题

- **整座塔都很粗糙**：先查皮带、同步轮和机架，再考虑降低加速度；这通常不是某一个速度段的共振。
- **找不到明显纹路**：换深色高光耗材，斜光观察；缩小范围并把 `Step` 降到 `5 mm/s` 再测。
- **塔身没达到 `End speed`**：耗材最大体积速度、机器限值或加速度在截断速度。降低 `End speed`，或换流量能力更高的耗材/喷嘴组合重测。
- **换了加速度后问题区间变了**：正常。共振区间与加速度相关，按新的常用加速度重测，或重新设置共振规避区间。
- **VFA 和转角振纹分不清**：转角后的振纹是 ringing，优先用输入整形；整面墙的细纹才是 VFA。
- **开启共振规避后还要再测吗**：测试项目会自动关闭共振规避，所以测到的区间是“未规避”的结果。填好规避参数后，正常切片打印一个测试件确认效果即可。

## 相关页面

- [校准总览](calibration_overview.md)
- [Cornering 校准](cornering_calib.md)
- [温度校准](temp_calib.md)
- [流量比例校准](flow_ratio_calib.md)
- [机器限值主题页](../settings/printer/motion_ability/machine_limits_reference.md)
- [共振规避](../settings/printer/motion_ability/resonance_avoidance.md)
- [共振规避下限速度](../settings/printer/motion_ability/min_resonance_avoidance_speed.md)
- [共振规避上限速度](../settings/printer/motion_ability/max_resonance_avoidance_speed.md)
- [外壁速度](../settings/process/speed/outer_wall_speed.md)
