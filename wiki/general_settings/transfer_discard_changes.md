# 切换预设时的转移或丢弃更改

← [Wiki 首页](../home.md)

> [!IMPORTANT]
> **文档状态：草案，尚未经过技术文档评审。**
> 适用软件：Snapmaker Orca 2.4.x。与软件实际行为不一致时，以软件实际行为为准。

改过预设参数但还没有保存，切换预设、切换打印机、新建或打开工程、关闭软件时，Snapmaker Orca 会弹窗提醒。这个弹窗只处理**预设参数的未保存修改**；当前工程的 3mf 文件需要单独保存。

## 目录

- [何时出现](#何时出现)
- [按钮含义](#按钮含义)
- [新建、打开工程与关闭软件](#新建打开工程与关闭软件)
- [避免丢失修改](#避免丢失修改)
- [相关页面](#相关页面)

## 何时出现

| 场景 | 弹窗标题 | 可选操作 |
|---|---|---|
| 切换耗材预设，且当前预设已修改 | `Transfer or discard changes` | `Transfer` / `Discard` / `Save` |
| 切换工艺预设，且当前预设已修改 | `Transfer or discard changes` | `Transfer` / `Discard` / `Save` |
| 切换打印机预设，且当前预设已修改 | `Transfer or discard changes` | `Discard` / `Save`（打印机预设通常不提供 `Transfer`） |
| 新建工程，且预设已修改 | `Creating a new project: Unsaved Changes` | `Transfer` / `Discard` / `Save`（工程已保存时可能没有 `Save`） |
| 打开工程，且预设已修改 | `Load project: Unsaved Changes` | `Discard` / `Save` |
| 关闭软件，且预设已修改 | `Application is closing: Unsaved Changes` | `Discard` / `Save` |

两类情况不提供 `Transfer`：

- **切换打印机预设**：新打印机的机型、喷嘴等硬件条件不同，参数无法可靠地套用。
- **切换到不同类型的耗材**（例如 PLA → ABS）：材料特性差异太大，软件不提供转移。

弹窗中部会按 `Settings` / `Old Value` / `New Value` 列出所有被修改的参数，决定前可以先核对具体改了什么。

## 按钮含义

| 按钮 | 作用 |
|---|---|
| `Transfer` | 把未保存的修改**应用到新选中的预设上**（新建工程场景则是带到新工程），但不会写进预设文件。切换后这些值仍处于未保存状态，下次切换可能再次提醒。 |
| `Discard` | 丢弃全部未保存的预设修改，恢复当前预设已保存的值，然后继续切换、新建、打开或关闭。 |
| `Save` | 把修改保存到当前预设，然后再继续。若当前是系统预设或默认预设，软件会要求另存为新预设名称；用户预设则直接保存。 |

`Discard` 只丢弃预设参数，不会删除模型或排版；模型几何的修改仍可用撤销或保存工程处理。直接关闭弹窗等同于取消：本次切换、新建、打开或关闭不会继续，修改仍然保留。

## 新建、打开工程与关闭软件

这些操作可能连续出现两次提示：

1. **工程保存提示**：当前工程本身有未保存的模型或排版变化时，先询问 `The current project has unsaved changes, save it before continue?`，选择 `Yes` / `No` / `Cancel`。
2. **预设修改提示**：如果预设参数也被修改过，再显示上表中的 `Unsaved Changes` 弹窗。

新建、打开和关闭场景的弹窗带有 `Remember my choice.` 复选框。勾选后软件会记住本次选择，之后不再询问；需要恢复询问时，可在 Preferences 中点击：

- `Clear my choice on the unsaved presets.`：清除预设修改弹窗的记忆。
- `Clear my choice on the unsaved projects.`：清除工程保存提示的记忆。

## 避免丢失修改

- **先保存预设**：使用预设选择框旁的保存按钮（悬停提示 `Save current Printer` / `Save current Filament` / `Save current Process`）。系统预设不能直接覆盖，会要求另存为新预设。
- **换打印机前先保存工艺和耗材**：打印机预设切换不提供 `Transfer`，未保存的工艺/耗材修改只能保存或丢弃。
- **`Ctrl+S` 保存工程不等于保存预设**：保存工程会把当前配置写进 3mf，但不会写进预设库；新建其他工程或切换预设时，这些修改不会自动出现。需要长期复用就保存成用户预设，或导出预设包。
- **拿不准时先看 Old Value / New Value**：确认哪些参数会受影响，再决定 `Transfer`、`Discard` 还是 `Save`。
- **不想要记忆的选择**：按上一节的 Preferences 按钮清除，避免以后直接按记忆执行而跳过确认。

> [!NOTE]
> **弹窗不保存 3mf**
> `Transfer`、`Discard`、`Save` 都不会保存当前工程文件；需要保留模型和排版时，仍要单独执行 `File → Save Project`。

## 相关页面

- [导入与导出](import_export.md)
- [键盘快捷键](keyboard_shortcuts.md)
- [打印配置文件命名与继承规范](../preset/configuration_files.md)
