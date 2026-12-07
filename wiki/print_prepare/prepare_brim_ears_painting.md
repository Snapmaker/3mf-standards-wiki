# Brim Ears Painting（局部耳朵）

← [Wiki 首页](../home.md)

> [!IMPORTANT]
> **文档状态：草案，尚未经过技术文档评审。**
> 适用软件：Snapmaker Orca 2.4.x。与软件实际行为不一致时，以软件实际行为为准。

Brim Ears 在模型底部的指定位置生成小的“耳朵”状附着面，用来加强局部附着力。它不同于整圈 brim：只在需要的位置加，省材料，也便于拆除。

## 目录

- [适用场景](#适用场景)
- [开始之前](#开始之前)
- [操作步骤](#操作步骤)
- [工具参数](#工具参数)
- [常见问题](#常见问题)

## 适用场景

- 细高件、接触面积小的角落容易翘边
- 只想在几个尖角/窄边加附着，不想整圈 brim
- 整圈 brim 难拆或会影响外观
- 打印板局部附着较弱，需要定点补强

不适合：大面积翘边、首层整体附着不足。这类问题应先处理打印板清洁、温度和首层高度，而不是只加耳朵。

## 开始之前

- 只选中**一个对象**；Brim Ears 不支持多对象同时编辑。
- 把 `brim_type` 设为 `Painted`。如果当前不是这个值，工具面板会提示耳朵不会生效，并提供“Set the brim type of this object to painted”的快捷设置。
- 建议从上往下看模型（顶视图），便于在底面放置耳朵。
- `brim_width` 要大于 0；耳朵的实际尺寸还受 `brim_ears_max_angle` 和 `brim_ears_detection_length` 影响。

## 操作步骤

1. 选中单个对象，打开 `Brim Ears` 工具。
2. 如果提示 brim 类型不对，点击面板中的快捷链接把该对象的 `brim_type` 设为 `Painted`。
3. 在模型底面需要加强的位置**左键点击**添加耳朵；**右键点击**删除耳朵。
4. 用 `Ctrl + 鼠标滚轮` 调整新耳朵的 `Head diameter`。
5. 用 `Alt + 鼠标滚轮` 调整剖切视图位置，检查耳朵与底面的接触。
6. 需要批量放置时，点 `Auto-generate points` 让软件按角度/检测半径自动找位置。
7. 点 `Remove selected points` 删除选中的耳朵，或 `Remove all` 清空。
8. 切片后到 Preview 检查首层：耳朵应贴在模型底部，不应悬空或与模型分离。

## 工具参数

| 参数 | 作用 |
|---|---|
| `Head diameter` | 单个耳朵的头部直径；越大附着越强，也越难拆 |
| `Max angle` | 自动生成时考虑的最大角度，对应 `brim_ears_max_angle` |
| `Detection radius` | 自动生成时在多大范围内寻找需要加强的位置，对应 `brim_ears_detection_length` |
| `Section view` | 剖切高度，用于查看耳朵与模型的接触 |
| `Auto-generate points` | 按当前角度/半径自动放置 |
| `Remove selected points` / `Remove all` | 删除选中/全部耳朵 |

> [!NOTE]
> 耳朵是对象级绘制数据，保存在项目里；复制对象或 Split to Objects 后，绘制可能不会自动跟随，需要检查。

## 常见问题

- **耳朵不生效**：`brim_type` 不是 `Painted`；用工具面板的快捷链接改过来。
- **无法进入工具**：选中了多个对象，或当前视角不是从上往下；改为单选并切到顶视图。
- **耳朵悬空/断裂**：检查剖切视图，耳朵应覆盖模型底面；重新放置或增大 `Head diameter`。
- **耳朵太难拆**：减小 `Head diameter`，或只在关键角落放少量耳朵。
- **自动生成的位置不理想**：调小 `Detection radius` 或 `Max angle`，再手动增删。
- **切片后看不到耳朵**：确认 Preview 显示首层/全部层，并检查 `brim_width` 是否为 0。

## 相关页面

- [绘画工具：支撑、接缝与毛面](prepare_painting_tools.md)
- [对象操作](prepare_object_manipulation.md)
- [Brim 类型](../settings/process/others/brim_type.md)
- [Brim 宽度](../settings/process/others/brim_width.md)
- [Brim ears 最大角度](../settings/process/others/brim_ears_max_angle.md)
- [Brim ears 检测长度](../settings/process/others/brim_ears_detection_length.md)
