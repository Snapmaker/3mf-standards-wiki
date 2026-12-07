# 绘画工具：支撑、接缝与毛面

← [Wiki 首页](../home.md)

> [!IMPORTANT]
> **文档状态：草案，尚未经过技术文档评审。**
> 适用软件：Snapmaker Orca 2.4.x。与软件实际行为不一致时，以软件实际行为为准。

Prepare 工具栏里有三个在模型表面“画”的笔刷工具：`Support Painting` 决定哪里生成支撑，`Seam painting` 决定接缝落在哪里，`Paint-on fuzzy skin` 决定哪里做毛面。它们共用一套笔刷和视图操作，但画上去的数据和对应的切片设置不同。

## 目录

- [开始之前](#开始之前)
- [共同操作](#共同操作)
- [支撑绘制](#支撑绘制)
- [接缝绘制](#接缝绘制)
- [毛面绘制](#毛面绘制)
- [实用技巧](#实用技巧)
- [常见错误](#常见错误)
- [相关页面](#相关页面)

## 开始之前

- 选中要绘制的对象。绘制只对模型零件生效，修改器零件不参与。
- 先选好工艺预设。支撑绘制依赖 `enable_support` 和 `support_type`，接缝绘制依赖 `seam_position`，毛面绘制依赖 `fuzzy_skin_thickness`、`fuzzy_skin_point_distance` 等设置。
- 绘制数据保存在对象上，也会随项目写入 3mf。大面积绘制前先保存项目；绘制过程可以用 `Ctrl+Z` 撤销。
- 绘制时看到的是三角面颜色，切片预览里才是最终效果。画完务必切片确认。

## 共同操作

三个工具的鼠标操作基本一致：

| 工具 | 画上 | 阻挡 | 擦除 | 笔刷形状 | 尺寸标签 |
|---|---|---|---|---|---|
| `Support Painting` | 左键 `Enforce supports` | 右键 `Block supports` | `Shift+左键` `Erase` | `Circle`、`Sphere`、`Fill`、`Gap Fill` | `Pen size` |
| `Seam painting` | 左键 `Enforce seam` | 右键 `Block seam` | `Shift+左键` `Erase` | `Circle`、`Sphere` | `Brush size` |
| `Paint-on fuzzy skin` | 左键 `Add fuzzy skin` | 无 | `Shift+左键` `Remove fuzzy skin` | `Circle`、`Sphere`、`Triangle`、`Fill` | `Brush size` |

通用操作：

- 按住左键拖动连续绘制；`Shift+左键` 拖动连续擦除。
- `Ctrl+滚轮` 调整笔刷尺寸，`Alt+滚轮` 进入 `Section view` 剖切视图。剖切后用 `Reset direction` 恢复。
- `Erase all painting` 清空当前对象的全部绘制数据。
- 支撑和接缝的强制区域显示为绿色，阻挡区域显示为红色。
- `Fill` 是智能填充：单击一个面，会按 `Smart fill angle` 把角度接近的连通面一起填上。`Triangle` 是逐三角面点选。
- 笔刷只作用于模型零件，修改器零件不参与。被遮挡的面用 `Section view` 转过去画。
- 退出工具后绘制仍然保留；重新进入对应工具可以继续修改。

> [!NOTE]
> **先切片再判断效果**
> 绘制颜色只表示“标记了什么”，不代表最终一定会生成支撑、接缝或毛面。支撑是否生成还看 `enable_support` / `support_type`，接缝还看 `seam_position`，毛面还看毛面参数。

## 支撑绘制

`Support Painting` 用来在模型表面强制添加支撑或阻挡自动支撑。

### 前置条件

- 工艺设置里已打开 `enable_support`。关闭时，画了强制支撑也不会生成。
- 已选择 `support_type`。自动模式（`Normal (auto)`、`Tree (auto)`）会先生成自动支撑，再用绘制结果覆盖；手动模式（`Normal (manual)`、`Tree (manual)`）只生成强制支撑。

### 操作步骤

1. 选中对象，在工具栏点 `Support Painting`（画布聚焦时可用快捷键 `Ctrl+L`）。
2. 在 `Tool type` 里选择笔刷：
   - `Circle`：屏幕上的圆形笔刷，适合在可见表面快速涂抹。
   - `Sphere`：球形笔刷，能一次画到转弯和侧面的面。
   - `Fill`：智能填充，适合整片区域；用 `Smart fill angle` 控制填充范围。
   - `Gap Fill`：补缝隙，用 `Gap area` 控制补缝阈值，点 `Perform` 应用。
3. 左键画 `Enforce supports`，右键画 `Block supports`，`Shift+左键` 擦除。
4. 需要按悬垂角度找区域时，调整 `Highlight overhang areas`，或勾选 `On overhangs only` 把笔刷限制在亮显的悬垂面上。
5. 退出工具，切片查看支撑预览。

### 与设置的关系

| 设置 | 作用 |
|---|---|
| `enable_support` | 支撑总开关。关闭时不生成任何支撑，绘制数据仍保留 |
| `support_type` | 自动模式会生成自动支撑并接受强制/阻挡；手动模式只生成强制支撑 |
| `support_threshold_angle` | 自动支撑判定悬垂的角度阈值，默认 `30°`。支撑绘制面板的悬垂亮显会参考这个值，悬停时提示 `Auto support threshold angle: N`；手动模式或未开支撑时提示 `No auto support` |
| `Highlight overhang areas` | 只影响绘制时的亮显，范围 `0–90°`，不直接改支撑生成角度 |
| `On overhangs only` | 勾选后只能在亮显的悬垂面上绘制，防止画到不需要支撑的面 |
| `Smart fill angle` | `Fill` 智能填充的角度容差，范围 `0–90°`；值越大，填充越容易跨到转折面 |
| `Gap area` | `Gap Fill` 补缝的面积阈值；小于阈值的缝隙会被合并 |

相关的支撑参数见[支撑设置](../settings/process/support/enable_support.md)。

## 接缝绘制

`Seam painting` 用来在模型外壁上强制接缝位置，或阻挡接缝落在某些面上。

### 前置条件

- 接缝只出现在侧壁的层起点附近，画在顶面、底面或近乎水平、没有层起点的面上通常不会产生效果。
- `seam_position` 决定基础排布策略；绘制结果会覆盖基础策略选出的位置。

### 操作步骤

1. 选中对象，在工具栏点 `Seam painting`（画布聚焦时可用快捷键 `Ctrl+P`）。
2. 在 `Brush shape` 里选择 `Circle` 或 `Sphere`，用 `Brush size` 调整笔刷。
3. 左键画 `Enforce seam`，右键画 `Block seam`，`Shift+左键` 擦除。
4. 需要画竖直直线时勾选 `Vertical`，拖动时笔刷只沿屏幕竖直方向移动。
5. 用 `Section view` 查看内壁和背面，补画被遮挡的区域。
6. 退出工具，切片查看接缝预览。

### 与设置的关系

- `seam_position` 可选 `Nearest`、`Aligned`、`Aligned back`、`Back`、`Random`。绘制强制/阻挡在所有策略下都会被尊重；`Aligned` 系列会优先把接缝对齐到强制区域的中心。
- `Random` 仍会避开拓扑上的阻挡面，并优先考虑强制面；画了阻挡不代表接缝一定完全消失，还要检查同一层的其他外壁。
- `seam_gap`、`scarf joint` 等接缝设置继续生效；绘制只改变接缝的落点。

相关参数见[接缝位置](../settings/process/quality/seam_position.md)。

## 毛面绘制

`Paint-on fuzzy skin` 用来只给模型的局部区域加毛面，其他区域保持光滑。

### 前置条件

- 全局 `fuzzy_skin` 可以保持 `None`。毛面绘制会把画到的区域单独按毛面处理，不需要先打开全局毛面。
- 毛面的实际粗糙程度由 `fuzzy_skin_thickness`、`fuzzy_skin_point_distance`、`fuzzy_skin_noise_type` 等工艺设置决定，绘制只决定范围。

### 操作步骤

1. 选中对象，在工具栏点 `Paint-on fuzzy skin`（画布聚焦时可用快捷键 `Ctrl+H`）。
2. 在 `Tool type` 里选择笔刷：
   - `Circle`、`Sphere`：常规笔刷，用 `Brush size` 调整范围。
   - `Triangle`：逐个三角面点选，适合小范围精修。
   - `Fill`：智能填充，用 `Smart fill angle` 控制填充范围。
3. 左键 `Add fuzzy skin`，`Shift+左键` `Remove fuzzy skin`。毛面绘制没有 `Block` 选项，擦除请用 `Shift+左键` 或 `Erase all painting`。
4. 用 `Section view` 检查背面和内孔，补画需要毛面的区域。
5. 退出工具，切片查看毛面效果。

### 与设置的关系

- 画到的区域会按 `Contour and hole` 处理（外轮廓和内孔都会毛化，内壁不毛化）。如果全局 `fuzzy_skin` 已经是 `All`，整个外表面都已经毛面，绘制不会产生额外差异。
- `fuzzy_skin_thickness` 控制毛面的起伏宽度；不要超过外壁线宽太多。
- `fuzzy_skin_point_distance` 控制毛面点的间距；值越小越密，打印时间和表面粗糙度都会增加。
- `fuzzy_skin_first_layer` 关闭时，首层即使画了毛面也不会毛化。
- 对象同时有毛面绘制和 `xy_hole_compensation` / `xy_contour_compensation` 时，切片会提示尺寸补偿不生效。需要精确尺寸时，先决定保留毛面还是保留补偿。

相关参数见[Fuzzy Skin](../settings/process/others/fuzzy_skin.md)、[毛面厚度](../settings/process/others/fuzzy_skin_thickness.md)、[毛面点距](../settings/process/others/fuzzy_skin_point_distance.md)。

## 实用技巧

- 先用大笔刷铺范围，再换小笔刷修边缘；不要一开始就用最小笔刷抠细节。
- 支撑绘制优先用 `Fill` 整片处理，再用 `Circle` 补边。强制支撑画得越少，越容易拆。
- 接缝绘制先确定一条竖直的隐藏边，再用 `Vertical` 画直线；比一层层点更整齐。
- 毛面绘制适合手柄、握持面等局部区域。先切片看效果，再决定是否扩大范围。
- 复杂模型用 `Section view` 逐层检查，避免背面漏画或误画。
- 绘制数据会随项目保存。需要对比方案时，先复制对象再分别绘制。

## 常见错误

- **支撑画了但不生成**：检查 `enable_support` 是否打开；手动支撑类型下只生成强制支撑，不会生成自动支撑。
- **支撑画在修改器上没有反应**：绘制只对模型零件生效，修改器不参与。
- **勾了 `On overhangs only` 后画不上**：笔刷被限制在亮显的悬垂面上；关掉这个选项，或调整 `Highlight overhang areas` 的角度。
- **接缝画在顶面没有效果**：接缝落在外壁层起点，顶面和底面不是有效区域；换到侧壁再画。
- **勾了 `Vertical` 后笔刷不跟手**：这是限制竖直方向移动的功能；取消勾选即可自由绘制。
- **毛面用右键擦不掉**：毛面没有 `Block` 选项，右键不是擦除操作；擦除要用 `Shift+左键`，或点 `Erase all painting`。
- **打开的全局 `Fuzzy Skin` 让整个外表面都毛了**：毛面绘制只控制局部范围；全局模式仍会作用于整件。需要局部效果时把全局 `fuzzy_skin` 设为 `None`。
- **毛面和尺寸补偿冲突**：切片提示 XY 尺寸补偿不生效时，二者只能保留一个；按零件精度要求取舍。

## 相关页面

- [Prepare 工具栏](prepare_basic.md)
- [对象操作](prepare_object_manipulation.md)
- [切割工具](prepare_cutting_tool.md)
- [Mesh Boolean](prepare_mesh_boolean.md)
- [支撑开关](../settings/process/support/enable_support.md)
- [支撑类型](../settings/process/support/support_type.md)
- [支撑角度阈值](../settings/process/support/support_threshold_angle.md)
- [接缝位置](../settings/process/quality/seam_position.md)
- [Fuzzy Skin](../settings/process/others/fuzzy_skin.md)
- [毛面厚度](../settings/process/others/fuzzy_skin_thickness.md)
- [毛面点距](../settings/process/others/fuzzy_skin_point_distance.md)
- [XY 轮廓补偿](../settings/process/quality/xy_contour_compensation.md)
- [XY 孔补偿](../settings/process/quality/xy_hole_compensation.md)
