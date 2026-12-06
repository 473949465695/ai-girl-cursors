# AI 娘 Windows 鼠标光标套装合集（Gemini 娘 & ChatGPT 娘）

收录两套完整 17 状态 Windows 10 / 11 鼠标光标主题：**Gemini 娘（Q版赛璐璐）** 与 **ChatGPT 娘（原比例日系立绘）**，构图灵感致敬 [WUCEYWE/naiwa-cursors](https://github.com/WUCEYWE/naiwa-cursors/)。

> 想在安装前先高清零闪烁试滑全部 17 个光标状态？可搭配使用配套工具：[windows-cursor-tester](https://github.com/473949465695/windows-cursor-tester)

---

## 套装一览

### 1. Gemini 娘鼠标光标套装（`gemini-cursors/`）
- 风格：Q 版二次元赛璐璐（异色瞳、蓝紫粉渐变猫耳大尾巴、星空短裙）
- 方案名：`GeminiChanCursors`

![Gemini娘 17状态总览](./gemini-cursors/总览.png)

### 2. ChatGPT 娘鼠标光标套装（`chatgpt-cursors/`）
- 风格：原比例日系清透立绘（薄荷白短双马尾、绿白 OpenAI 发饰、绿针织开衫与水手百褶裙）
- 方案名：`ChatGPTChanCursors`

![ChatGPT娘 17状态总览](./chatgpt-cursors/总览.png)

---

## 共同特点

- **全 17 个 Windows 系统指针角色一一对应**（正常选择、文本选择、链接选择、后台运行、四向调整、移动、帮助、不可用、忙碌、候选向上、精确十字、手写、位置、个人）
- **五档高清透明分辨率内嵌**：每个 `.cur` 内嵌 `32 / 48 / 64 / 128 / 256` 五档 32bpp 透明位图与 AND 掩码，Windows 辅助功能调到大号指针依然清晰锐利
- **实机验证通过**：两套共 34 个 `.cur` 均已通过 Windows `LoadImageW` 跨全五档尺寸实机加载验证
- **安全并存安装脚本**：安装方案互相独立，不会覆盖或清空你系统中已有的其他鼠标指针方案
- **二次创作友好**：完整保留 1024px 透明底母版、`manifest.json` 热点表与 `scripts/build_cursors.py` 重打包脚本

---

## 安装方式（任选其一）

前往右侧 **[Releases](https://github.com/473949465695/ai-girl-cursors/releases)** 下载对应压缩包并解压（或直接克隆本仓库），进入 `gemini-cursors` 或 `chatgpt-cursors` 目录：

### 方式 A：双击一键安装（推荐，免管理员权限）
1. 双击 **`双击安装.bat`**
2. 脚本会将光标复制到 `%LOCALAPPDATA%\Microsoft\Windows\Cursors\<方案名>`，安全注册方案并立即刷新生效，无需重启

### 方式 B：INF 右键安装
1. 右键 **`右键安装.inf`** → 选择「安装」（Win11 请先点「显示更多选项 → 安装」）
2. 打开「控制面板 → 鼠标 → 指针 → 方案」，选择对应方案并点确定

### 调整指针大小（推荐调大更清晰）
按 `Win + R` 输入 `ms-settings:easeofaccess-mousepointer` 回车，拖动「大小」滑块即可实时缩放；如需恢复系统默认，在鼠标属性方案下拉框切回「Windows 默认」即可。

---

## 修改热点与重新打包

如需微调某个指针的热点位置，只需编辑对应目录下的 `manifest.json` 中的 `hotspot_256`，再执行：

```bash
pip install pillow numpy opencv-python
python scripts/build_cursors.py --skip-keying
```
