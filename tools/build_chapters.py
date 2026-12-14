#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 index.html 抽出各章视图，生成 chapters/ 下可独立打开的章节页。
   用法：python tools/build_chapters.py
   章节清单从 index.html 的 CHAPTERS 数组读取，这里不再维护第二份。
"""
import io, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDX = os.path.join(ROOT, "index.html")
OUTDIR = os.path.join(ROOT, "chapters")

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
    """取出本章命中或全章共用的样式，去掉作用域前缀。"""
    style = re.search(r"<style>(.*?)</style>", html, re.S).group(1)
    rules = []
    for sel, body in re.findall(r"([^{}]+)\{([^{}]*)\}", style):
        sel, body = sel.strip(), body.strip()
        if ".view .dsp" not in sel and "#view-%s" % vid not in sel:
            continue
        sels = [s.strip().replace(".view .dsp", ".dsp").replace("#view-%s .dsp" % vid, ".dsp")
                .replace("#view-%s" % vid, ".dsp") for s in sel.split(",")]
        rules.append("%s{%s}" % (",".join(sels), body))
    return "\n".join(rules)


def chapter_list(html):
    return re.findall(r"\{id:'(ch\d+)',\s*label:'([^']+)'\}", html)


def page(title, back_id, css, body, prev, nxt):
    pager = ""
    pager += ('<a href="%s">← %s</a>' % (prev[0], prev[1])) if prev else "<span>已是第一章</span>"
    pager += ('<a href="%s">%s →</a>' % (nxt[0], nxt[1])) if nxt else "<span>后续章节待补</span>"
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} · 管理统计学</title>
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
.pager span{{color:#b7c3cd;border:1px dashed #dce5eb;border-radius:8px;padding:7px 14px}}
@media(max-width:760px){{.top{{padding:14px 18px}}.dsp{{padding:0 16px 24px}}.pager{{padding:0 16px 28px}}}}
</style>
</head>
<body>
<div class="wrap">
  <div class="top"><a href="../index.html#{back_id}">← 管理统计学总目录</a></div>
{body}
  <div class="pager">{pager}</div>
</div>
</body>
</html>
"""


def fname(label):
    return label.replace(" ", "-").replace("/", "-") + "-知识点.html"


def main():
    html = io.open(IDX, encoding="utf-8").read()
    os.makedirs(OUTDIR, exist_ok=True)
    chs = chapter_list(html)
    if not chs:
        raise SystemExit("index.html 里没读到 CHAPTERS")
    for i, (cid, label) in enumerate(chs):
        prev = (fname(chs[i - 1][1]), chs[i - 1][1]) if i > 0 else None
        nxt = (fname(chs[i + 1][1]), chs[i + 1][1]) if i + 1 < len(chs) else None
        text = page(label, cid, ch_css(html, cid), find_view(html, cid), prev, nxt)
        path = os.path.join(OUTDIR, fname(label))
        io.open(path, "w", encoding="utf-8", newline="\n").write(text)
        print("written", os.path.basename(path), len(text))


if __name__ == "__main__":
    main()
