# 管理统计学 · 复习笔记

《管理统计学》各章核心考点整理，单文件站点，与「概率论与数理统计」笔记同一套结构与视觉。

在线地址：<https://rainyland.github.io/management-statistics-notes/>

## 章节地址（改地址栏即可切换）

每章都有独立 hash 地址，直接在地址栏把 `#ch1` 换成 `#ch2`、`#ch3`、`#ch4`、`#ch5`、`#ch6`、`#ch7`、`#ch8`、`#ch9`、`#ch11` … 就能跳转，刷新、分享都不丢章节。

| 章节 | 地址 | 独立页 |
| --- | --- | --- |
| 第一章 导论 | [`#ch1`](https://rainyland.github.io/management-statistics-notes/#ch1) | [第一章-导论-知识点.html](chapters/第一章-导论-知识点.html) |
| 第二章 数据搜集与整理 | [`#ch2`](https://rainyland.github.io/management-statistics-notes/#ch2) | [第二章-数据搜集与整理-知识点.html](chapters/第二章-数据搜集与整理-知识点.html) |
| 第三章 概括性描述 | [`#ch3`](https://rainyland.github.io/management-statistics-notes/#ch3) | [第三章-概括性描述-知识点.html](chapters/第三章-概括性描述-知识点.html) |
| 第四章 统计推断理论基础 | [`#ch4`](https://rainyland.github.io/management-statistics-notes/#ch4) | [第四章-统计推断理论基础-知识点.html](chapters/第四章-统计推断理论基础-知识点.html) |
| 第五章 参数估计 | [`#ch5`](https://rainyland.github.io/management-statistics-notes/#ch5) | [第五章-参数估计-知识点.html](chapters/第五章-参数估计-知识点.html) |
| 第六章 假设检验 | [`#ch6`](https://rainyland.github.io/management-statistics-notes/#ch6) | [第六章-假设检验-知识点.html](chapters/第六章-假设检验-知识点.html) |
| 第七章 方差分析 | [`#ch7`](https://rainyland.github.io/management-statistics-notes/#ch7) | [第七章-方差分析-知识点.html](chapters/第七章-方差分析-知识点.html) |
| 第八章 相关与回归分析 | [`#ch8`](https://rainyland.github.io/management-statistics-notes/#ch8) | [第八章-相关与回归分析-知识点.html](chapters/第八章-相关与回归分析-知识点.html) |
| 第九章 因子分析 | [`#ch9`](https://rainyland.github.io/management-statistics-notes/#ch9) | [第九章-因子分析-知识点.html](chapters/第九章-因子分析-知识点.html) |
| 第十一章 综合案例——A 企业员工满意度 | [`#ch11`](https://rainyland.github.io/management-statistics-notes/#ch11) | [第十一章-综合案例——A-企业员工满意度-知识点.html](chapters/第十一章-综合案例——A-企业员工满意度-知识点.html) |

顶部胶囊导航点一下就切章；右上角「🎲 随机一章」在两章以上时出现。

## 文件结构

```
index.html                           全部章节合并页（唯一内容源，hash 路由）
chapters/第一章-导论-知识点.html        各章独立页（由脚本生成，勿手改）
chapters/第二章-数据搜集与整理-知识点.html
chapters/第三章-概括性描述-知识点.html
chapters/第四章-统计推断理论基础-知识点.html
chapters/第五章-参数估计-知识点.html
chapters/第六章-假设检验-知识点.html
chapters/第七章-方差分析-知识点.html
chapters/第八章-相关与回归分析-知识点.html
chapters/第九章-因子分析-知识点.html
chapters/第十一章-综合案例——A-企业员工满意度-知识点.html
tools/add_chapter.py                 把一章整页 HTML 并进 index.html
tools/build_chapters.py              从 index.html 抽各章生成独立页
tools/deploy.py                      Contents API 推送（本机 git push 会被重置）
```

## 加新章节

```bash
python tools/add_chapter.py 新章节.html ch12 "第十二章 北京理工大学足球队影响力研究"
python tools/build_chapters.py      # 重新生成全部章节独立页
python tools/deploy.py index.html README.md chapters/第十一章-综合案例——A-企业员工满意度-知识点.html chapters/第十二章-足球队影响力案例-知识点.html
```

`add_chapter.py` 会自动补 `#view-chN` 区块与 `CHAPTERS` 数组；章节导航、上一章/下一章、随机一章都跟着数组走，不需要再改别处。

> 现有章节跳过了第十章（4S 店案例），因为老师划的考试范围是第 3、4、6、7、8、11 章；需要时按上面写法把 `ch10` 插到第九章与第十一章之间即可。

> `build_chapters.py` 会重写全部独立页，但只有「上一章的下一页链接」会变，所以推送时把上一章那页一并带上即可。

> 本地打开 `index.html` 也能用，hash 路由不依赖服务器。

## 校对备注

第一章内容按讲义与课堂练习原样收录。三处待定：

- 「变量」一栏写作“具有不同标志表现的标志”，严格定义多为“可变的数量标志”，判断题按老师口径确认。
- 定距（间隔）水准特征建议补「零点任意／无绝对零点」，这是与定比的分界。
- 指标一般只用于总体，样本对应概念叫「统计量」。
