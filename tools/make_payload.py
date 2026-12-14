#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 index.html 抽出各章视图，生成 chapters/ 下可独立打开的章节页。
   用法：python tools/build_chapters.py
   输出与 index.html 同源，改章节只改 index.html 一处。
"""
import io, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDX = os.path.join(ROOT, "index.html")

# 章节清单：id / 文件名 / 标题 / 上一章 / 下一章
CHAPTERS = [
    ("ch1", "第一章-导论-知识点.html", "第一章 导论 · 管理统计学", None, None),
]

TAG = re.compile(r"<div\b|</div>")


def find_view(html, vid):
    """返回 id=view-XX 容器内部的 HTML（不含容器自身的开闭标签）。"""
    start = html.index('id="view-%s"' % vid)
    start = html.rindex("<div", 0, start)
    inner_start = html.index(">", start) + 1
    depth = 0
    for m in TAG.finditer(html, start):
        depth += 1 if m.group(0) != "</div>" else -1
        if depth == 0:
            return html[inner_start:m.start()].strip()
    raise ValueError("unbalanced div for " + vid)


def ch_css(html, vid):
    """取出 #view-chXX .dsp 开头的规则，去掉前缀，作用到 .dsp 容器上。"""
    style = re.search(r"<style>(.*?)</style>", html, re.S).group(1)
    rules = []
    for block in re.findall(r"([^{}]+)\{([^{}]*)\}", style):
        sel, body = block[0].strip(), block[1].strip()
        if "#view-%s" % vid not in sel:
            continue
        sels = [s.strip().replace("#view-%s .dsp" % vid, ".dsp").replace("#view-%s" % vid, ".dsp")
                for s in sel.split(",")]
        rules.append("%s{%s}" % (",".join(sels), body))
    return "\n".join(rules)


def main():
    html = io.open(IDX, encoding="utf-8").read()
    outdir = os.path.join(ROOT, "chapters")
    os.makedirs(outdir, exist_ok=True)

    for cid, fname, title, prev, nxt in CHAPTERS:
        inner = find_view(html, cid)
        body = inner
        css = ch_css(html, cid)
        pager = ""
        if prev:
            pager += '<a href="%s">← %s</a>' % (prev[0], prev[1])
        if nxt:
            pager += '<a href="%s">%s →</a>' % (nxt[0], nxt[1])
        page = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<style>
*{{box-sizing:border-box}}
body{{margin:0;background:#f3f5f7;color:#263445;font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",sans-serif;line-height:1.85}}
.wrap{{max-width:900px;margin:0 auto;background:#fff;box-shadow:0 8px 34px rgba(28,49,67,.08);min-height:100vh}}
.top{{padding:18px 40px;border-bottom:1px solid #dce5eb;font-size:13px}}
.top a{{color:#315f88;text-decoration:none}}
.top a:hover{{text-decoration:underline}}
{css}
.dsp{{padding:6px 40px 30px}}
.pager{{display:flex;justify-content:space-between;gap:12px;padding:0 40px 36px;font-size:13px}}
.pager a{{color:#315f88;text-decoration:none;border:1px solid #dce5eb;border-radius:8px;padding:7px 14px}}
.pager a:hover{{background:#edf4f8}}
@media(max-width:760px){{.top{{padding:14px 18px}}.dsp{{padding:0 16px 24px}}.pager{{padding:0 16px 28px}}}}
</style>
</head>
<body>
<div class="wrap">
  <div class="top"><a href="../index.html#{cid}">← 管理统计学总目录</a></div>
{body}
  <div class="pager">{pager or '<span></span>'}</div>
</div>
</body>
</html>
"""
        path = os.path.join(outdir, fname)
        io.open(path, "w", encoding="utf-8", newline="\n").write(page)
        print("written", path, len(page))


if __name__ == "__main__":
    main()
