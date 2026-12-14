# 管理统计学 · 复习笔记

《管理统计学》各章核心考点整理，单文件站点，与「概率论与数理统计」笔记同一套结构与视觉。

在线地址：<https://rainyland.github.io/management-statistics-notes/>

## 章节地址（改地址栏即可切换）

每章都有独立 hash 地址，直接在地址栏把 `#ch1` 换成 `#ch2`、`#ch3` … 就能跳转，刷新、分享都不丢章节。

| 章节 | 地址 | 独立页 |
| --- | --- | --- |
| 第一章 导论 | [`#ch1`](https://rainyland.github.io/management-statistics-notes/#ch1) | [第一章-导论-知识点.html](chapters/第一章-导论-知识点.html) |

顶部胶囊导航点一下就切章；两章以上时右上角出现「🎲 随机一章」。

## 文件结构

```
index.html                        全部章节合并页（唯一内容源，hash 路由）
chapters/第一章-导论-知识点.html    第一章独立页（由脚本生成）
tools/build_chapters.py           从 index.html 抽章节生成独立页
```

## 加新章节

1. 在 `index.html` 里复制一个 `<div class="view" id="view-ch2">…</div>` 区块，写本章内容。
2. 同文件底部 `CHAPTERS` 数组加一行 `{id:'ch2', label:'第二章 …'}`。
3. `tools/build_chapters.py` 的 `CHAPTERS` 里补一条（文件名、标题、上/下一章）。
4. `python tools/build_chapters.py` 生成独立页，提交推送即可。

> 本地打开 `index.html` 也能用，hash 路由不依赖服务器。

## 校对备注

第一章内容按讲义与课堂练习原样收录。三处待定：

- 「变量」一栏写作“具有不同标志表现的标志”，严格定义多为“可变的数量标志”，判断题按老师口径确认。
- 定距（间隔）水准特征建议补「零点任意／无绝对零点」，这是与定比的分界。
- 指标一般只用于总体，样本对应概念叫「统计量」。
