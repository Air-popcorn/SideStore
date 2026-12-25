#!/usr/bin/env python3
"""v2 提取：SwiftUI 字面量 + NSLocalizedString + String(localized:) 全量扫描。

输出：
  1. /root/workspace/projects/4738026/strings_en_v2.json  （键值对象，键=英文原文）
  2. /root/workspace/.tmp/sidestore-src/Localization/zh-Hans.lproj/Localizable.strings（占位）
"""
import json
import os
import re

ROOT = "/root/workspace/.tmp/sidestore-src"
SCAN_DIRS = ["SideStore", "Shared", "AltStore", "AltWidget"]
OUT_JSON = "/root/workspace/projects/4738026/strings_en_v2.json"
OUT_STRINGS = os.path.join(ROOT, "Localization/zh-Hans.lproj/Localizable.strings")

# ① SwiftUI 字面量：函数名( "..."
SWIFTUI_PATTERNS = [
    r'\bText\(\s*"',
    r'\bButton\(\s*"',
    r'\bLabel\(\s*"',
    r'\bnavigationTitle\(\s*"',
    r'\bTextField\(\s*"',
    r'\bSecureField\(\s*"',
    r'\bToggle\(\s*"',
    r'\bSection\(\s*"',
    r'\bconfirmationDialog\(\s*"',
    r'\balert\(\s*"',
    r'\bMenu\(\s*"',
    r'\bPicker\(\s*"',
    r'\bStepper\(\s*"',
    r'\bplaceholder\(\s*"',
    r'\bprompt\(\s*"',
]

# ② NSLocalizedString("..." / ③ String(localized: "...")
NS_PATTERNS = [
    r'\bNSLocalizedString\(\s*"',
    r'\bString\(\s*localized:\s*"',
    r'\bText\(\s*verbatim:\s*"',
]

STR_RE = re.compile(r'((?:[^"\\]|\\.)*)"')

EXCLUDE_RE = re.compile(
    r"^(sf:|symbol:|https?://|/|\w+\.(png|jpg|jpeg|pdf|json|plist|strings|xcassets)$)",
    re.IGNORECASE,
)


def extract_from_file(path, keys):
    with open(path, encoding="utf-8") as f:
        src = f.read()
    for pat in SWIFTUI_PATTERNS + NS_PATTERNS:
        for m in re.finditer(pat, src):
            rest = src[m.end():]
            sm = STR_RE.match(rest)
            if not sm:
                continue
            raw = sm.group(1)
            if not raw.strip():
                continue
            if EXCLUDE_RE.match(raw):
                continue
            keys.add(raw)


def swift_escape(s):
    return s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")


def main():
    all_keys = set()
    file_count = 0
    for d in SCAN_DIRS:
        base = os.path.join(ROOT, d)
        if not os.path.isdir(base):
            continue
        for dirpath, _, files in os.walk(base):
            if "Tests" in dirpath:
                continue
            for name in files:
                if name.endswith(".swift"):
                    file_count += 1
                    extract_from_file(os.path.join(dirpath, name), all_keys)

    keys = sorted(all_keys)
    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump({k: k for k in keys}, f, ensure_ascii=False, indent=1)

    os.makedirs(os.path.dirname(OUT_STRINGS), exist_ok=True)
    with open(OUT_STRINGS, "w", encoding="utf-8") as f:
        f.write("/* SideStore 简体中文本地化（占位：值暂为英文，待翻译） */\n\n")
        for k in keys:
            f.write(f'"{swift_escape(k)}" = "{swift_escape(k)}";\n')

    print(json.dumps({"files_scanned": file_count, "unique_keys": len(keys)},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
