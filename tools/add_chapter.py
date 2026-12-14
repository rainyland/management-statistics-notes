#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把一章 HTML（整页）并入 index.html。
   用法：python tools/add_chapter.py <源文件> <ch2> "<第二章 数据搜集与整理>"
   只改 index.html；章节独立页由 build_chapters.py 生成。
"""
import io, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDX = os.path.join(ROOT, "index.html")
MARK = "<!-- chapters:end -->"


def body_of(html):
    m = re.search(r"<body[^>]*>(.*?)</body>", html, re.S | re.I)
    if not m:
        raise SystemExit("源文件里没找到 <body>")
    return m.group(1).strip()


def main():
    if len(sys.argv) < 4:
        raise SystemExit(__doc__)
    src, cid, label = sys.argv[1], sys.argv[2], sys.argv[3]
    if not re.fullmatch(r"ch\d+", cid):
        raise SystemExit("章节 id 需形如 ch2")

    idx = io.open(IDX, encoding="utf-8").read()
    if 'id="view-%s"' % cid in idx:
        raise SystemExit("%s 已存在，先手动删除旧章节块" % cid)

    body = body_of(io.open(src, encoding="utf-8").read())
    # 正文里裸写的 < 会破坏结构，提前拦下
    bad = re.findall(r"<(?!/?(?:div|h[1-6]|p|ul|ol|li|table|tbody|thead|tr|td|th|span|b|strong|br|em|small|code)\b)[^>]{0,12}", body)
    if bad:
        print("警告：正文含裸小于号", bad[:5])

    block = ("  <!-- ================= %s ================= -->\n"
             "  <div class=\"view\" id=\"view-%s\">\n"
             "  <div class=\"dsp\">\n%s\n  </div>\n  </div>\n\n" % (label, cid, body))
    idx = idx.replace("  " + MARK, block + "  " + MARK)

    entry = ",\n  {id:'%s', label:'%s'}" % (cid, label)
    idx, n = re.subn(r"(\n\s*\{id:'ch\d+', label:'[^']*'\})(\n\];)", r"\1" + entry + r"\2", idx, count=1)
    if n == 0:
        raise SystemExit("没找到 CHAPTERS 数组结尾，请检查 index.html")

    io.open(IDX, "w", encoding="utf-8", newline="\n").write(idx)
    print("已并入", cid, label, "| div:", len(re.findall(r"<div\b", idx)), len(re.findall(r"</div>", idx)))


if __name__ == "__main__":
    main()
