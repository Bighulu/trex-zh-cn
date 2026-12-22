# TRex 汉化版（简体中文）

本项目基于 [amebalabs/TRex](https://github.com/amebalabs/TRex) v2.1.0，提供简体中文界面，并通过 GitHub Actions 在 macOS 上构建 `.dmg` 安装包。

## 汉化内容

- 菜单栏全部菜单项（截取、多区域截取、历史记录、设置、退出等）
- 偏好设置：通用、快捷键、自动化、自定义词语、Tesseract、AI、关于
- 新手引导全流程页面与提示
- 截取历史窗口、通知文案与错误提示
- Info.plist 中的系统权限说明与服务菜单名称

翻译资源位于 `localization/zh-Hans.lproj/`，共 127 条。`scripts/patch_source.py` 负责把少数直接使用 `String` 的菜单标题改为可本地化的 `NSLocalizedString`。

## 下载

- 安装包单独放在分发仓库：[Bighulu/trex-zh-cn-dmg](https://github.com/Bighulu/trex-zh-cn-dmg/releases)
- SHA-256：`1f9a71e2686664e56584c219c4dddeaffaea981ce7cd63ca12a1aae6b7e4631a`

## 构建

工作流 `.github/workflows/build-dmg.yml` 会：

1. 拉取上游 v2.1.0 源码并应用汉化补丁
2. 使用 Xcode 26.0.1 构建通用版（arm64 + x86_64）`TRex.app`
3. 注入中文资源（保持整体未签名，避免嵌套框架签名不一致）
4. 用 `hdiutil` 生成 `TRex-2.1.0-zh-CN.dmg`

## 安装

1. 打开 `TRex-2.1.0-zh-CN.dmg`
2. 将 `TRex.app` 拖入“应用程序”
3. 首次打开时，如 macOS 提示“无法验证开发者”，请右键点击应用选择“打开”；或在终端执行：

```bash
xattr -dr com.apple.quarantine /Applications/TRex.app
```

> 说明：汉化版未签名、未经过 Apple 公证，因此会触发 Gatekeeper 提示。这是预期行为。

## 已知限制

- 上游软件本身的品牌名（TRex、OpenAI、Tesseract 等）保留原文
- 系统框架提供的标准按钮与对话框文案可能仍为系统语言
- 需要 macOS 14.0 或更高版本

## 许可

上游 TRex 遵循其仓库中的 LICENSE。本仓库仅包含汉化资源与构建脚本。
