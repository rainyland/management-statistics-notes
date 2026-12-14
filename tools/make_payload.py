#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""git push 被网络重置时的兜底：把要提交的文件打成 GitHub Contents API 的 payload。
   用法：python tools/make_payload.py   → 在 .push/ 下生成 *.json
"""
import base64, io, json, os, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, ".push")
FILES = [
    "index.html",
    "README.md",
    "chapters/第一章-导论-知识点.html",
    "tools/build_chapters.py",
]
MSG = "第一章 导论：单文件站点 + hash 章节路由 + 独立章节页"

os.makedirs(OUT, exist_ok=True)
for f in FILES:
    data = open(os.path.join(ROOT, f), "rb").read()
    payload = {
        "message": MSG,
        "content": base64.b64encode(data).decode(),
        "branch": "main",
    }
    name = urllib.parse.quote(f).replace("%2F", "/")
    p = os.path.join(OUT, f.replace("/", "__") + ".json")
    io.open(p, "w", encoding="utf-8").write(json.dumps(payload, ensure_ascii=False))
    print(name, "|", p, "|", len(payload["content"]))
