# SII OpenNotes

上海创智学院 · 2026 秋季学期 · 个人笔记选读

我平时在 Codex 里读课件、推公式、做题。这里选了 **8 门课的 63 篇笔记**，按讲次配上原始资料、算例和自测。部分内容经过 AI 辅助整理，随个人学习进度更新。

- **下载课件**　点课程名，找带 ↓ 的文件。共 81 份课件和讲义，另有作业、Notebook 等。PDF 在浏览器打开后可直接保存。
- **读笔记**　点表格最右一列。例如从[三个数算注意力](docs/systems/attention.md)，再看[怎样给 KV 缓存分页](docs/systems/kv-cache.md)。想离线读，可在 GitHub 选择 **Code → Download ZIP**，解压后保留插图目录。外站文件需联网获取。
- **查课程安排**　[作业与考试](docs/calendar.md) · [成绩构成](docs/calendar.md#成绩怎么算) · [跨课专题](docs/paths.md)

更多课程资料和学期更新见同学们一起维护的 [8august8/sii-course](https://github.com/8august8/sii-course)。感谢授课老师、课程组和整理资料的同学。

## 课程资料

| 课程 | 课件与讲义 | 常用资料 | 分讲笔记 |
| --- | --- | --- | ---: |
| [人工智能系统](docs/systems/index.md) | 14 份 PDF · 冯思远 | [CSA 作业包](https://raw.githubusercontent.com/8august8/sii-course/main/courses/ai-systems/assignments/01-csa/assignment1-CSA.zip) · [集合通信作业包](https://raw.githubusercontent.com/8august8/sii-course/main/courses/ai-systems/assignments/02-collective-communications/collective-comm-hw-student.zip) · [12 月小测题面](docs/calendar.md#课堂小测) | [13 篇](docs/systems/index.md#分讲笔记) |
| [信息科学理论](docs/information/index.md) | 15 份 PDF · 14 份署名涂仕奎，03a、03b 为 2025 秋 | [Quiz 01–13](https://github.com/8august8/sii-course/blob/main/courses/information-theory/quizzes.md) · [课件页码与教材对照](https://github.com/8august8/sii-course/tree/main/courses/information-theory#小测与阅读对照) | [12 篇](docs/information/index.md#分讲笔记) |
| [AI 工程学](docs/engineering/index.md) | 17 份 PDF、2 份 PPTX · 模型原理由杨学、张少锋主讲 | [提示工程 PPTX](https://visionary-laboratory.github.io/ai-engineering-course/courseware/agent-development/lecture2.pptx) · [课程组下载中心](https://visionary-laboratory.github.io/ai-engineering-course/downloads) | [13 篇](docs/engineering/index.md#分讲笔记) |
| [高级机器学习及深度学习应用](docs/learning/index.md) | 13 份 PDF、1 份 PPTX · 按日期列各讲署名 | [考试大纲 PDF](https://raw.githubusercontent.com/8august8/sii-course/main/courses/advanced-machine-learning/高级机器学习考试大纲.pdf) · [最优传输 PPTX](https://raw.githubusercontent.com/8august8/sii-course/main/courses/advanced-machine-learning/slides/OT_2.pptx) | [11 篇](docs/learning/index.md#分讲笔记) |
| [凸优化与非线性优化](docs/optimization/index.md) | 3 份 PDF · 个人署名未核实 | [40 题原题 PDF](https://raw.githubusercontent.com/8august8/sii-course/main/courses/convex-and-nonlinear-optimization/exercises/最优化手算与推导40题.pdf) · [非官方详解 PDF](https://raw.githubusercontent.com/8august8/sii-course/main/courses/convex-and-nonlinear-optimization/exercises/最优化手算与推导40题-非官方参考答案.pdf) · [竞赛](https://github.com/8august8/sii-course/tree/main/courses/convex-and-nonlinear-optimization#组队与评测) | [2 篇](docs/optimization/index.md#分讲笔记) |
| [数值计算](docs/numerical/index.md) | 9 份 PDF · 基础章节署名同济大学数学科学学院，4 份专题署名程青 | [第 5–7 章作业 DOCX](https://raw.githubusercontent.com/8august8/sii-course/main/courses/numerical-calculation/assignments/chapters-5-7/创智数学作业.docx) · [参考答案](https://github.com/8august8/sii-course/blob/main/courses/numerical-calculation/assignments/chapters-5-7/参考答案.md) | [7 篇](docs/numerical/index.md#分讲笔记) |
| [偏微分方程数值解](docs/pde/index.md) | 7 份 PDF · 来自孙琪老师的课程仓库 | [四讲 Notebook](docs/pde/index.md#课程资料) · [项目要求](https://github.com/q1sun/Tutorial-AI4SC-SC4AI#作业要求) | [4 篇](docs/pde/index.md#分讲笔记) |
| [中国马克思主义与当代](docs/society/index.md) | 暂无课件原件 | [周五班论文与考核要求](https://github.com/8august8/sii-course/tree/main/courses/chinese-marxism#考核方式) · [政策案例](docs/society/index.md#课程资料) | [1 篇](docs/society/index.md#分讲笔记) |

## 例题与代码

- 人工智能系统自编模拟卷，含卷后解析与课件页码。可直接打印 [A 卷 · 单位与边界](docs/systems/files/practice-a.md)、[B 卷 · 分块与复用](docs/systems/files/practice-b.md)、[C 卷 · 改动假设](docs/systems/files/practice-c.md)。课程题面另见[课堂小测](docs/calendar.md#课堂小测)。
- 可下载的 Python 实验脚本只依赖标准库。[KV 缓存与分页开销](docs/systems/files/kv-budget.py) · [采样与混叠，导出 CSV](docs/information/files/sampling.py) · [欧拉法步长与稳定性](docs/numerical/files/ode-stability.py)。
- [六条跨课路线](docs/paths.md) · [博资考专题](docs/qualifying.md)。每讲末尾都有一道自测和可展开的解析。

## 来源与勘误

课程页逐份标明署名与来源。标有「主讲」的条目有课程主页或课件依据，无法确认的如实标注。课件、作业等原件由来源站提供，权利归原作者，使用与分享请遵守原站要求。

笔记是个人理解，例题、插图和练习中有补充推演，不能代替授课教师或学院通知。发现错链、推导问题或署名遗漏，欢迎附上课程、讲次和可核对的出处。
