# Cornering 校准

← [Wiki 首页](../home.md)

> [!IMPORTANT]
> **文档状态：草案，尚未经过技术文档评审。**
> 适用软件：Snapmaker Orca 2.4.x。与软件实际行为不一致时，以软件实际行为为准。

Cornering 校准用测试塔找出打印机在转角处能承受的最大速度变化：值太低，转角变圆、打印变慢；值太高，转角出现振纹、过冲，严重时会错层。本页的测试针对 Marlin 2 固件的 Junction Deviation（JD）模型。

## 目录

- [这个校准解决什么问题](#这个校准解决什么问题)
- [开始之前](#开始之前)
- [打印测试](#打印测试)
- [读结果](#读结果)
- [填哪个参数](#填哪个参数)
- [常见问题](#常见问题)
- [相关页面](#相关页面)

## 这个校准解决什么问题

打印头经过转角时必须减速。固件用两种模型决定“能保留多少速度”：

- **经典 Jerk**：规定允许的瞬时速度突变，按 X/Y 轴分别限制。
- **Junction Deviation（JD）**：根据加速度和转角角度计算允许的转角速度，是 Marlin 2 的默认模型。

JD 越大，转角通过得越快，但振纹、过冲和错层风险也越大；JD 越小，转角越稳、越锐利，但打印更慢。两种模型互斥：`Maximum Junction Deviation` 大于 `0` 时启用 JD，等于 `0` 时回到经典 Jerk。两者可以近似换算：

```text
JD ≈ 0.4 × Jerk² / 加速度
```

换算只用于理解数量级，不要用两套模型互相“叠加”调试。

> [!NOTE]
> **Klipper 不使用 Junction Deviation**
> Klipper 固件（例如 Snapmaker U1）的转角速度由固件里的 square corner velocity 控制，软件里不会显示 `Maximum Junction Deviation`，`Cornering` → `Junction Deviation` 测试也不会改变转角。Klipper 用户不必做本项测试；出现振纹时先看 [VFA 校准](vfa_calib.md)，并按固件文档处理输入整形和转角设置。

## 开始之前

- 打印机机械状态良好：皮带张力正常、同步轮顶丝锁紧、导轨和热端不晃。机械松动会让测试结果不可信。
- 确认固件是 Marlin 2 且使用 JD 模式：打印机设置里能看到 `Maximum Junction Deviation`，值大于 `0`。
- 如果打印机使用经典 Jerk，请把 `Maximum Junction Deviation` 设为 `0`，改为调 [`default_jerk`](../settings/process/speed/default_jerk.md) 和 [`machine_max_jerk_x`](../settings/printer/motion_ability/machine_max_jerk_x.md) / [`machine_max_jerk_y`](../settings/printer/motion_ability/machine_max_jerk_y.md)，不要用本测试调 JD。
- 温度、流量比例和 Pressure Advance 已基本校准，避免表面缺陷干扰对转角的判断。
- 使用不透明、有光泽、颜色较深的耗材，振纹更容易看清。
- 测试项目会自动使用单壁、`0.2 mm` 层高、`200 mm/s` 外壁速度、`2000 mm/s²` 加速度，并关闭共振规避和悬垂降速。直接切片打印即可，不要在这些临时设置上继续改。

> [!NOTE]
> **测试项目会临时放宽机器上限**
> 为了让整段 JD 范围都能写进测试 G-code，测试项目会把机器上限临时设到 `1.0 mm`。这个临时值不是校准结果；测完请新建项目，按下面“填哪个参数”把结果填回自己的打印机预设。

## 打印测试

1. 在顶部 `Calibration` 菜单选择 `Cornering` → `Junction Deviation`。
2. 选择 `Test model`：
   - `Ringing Tower`：默认推荐。特征更完整，振纹和转角变化更容易看清，适合精确定值。
   - `Fast Tower`：精简塔，打印更快，适合振纹很强的机器，或第一轮宽范围粗扫。
3. 填写 JD 范围：
   - `Start junction deviation`：起点，默认 `0.000 mm`，通常从 `0` 开始。
   - `End junction deviation`：终点，默认 `0.250 mm`。实际可用值通常落在 `0.01–0.3 mm`；填到 `0.3 mm` 以上时对话框会提示可能错层。对话框也提示 `Lower values = sharper corners but slower speeds`。
4. 点 OK，软件新建测试项目；切片后打印。
5. JD 随高度线性增加：塔底接近 `Start`，转角最稳、最慢；越往上接近 `End`，转角越快，也越容易出现振纹和过冲。

第一轮用较宽的范围找转折点。如果整座塔都很干净，说明 `End` 还不够高；想找更高上限时把 `End` 提高后重打，如果对当前转角速度已经满意也可以就此停止。如果从塔底开始就出现振纹，把 `Start` 降低后重打。找到转折点后，把 `Start` / `End` 收窄到转折点附近，用 `Ringing Tower` 再打一轮，读取更准确的上限值。

## 读结果

从下往上观察塔身，重点看转角外侧和墙面：

- **转角开始出现细密振纹、ghosting 或过冲**：这就是转折点。取转折点下方（更保守）的 JD 作为机器上限；不要取刚出现缺陷的值。
- **转角变圆、棱角不锐利**：JD 偏低，或温度、流量、PA 还有问题。测试项目会把 PA 置 `0`，所以先检查温度和流量。
- **高处出现明显错层**：JD 超过机器承受范围。立即停止使用该值，并把 `End` 降到 `0.3 mm` 以下重测。
- **整座塔都没有变化**：可能是固件没有启用 JD、固件把 JD 限制在更低的值，或固件不是 Marlin 2。先在 G-code 里确认 `M205 J` 的值确实随高度变化（见下）。

### 在 G-code / Preview 中确认数值

测试塔每层都会写入一条 `M205 J...`。切片后：

1. 进入 `Preview`，打开 `View` → `Show G-code Window`（快捷键 `C`）。
2. 拖动层滑块到转折高度，在 G-code 窗口里找到该层最近的一条 `M205 J...`，后面的数值就是这一层的 JD（单位 `mm`）。
3. 也可以导出 G-code 后搜索 `M205 J`，对照高度读取。

如果整份 G-code 里没有 `M205 J`，说明当前固件不会应用 JD；先检查 [G-code 风格](../settings/printer/basic_information/gcode_flavor.md) 和打印机预设里的 `Maximum Junction Deviation`。

## 填哪个参数

- [`machine_max_junction_deviation`](../settings/printer/motion_ability/machine_max_junction_deviation.md)：打印机 → Motion ability → Jerk limitation → `Maximum Junction Deviation`。把测试得到的上限填在这里，保存打印机预设。这是机器层面的天花板，也是正常打印时真正生效的值。
- [`default_junction_deviation`](../settings/process/speed/default_junction_deviation.md)：工艺 → Speed → Jerk(XY) → `Junction Deviation`。可选的单次打印请求值，会被上面的机器上限截断；保持 `0` 表示使用机器上限。多数情况下只填打印机预设即可。
- 如果打印机使用经典 Jerk（`Maximum Junction Deviation` 为 `0`），改用 [`default_jerk`](../settings/process/speed/default_jerk.md) 和 [`machine_max_jerk_x`](../settings/printer/motion_ability/machine_max_jerk_x.md) / [`machine_max_jerk_y`](../settings/printer/motion_ability/machine_max_jerk_y.md) 调整转角，不要把 JD 值填进这些键。
- 保存预设后新建项目，回到正常打印。测试项目里的临时值不要保存。

## 常见问题

- **整座塔完全一样，G-code 里的 `M205 J` 也不变**：固件没有启用 JD，或不是 Marlin 2。Klipper 不使用 JD；Marlin 经典 Jerk 模式请把机器上限设为 `0` 后改调 Jerk。
- **G-code 里有 `M205 J`，但高处数值不再增加**：固件把 JD 限制在更低的值。把固件里的 JD 上限调高，或直接使用固件实际允许的最大值。
- **塔底就有振纹**：`Start` 偏高，或机械、温度、流量有问题。先排除机械松动和挤出问题。
- **塔顶错层**：JD 过高，机器在转角处丢步或抖动过大。降低上限，不要继续试更高值。
- **换了加速度后结果不同**：JD 与加速度相关，换算和手感都会变。校准结果只对测试时的加速度区间有参考意义；大幅改变加速度后建议复查。

## 相关页面

- [校准总览](calibration_overview.md)
- [VFA 校准](vfa_calib.md)
- [温度校准](temp_calib.md)
- [流量比例校准](flow_ratio_calib.md)
- [Pressure Advance 校准](pressure_advance_calib.md)
- [机器限值主题页](../settings/printer/motion_ability/machine_limits_reference.md)
- [Maximum Junction Deviation](../settings/printer/motion_ability/machine_max_junction_deviation.md)
- [Junction Deviation（工艺）](../settings/process/speed/default_junction_deviation.md)
