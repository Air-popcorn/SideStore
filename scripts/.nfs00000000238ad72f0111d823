#!/usr/bin/env python3
"""v2 storyboard 汉化：对 iOS storyboard 中的可见文案做精确替换（跳过 tvOS）。"""
import os

ROOT = "/root/workspace/.tmp/sidestore-src"

# 精确替换表：原文（XML 属性值）-> 中文
MAP = {
    # Main.storyboard 标签栏与通用
    "My Apps": "我的应用",
    "News": "资讯",
    "Browse": "浏览",
    "Settings": "设置",
    "No Updates Available": "暂无可用更新",
    "View App IDs": "查看 App ID",
    "Permissions": "权限",
    "What's New": "新功能",
    "FREE": "免费",
    # Sources
    "Sources": "来源",
    "Add Source": "添加来源",
    "All Apps": "全部应用",
    "All News": "全部资讯",
    # Authentication / Onboarding
    "APPLE ID": "Apple ID",
    "PASSWORD": "密码",
    "Apps Refresh Automatically": "应用自动刷新",
    "Browse and download apps directly from SideStore.": "直接在 SideStore 里浏览和下载应用。",
    "Connect to Wi-Fi and VPN": "连接 Wi-Fi 和 VPN",
    "Download Apps": "下载应用",
    "Enable LocalDevVPN and use Sidestore on the go.": "开启 LocalDevVPN，随时随地使用 SideStore。",
    "Launch SideStore": "启动 SideStore",
    "Leave SideStore running in the background on your idevice.": "让 SideStore 在设备后台保持运行。",
    "Sign in with your Apple ID to get started.": "登录你的 Apple ID 即可开始。",
    "Team 1": "团队 1",
    "Welcome to SideStore.": "欢迎来到 SideStore。",
    "Why do we need this?": "为什么需要这个？",
    "Close": "关闭",
    "Got it": "知道了",
    "How it works": "工作原理",
    "Resign Later": "稍后重签",
    "Resign Now": "立即重签",
    "Resign SideStore": "重签 SideStore",
    "Select a Team": "选择团队",
    "Sign in": "登录",
    # Settings
    "Allow Siri To Refresh Apps…": "允许 Siri 刷新应用…",
    "Anisette Servers": "Anisette 服务器",
    "Background Refresh": "后台刷新",
    "Backup & Restore": "备份与恢复",
    "Beta Updates Track": "Beta 更新通道",
    "Certificate Management": "证书管理",
    "Change App Icon": "更换应用图标",
    "Clear Data Cache…": "清除数据缓存…",
    "Connection Config": "连接配置",
    "Could not connect to SideStore.": "无法连接到 SideStore。",
    "Date": "日期",
    "Developer Options": "开发者选项",
    "Developer Portal Services": "开发者门户服务",
    "Disable App Limit": "停用应用限额",
    "Disable Idle Timeout": "禁用闲置超时",
    "Email": "邮箱",
    "Enable Beta Updates": "启用 Beta 更新",
    "Error Code": "错误代码",
    "Error Description": "错误描述",
    "Experimental Features": "实验性功能",
    "Follow SideStore for updates": "关注 SideStore 获取更新",
    "Health Check": "健康检查",
    "Licenses": "许可证",
    "Name": "名称",
    "Network Discovery (mDNS)": "网络发现 (mDNS)",
    "Pairing File Management": "配对文件管理",
    "Profiles Management": "描述文件管理",
    "Send Feedback": "发送反馈",
    "Storage Explorer": "存储管理器",
    "Success": "成功",
    "Support the team": "支持团队",
    "Type": "类型",
    "User Customizations": "用户自定义",
    "View Error Log": "查看错误日志",
    "View Refresh Attempts": "查看刷新记录",
    "Error Log": "错误日志",
    "Refresh Attempts": "刷新记录",
    "Software Licenses": "软件许可证",
    "Support us": "支持我们",
    "Sign in with Apple ID": "登录 Apple ID",
}

FILES = [
    "AltStore/iOS/Main.storyboard",
    "AltStore/Sources/Sources.storyboard",
    "AltStore/Authentication/Authentication.storyboard",
    "AltStore/Settings/Settings.storyboard",
]

def xml_escape(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

total = 0
for rel in FILES:
    path = os.path.join(ROOT, rel)
    with open(path, encoding="utf-8") as f:
        src = f.read()
    n = 0
    for en, zh in MAP.items():
        for attr in ("text", "title", "placeholder"):
            old = f'{attr}="{xml_escape(en)}"'
            new = f'{attr}="{xml_escape(zh)}"'
            if old in src:
                cnt = src.count(old)
                src = src.replace(old, new)
                n += cnt
    with open(path, "w", encoding="utf-8") as f:
        f.write(src)
    print(f"{rel}: {n} replacements")
    total += n
print(f"TOTAL: {total}")
