#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""直连 GitHub Contents API 推送（本机 git push 会被网络重置，故走 REST）。
   用法：python tools/deploy.py [文件1 文件2 ...]   默认推送 index.html 与全部章节页
"""
import base64, json, os, subprocess, sys, urllib.parse

OWNER, REPO, BRANCH = "rainyland", "management-statistics-notes", "main"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def gh(*args):
    p = subprocess.run(["gh"] + list(args), capture_output=True, text=True, encoding="utf-8")
    return p.returncode, (p.stdout or "").strip(), (p.stderr or "").strip()


def remote_sha(path):
    q = urllib.parse.quote(path).replace("%2F", "/")
    code, out, err = gh("api", "repos/%s/%s/contents/%s" % (OWNER, REPO, q), "--jq", ".sha")
    if code == 0 and out:
        return out.splitlines()[0].strip()
    if "Not Found" in err or "404" in err:
        return None
    raise SystemExit("取 sha 失败：%s %s" % (path, err))


def put(path, message):
    local = os.path.join(ROOT, path)
    if not os.path.exists(local):
        print("skip missing", path)
        return
    payload = {
        "message": message,
        "content": base64.b64encode(open(local, "rb").read()).decode(),
        "branch": BRANCH,
    }
    sha = remote_sha(path)
    if sha:
        payload["sha"] = sha
    tmp = os.path.join(ROOT, ".push", "_put.json")
    os.makedirs(os.path.dirname(tmp), exist_ok=True)
    open(tmp, "w", encoding="utf-8").write(json.dumps(payload, ensure_ascii=False))
    q = urllib.parse.quote(path).replace("%2F", "/")
    code, out, err = gh("api", "-X", "PUT",
                        "repos/%s/%s/contents/%s" % (OWNER, REPO, q),
                        "--input", tmp, "--jq", ".commit.sha")
    print(("OK   " if code == 0 else "FAIL ") + path, out or err)


def main():
    files = sys.argv[1:] or ["index.html", "README.md",
                             "chapters/第一章-导论-知识点.html"]
    msg = "更新笔记内容"
    for f in files:
        put(f, msg)


if __name__ == "__main__":
    main()
