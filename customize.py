#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 README.md / assets/banner.svg 里的 {{占位符}} 一次替换成你的信息。

用法示例：
    python customize.py --name 张三 --username zhangsan --role 全栈开发者

只传你想改的字段；不传的保留默认值。再跑一次 = 覆盖更新。
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TARGETS = [os.path.join(HERE, "README.md"), os.path.join(HERE, "assets", "banner.svg")]

DEFAULTS = {
    "NAME": "你的名字",
    "USERNAME": "YOUR_GITHUB_USERNAME",
    "ROLE": "全栈开发者",
    "BIO": "喜欢把复杂流程做成简单好用的小系统。",
    "TAGLINE": "把重复的活儿交给代码",
    "NOW": "一个把业务流程自动化的内部系统",
    "LEARNING": "AI 应用 / 自动化工作流",
    "TOPICS": "Python · 数据处理 · Web 开发 · 效率工具",
    "CITY": "中国",
    "EMAIL": "your@email.com",
}

# shields.io 的静态徽章文本里，"-" 要写 "--"、"空格" 写 "%20"，否则徽章会断开
def badge_text(s: str) -> str:
    return s.replace("-", "--").replace("_", "__").replace(" ", "%20")


def main(argv=None):
    ap = argparse.ArgumentParser(description="定制 GitHub 个人主页（替换 {{占位符}}）")
    for key, label in [
        ("NAME", "显示名字"),
        ("USERNAME", "GitHub 用户名（仓库名要和它一致）"),
        ("ROLE", "身份/职位，如 全栈开发者"),
        ("BIO", "一句话简介"),
        ("TAGLINE", "口号"),
        ("NOW", "现在在做"),
        ("LEARNING", "在学什么"),
        ("TOPICS", "可以聊的话题"),
        ("CITY", "城市"),
        ("EMAIL", "邮箱"),
    ]:
        ap.add_argument("--" + key.lower(), default=None, help=label)
    args = ap.parse_args(argv)

    vals = dict(DEFAULTS)
    for k in DEFAULTS:
        v = getattr(args, k.lower(), None)
        if v:
            vals[k] = v

    vals["EMAIL_BADGE"] = badge_text(vals["EMAIL"])
    vals["USERNAME_BADGE"] = badge_text(vals["USERNAME"])

    changed = 0
    for path in TARGETS:
        if not os.path.isfile(path):
            print("跳过（不存在）：" + path)
            continue
        with open(path, encoding="utf-8") as f:
            text = f.read()

        def repl(m):
            key = m.group(1)
            return vals.get(key, m.group(0))

        new = re.sub(r"\{\{(\w+)\}\}", repl, text)
        if new != text:
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(new)
            changed += 1
            print("已更新：" + os.path.relpath(path, HERE))

    left = set()
    for path in TARGETS:
        if os.path.isfile(path):
            left |= set(re.findall(r"\{\{(\w+)\}\}", open(path, encoding="utf-8").read()))
    if left:
        print("还有占位符没替换：" + ", ".join(sorted(left)))
    else:
        print("全部占位符已替换完成。共更新 %d 个文件。" % changed)
    return 0


if __name__ == "__main__":
    sys.exit(main())
