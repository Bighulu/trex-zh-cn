#!/usr/bin/env python3
"""Generate Simplified Chinese .strings resources for TRex."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "localization" / "zh-Hans.lproj"
OUT.mkdir(parents=True, exist_ok=True)

TRANSLATIONS = {
    "Launch at login": "登录时启动",
    "Capture": "截取文字",
    "Capture Multi-Region": "多区域截取",
    "Capture & Run Automation": "截取并运行自动化",
    "Capture from Clipboard": "从剪贴板识别",
    "Ignore Line Breaks": "忽略换行",
    "Table Detection": "表格检测",
    "Enable Table Detection": "启用表格检测",
    "History": "历史记录",
    "Start Watch Mode": "开始监视模式",
    "Settings...": "设置…",
    "Quit": "退出",
    "About TRex": "关于 TRex",
    "History is disabled": "历史记录已停用",
    "No captures yet": "暂无截取记录",
    "Show All...": "显示全部…",
    "Copy to Clipboard": "复制到剪贴板",
    "Delete": "删除",
    "Captured": "已截取",
    "Engine": "引擎",
    "Confidence": "置信度",
    "Languages": "语言",
    "This will permanently delete all capture history entries and thumbnails.": "此操作将永久删除所有截取历史记录和缩略图。",
    "Select a capture to view details": "选择一条记录以查看详情",
    "Cancel": "取消",
    "Clear All": "全部清除",
    "Enable or disable capture history recording": "启用或关闭截取历史记录",
    "Current entries / maximum entries": "当前记录数 / 最大记录数",
    "Adjust maximum number of history entries": "调整历史记录的最大条数",
    "Clear all history entries and thumbnails": "清除所有历史记录和缩略图",
    "Back": "返回",
    "Copyright ©2026 Ameba Labs. All rights reserved.": "版权所有 ©2026 Ameba Labs。保留所有权利。",
    "Show Onboarding": "重新显示新手引导",
    "Visit our Website": "访问官方网站",
    "Contact Us": "联系我们",
    "Trigger URL Scheme:": "触发 URL 方案：",
    "Open URLs": "打开链接",
    " Add custom words separated by comma": " 添加自定义词语，以逗号分隔",
    "You can improve text recognition by providing a list of words that are special to your text.": "提供专属词汇列表可以提升文字识别准确度。",
    "OCR Engine:": "OCR 引擎：",
    r"You can reopen settings by launching TRex again, or by running \"open trex://showPreferences\" in Terminal.": "再次启动 TRex，或在终端中运行 \"open trex://showPreferences\"，即可重新打开设置。",
    "Recognition Language": "识别语言",
    "More languages are available in the Tesseract menu": "更多语言可在 Tesseract 菜单中使用",
    "Language Settings": "语言设置",
    "Language configuration is available in the Tesseract settings tab": "语言配置位于 Tesseract 设置标签页",
    "Command Line Tool": "命令行工具",
    "Updates": "更新",
    "TRex CLI installed": "TRex 命令行工具已安装",
    "Hide Icon": "隐藏图标",
    "Check for Updates": "检查更新",
    "Install TRex CLI": "安装 TRex 命令行工具",
    "Startup": "启动",
    "Sounds": "声音",
    "Notifications": "通知",
    "Menu Bar": "菜单栏",
    "Fallback to built-in OCR": "回退到内置 OCR",
    "Use Apple Vision if LLM fails or times out": "大模型失败或超时时使用 Apple Vision",
    "Use {text} as placeholder for captured text": "使用 {text} 作为截取文字的占位符",
    "Custom": "自定义",
    "On-device Apple Foundation Models (requires macOS 26+)": "设备端 Apple 基础模型（需要 macOS 26 或更高版本）",
    "Stored in your keychain. Each provider keeps its own key and model.": "密钥保存在钥匙串中，各服务商分别保存自己的密钥和模型。",
    "OpenAI-compatible endpoint (Ollama, LM Studio, etc.)": "兼容 OpenAI 的接口地址（Ollama、LM Studio 等）",
    "API key can also be set via environment variable": "也可以通过环境变量设置 API 密钥",
    "LLM OCR Engine": "大模型 OCR 引擎",
    "Use a language model for text recognition instead of built-in OCR": "使用语言模型代替内置 OCR 进行文字识别",
    "Prompt": "提示词",
    "Post-Processing": "后处理",
    "Refine OCR output using a language model": "使用语言模型优化 OCR 输出",
    "Provider": "服务商",
    "API Key": "API 密钥",
    "Endpoint": "接口地址",
    "Model": "模型",
    "General": "通用",
    "Shortcuts": "快捷键",
    "Automation": "自动化",
    "Custom Words": "自定义词语",
    "About": "关于",
    "Capture ➜ Clipboard": "截取 ➜ 剪贴板",
    "From Screen:": "从屏幕：",
    "From Clipboard:": "从剪贴板：",
    "To Clipboard:": "输出到剪贴板：",
    "Run Automation:": "运行自动化：",
    "Capture ➜ Automation": "截取 ➜ 自动化",
    "Quick Action": "快速操作",
    "Trigger with ⌥+click on menu bar icon": "按住 ⌥ 点击菜单栏图标即可触发",
    "Use Tesseract as the OCR engine. With at least one language configured it handles every capture, not just languages Apple Vision lacks — unless LLM OCR is on, which takes precedence.": "使用 Tesseract 作为 OCR 引擎。至少配置一种语言后，它将处理所有截取内容，而不仅是 Apple Vision 不支持的语言——除非已开启优先的大模型 OCR。",
    "Download": "下载",
    "Delete language": "删除语言",
    "Smart Text Recognition": "智能文字识别",
    "Extract text from any part of your screen with AI-powered accuracy": "借助 AI 精度，从屏幕任意位置提取文字",
    "QR & Barcode Scanner": "二维码与条形码扫描",
    "Instantly decode QR codes and barcodes directly from your display": "直接从屏幕上即时解码二维码和条形码",
    "Multi-Language Support": "多语言支持",
    "Recognize text in 100+ languages with automatic detection": "支持 100 多种语言，并可自动检测",
    "Lightning Fast": "极速响应",
    "Native performance with instant results and zero lag": "原生性能，结果即时呈现，毫无延迟",
    "Quick Setup": "快速设置",
    "See TRex in Action": "看看 TRex 的实际效果",
    "Watch how easy it is to capture text from anywhere on your screen": "看看从屏幕任意位置截取文字有多简单",
    "Step 1: Select area": "第 1 步：选择区域",
    r"Use your keyboard shortcut to\nselect the text area": "使用键盘快捷键\n选择文字区域",
    "Step 2: Text captured!": "第 2 步：文字已截取！",
    r"Text is instantly copied\nto your clipboard": "文字会立即复制\n到剪贴板",
    "Welcome to": "欢迎使用",
    "Your intelligent OCR companion": "你的智能 OCR 助手",
    "Powerful Features": "强大功能",
    "Additional languages are available in the app settings after setup": "完成设置后，可在应用设置中添加更多语言",
    "Open System Settings": "打开系统设置",
    "Grant permission to TRex in Privacy & Security settings": "请在“隐私与安全性”设置中授予 TRex 权限",
    "Keyboard Shortcuts": "键盘快捷键",
    "Preferences": "偏好设置",
    "Capture from Screen": "从屏幕截取",
    "Start at Login": "登录时启动",
    "Capture Sound": "截取提示音",
    "Show Notifications": "显示通知",
    r"Fix the spelling errors in this text. Return only the corrected text:\n{text}": "修正这段文字中的拼写错误，只返回修正后的文本：\n{text}",
    "  Read the vertical Japanese text.  ": "  请读取竖排日文文本。  ",
    "Clean: {text}": "清理：{text}",
    "Capture failed": "截取失败",
    "Start": "开始",
    "Re-select": "重新选择",
    "Stop": "停止",
    "Download Failed": "下载失败",
    "Delete Failed": "删除失败",
    "Choose an image": "选择图片",
    "Capture History": "截取历史",
    "Welcome to TRex": "欢迎使用 TRex",
}


def escape_value(value: str) -> str:
    return (
        value.replace("\\", "\\\\")
        .replace('"', '\\"')
        .replace("\n", "\\n")
        .replace("\r", "")
        .replace("\t", "\\t")
    )


lines = ["/* Simplified Chinese localization for TRex */", ""]
for key, value in TRANSLATIONS.items():
    lines.append(f'"{key}" = "{escape_value(value)}";')
(OUT / "Localizable.strings").write_text("\n".join(lines) + "\n", encoding="utf-8")

plist = [
    "/* Info.plist localization for TRex */",
    '"NSAppleEventsUsageDescription" = "请允许 TRex 通过 AppleScript 访问“快捷指令”；";',
    '"NSHumanReadableCopyright" = "版权所有 ©2026 Ameba Labs。保留所有权利。";',
    '"Extract Text with TRex " = "使用 TRex 提取文字 ";',
    "",
]
(OUT / "InfoPlist.strings").write_text("\n".join(plist), encoding="utf-8")

print(f"Wrote {len(TRANSLATIONS)} translated entries to {OUT}")
