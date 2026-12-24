#!/usr/bin/env python3
"""提取 SideStore 源码中 SwiftUI 字面量本地化键。

扫描 SideStore/、Shared/、AltStore/ 下的 .swift 文件，
匹配常见 SwiftUI 调用的第一个字符串字面量参数，去重后输出：
  1. /root/workspace/projects/4738026/strings_en.json  （键值对象，键=英文原文）
  2. Localization/zh-Hans.lproj/Localizable.strings    （占位：值暂等于英文原文）
"""
import json
import os
import re

ROOT = "/root/workspace/.tmp/sidestore-src"
SCAN_DIRS = ["SideStore", "Shared", "AltStore"]
OUT_JSON = "/root/workspace/projects/4738026/strings_en.json"
OUT_STRINGS = os.path.join(ROOT, "Localization/zh-Hans.lproj/Localizable.strings")

# 调用模式：函数名( "..."  或  函数名(\n"..."
PATTERNS = [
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

# 匹配字符串内容直到收尾引号（rest 从开引号之后开始），支持 \" 转义
STR_RE = re.compile(r'((?:[^"\\]|\\.)*)"')

# 排除明显的非界面文字（路径、图片名等常见误报）
EXCLUDE_RE = re.compile(
    r"^(sf:|symbol:|https?://|/|\w+\.(png|jpg|jpeg|pdf|json|plist|strings|xcassets)$)",
    re.IGNORECASE,
)


def extract_from_file(path):
    with open(path, encoding="utf-8") as f:
        src = f.read()
    keys = set()
    for pat in PATTERNS:
        for m in re.finditer(pat, src):
            rest = src[m.end():]
            sm = STR_RE.match(rest)
            if not sm:
                continue
            raw = sm.group(1)
            # 还原 Swift 转义为 strings 文件转义
            if not raw.strip():
                continue
            if EXCLUDE_RE.match(raw):
                continue
            # 含插值的字面量保留 \( 形式，翻译阶段统一处理
            keys.add(raw)
    return keys


def swift_escape(s):
    return s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")


def main():
    all_keys = set()
    file_count = 0
    for d in SCAN_DIRS:
        for dirpath, _, files in os.walk(os.path.join(ROOT, d)):
            if "Tests" in dirpath:
                continue
            for name in files:
                if name.endswith(".swift"):
                    file_count += 1
                    all_keys |= extract_from_file(os.path.join(dirpath, name))

    keys = sorted(all_keys)
    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump({k: k for k in keys}, f, ensure_ascii=False, indent=1)

    os.makedirs(os.path.dirname(OUT_STRINGS), exist_ok=True)
    with open(OUT_STRINGS, "w", encoding="utf-8") as f:
        f.write("/* SideStore 简体中文本地化（占位：值暂为英文，待翻译） */\n\n")
        for k in keys:
            f.write(f'"{swift_escape(k)}" = "{swift_escape(k)}";\n')

    print(json.dumps({"files_scanned": file_count, "unique_keys": len(keys),
                      "json_out": OUT_JSON, "strings_out": OUT_STRINGS},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
