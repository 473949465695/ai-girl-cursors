# Gemini娘鼠标光标套装（Windows）

一套完整 17 个指针状态的 Q 版二次元赛璐璐「Gemini娘」Windows 鼠标光标，角色设定来自 `06_Gemini娘`，构图灵感致敬 [WUCEYWE/naiwa-cursors](https://github.com/WUCEYWE/naiwa-cursors/)。

![17 状态总览](./总览.png)

## 特点

- 17 个 `.cur` 与 Windows 10 / 11「鼠标属性 → 指针」全部 17 个系统指针角色一一对应
- 每个 `.cur` 内嵌 32 / 48 / 64 / 128 / 256 五档 32bpp 透明图像（含 AND 掩码），热点按档位等比缩放并逐一校准
- 全部 17 个 `.cur` 已通过 Windows `LoadImageW` 跨全部 5 档尺寸实际加载验证
- 附带 1024px 透明底母版、热点清单与一键重新打包脚本，改热点或换图后执行 `python scripts/build_cursors.py --skip-keying` 即可重导出

## 安装方式（二选一）

### 方式 A：双击脚本一键安装（推荐，免管理员权限）

1. 双击 `双击安装.bat`
2. 脚本会自动将 17 个光标复制到 `%LOCALAPPDATA%\Microsoft\Windows\Cursors\GeminiChanCursors`，注册方案 `GeminiChanCursors` 并立即刷新生效

### 方式 B：INF 右键安装

1. 右键点击 `右键安装.inf` → 选择「安装」（Win11 若未直接看到，点「显示更多选项 → 安装」）
2. 打开「鼠标属性 → 指针 → 方案」，选择 `GeminiChanCursors` 并点应用

### 恢复默认

打开「控制面板 → 鼠标 → 指针 → 方案」，切换回「Windows 默认」即可。

## 文件说明

| 路径 | 说明 |
| --- | --- |
| `*.cur` | 17 个可安装的多分辨率 `.cur` 光标 |
| `cursor_assets/masters/*.png` | 1024px 透明底设计母版 |
| `raw_generated/*.png` | 原始绿幕生成稿（方便二次调整） |
| `scripts/build_cursors.py` | 抠图、热点校准、`.cur` 打包与验证脚本 |
| `manifest.json` | 主题规格、17 状态命名与精确热点表 |
| `状态映射表.csv` | 逐状态对照表（UTF-8 BOM，Excel 可直接打开） |
| `总览.png` | 17 状态视觉总览（红色十字为热点校准点） |
| `双击安装.bat` / `install-cursors.ps1` | 一键安装脚本 |
| `右键安装.inf` | 右键安装方案注册文件 |
