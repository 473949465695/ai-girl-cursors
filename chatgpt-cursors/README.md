# ChatGPT娘鼠标光标套装（Windows）

一套完整 17 个指针状态的原比例日系立绘「ChatGPT娘」Windows 鼠标光标（独立方案 `ChatGPTChanCursors`，与 `GeminiChanCursors` 分开存放、可在 Windows 鼠标属性中并存切换），构图灵感致敬 [WUCEYWE/naiwa-cursors](https://github.com/WUCEYWE/naiwa-cursors/)。

![17 状态总览](./总览.png)

## 特点

- 17 个 `.cur` 与 Windows 10 / 11 全部 17 个系统指针角色一一对应
- 每个 `.cur` 内嵌 32 / 48 / 64 / 128 / 256 五档 32bpp 透明图像（含 AND 掩码），放大到大号指针依然清晰锐利
- 全部 17 个 `.cur` 已通过 Windows `LoadImageW` 跨全部 5 档尺寸实机加载验证
- 可直接拖入配套 [Windows 光标测试器](https://github.com/473949465695/windows-cursor-tester) 实时试用全部 17 个状态

## 安装方式（二选一）

### 方式 A：双击脚本一键安装（推荐）

1. 双击 `双击安装.bat`
2. 脚本会自动将 17 个光标复制到 `%LOCALAPPDATA%\Microsoft\Windows\Cursors\ChatGPTChanCursors`，注册方案 `ChatGPTChanCursors` 并立即刷新生效

### 方式 B：INF 右键安装

1. 右键点击 `右键安装.inf` → 选择「安装」（Win11 需先点「显示更多选项 → 安装」）
2. 打开「鼠标属性 → 指针 → 方案」，选择 `ChatGPTChanCursors` 并点应用
