#!/usr/bin/env python3
"""Patch TRex source so every user-facing label goes through localization."""
import sys
from pathlib import Path

SOURCE = Path(sys.argv[1]).resolve()

MENU_STRINGS = [
    "Capture",
    "Capture Multi-Region",
    "Capture & Run Automation",
    "Capture from Clipboard",
    "Ignore Line Breaks",
    "Table Detection",
    "Enable Table Detection",
    "History",
    "Start Watch Mode",
    "Settings...",
    "Quit",
    "About TRex",
    "History is disabled",
    "No captures yet",
    "Show All...",
]

EXACT_REPLACEMENTS = {
    "TRex/App/UI/MenuBarItem.swift": [
        ('dialog.title = "Choose an image"',
         'dialog.title = NSLocalizedString("Choose an image", comment: "")'),
    ],
    "TRex/AppDelegate.swift": [
        ('window.title = "Capture History"',
         'window.title = NSLocalizedString("Capture History", comment: "")'),
        ('myWindow.title = "Welcome to TRex"',
         'myWindow.title = NSLocalizedString("Welcome to TRex", comment: "")'),
    ],
    "TRex/App/UI/Settings/TesseractSettingsView.swift": [
        ('alert.messageText = "Download Failed"',
         'alert.messageText = NSLocalizedString("Download Failed", comment: "")'),
        ('alert.messageText = "Delete Failed"',
         'alert.messageText = NSLocalizedString("Delete Failed", comment: "")'),
    ],
}


def patch_file(rel: str, replacements: list[tuple[str, str]]) -> None:
    path = SOURCE / rel
    text = path.read_text(encoding="utf-8")
    for old, new in replacements:
        if old not in text:
            raise SystemExit(f"Expected pattern not found in {rel}: {old}")
        text = text.replace(old, new)
    path.write_text(text, encoding="utf-8")
    print(f"patched {rel}: {len(replacements)} replacements")


menu_path = SOURCE / "TRex/App/UI/MenuBarItem.swift"
menu_text = menu_path.read_text(encoding="utf-8")
menu_replacements = []
for label in MENU_STRINGS:
    old = f'NSMenuItem(title: "{label}"'
    new = f'NSMenuItem(title: NSLocalizedString("{label}", comment: "")'
    if old not in menu_text:
        raise SystemExit(f"Expected menu item not found: {label}")
    menu_replacements.append((old, new))
menu_text = menu_path.read_text(encoding="utf-8")
for old, new in menu_replacements:
    menu_text = menu_text.replace(old, new)
menu_path.write_text(menu_text, encoding="utf-8")
print(f"patched MenuBarItem.swift: {len(menu_replacements)} menu labels")

for rel, replacements in EXACT_REPLACEMENTS.items():
    patch_file(rel, replacements)

print("Source patching complete.")
