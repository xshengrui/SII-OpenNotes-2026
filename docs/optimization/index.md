# 凸优化与非线性优化

从几何直觉推到最优性条件，再跟踪迭代误差。

[课件与作业来源](https://github.com/8august8/sii-course/tree/main/courses/convex-and-nonlinear-optimization) · 三份课件和 40 题原题的教师署名尚未核实。答案由资料项目提供，仅供核对。另两份 HTML 讲义可从下方「大文件获取方式」打开。

[返回总目录](../../README.md) · [分讲笔记](#分讲笔记) · [作业与考试](../calendar.md)

## 课程资料

| 类型 | 资料 | 署名或主讲 | 来源 | 关联笔记 |
| --- | --- | --- | --- | --- |
| 课件 | [↓ PDF · 第 1 讲 · 优化的难与易（完整版）](https://raw.githubusercontent.com/8august8/sii-course/main/courses/convex-and-nonlinear-optimization/slides/第1讲_优化的难与易_完整版.pdf) | 未核实 | sii-course | [凸性与对偶](duality.md) |
| 课件 | [↓ PDF · 第 2 讲 · KKT、梯度下降与临界批量](https://raw.githubusercontent.com/8august8/sii-course/main/courses/convex-and-nonlinear-optimization/slides/KKT与梯度递降.pdf) | 未核实 | sii-course | [KKT 与梯度下降](kkt.md) |
| 课件 | [↓ PDF · Warmup、统一范数优化器框架与 Muon](https://raw.githubusercontent.com/8august8/sii-course/main/courses/convex-and-nonlinear-optimization/slides/Warmup、统一范数优化器框架与Muon.pdf) | 未核实 | sii-course | — |
| 课件 | [后续讲义与大文件获取方式](https://github.com/8august8/sii-course/tree/main/courses/convex-and-nonlinear-optimization#课程讲义) | 未核实 | sii-course | — |
| 教材 | [Convex Optimization 原书、课件与习题解答](https://web.stanford.edu/~boyd/cvxbook/) | Boyd 与 Vandenberghe | Stanford | [凸性与对偶](duality.md) · [KKT](kkt.md) |
| 作业 | [↓ PDF · 最优化手算与推导 40 题](https://raw.githubusercontent.com/8august8/sii-course/main/courses/convex-and-nonlinear-optimization/exercises/最优化手算与推导40题.pdf) | 未核实 | sii-course | [对偶](duality.md) · [梯度下降](kkt.md) |
| 复习 | [↓ PDF · 40 题简答版（非官方）](https://raw.githubusercontent.com/8august8/sii-course/main/courses/convex-and-nonlinear-optimization/exercises/最优化手算与推导40题-纯答案.pdf) | 非官方整理 | sii-course | [对偶](duality.md) · [梯度下降](kkt.md) |
| 复习 | [↓ PDF · 40 题逐题详解（非官方）](https://raw.githubusercontent.com/8august8/sii-course/main/courses/convex-and-nonlinear-optimization/exercises/最优化手算与推导40题-非官方参考答案.pdf) | 非官方整理 | sii-course | [对偶](duality.md) · [梯度下降](kkt.md) |
| 复习 | [40 题离线练习与 Markdown 版本](https://github.com/8august8/sii-course/tree/main/courses/convex-and-nonlinear-optimization#课后习题) | 非官方整理 | sii-course | [对偶](duality.md) · [梯度下降](kkt.md) |
| 复习 | [前四讲复习要点](https://github.com/8august8/sii-course/blob/main/courses/convex-and-nonlinear-optimization/review-notes.md) | 非官方整理 | sii-course | [凸性与对偶](duality.md) · [KKT](kkt.md) |
| 复习 | [考试范围整理与课堂提示](https://github.com/8august8/sii-course/blob/main/courses/convex-and-nonlinear-optimization/exam-scope.md) | 非官方整理 | sii-course | — |
| 作业 | [课程竞赛 · 组队、评测与提交要求](https://github.com/8august8/sii-course/tree/main/courses/convex-and-nonlinear-optimization#组队与评测) | 未核实 | sii-course | — |
| 考核 | [期末安排与成绩构成](https://github.com/8august8/sii-course/tree/main/courses/convex-and-nonlinear-optimization#期末考试) | 未核实 | sii-course | — |

## 分讲笔记

目前有前两讲的笔记。后续讲义和习题可直接从上表打开。

| 讲次或专题 | 笔记 | 随堂自测 |
| --- | --- | --- |
| 01 | [凸性、对偶与最优性证书](duality.md) | 凸集上的凸函数存在两个不同的最小点，线段中间会怎样？ |
| 02 | [KKT 条件与梯度下降](kkt.md) | 某条不等式约束在最优点严格成立，对应乘子能为正吗？ |

[返回课程目录](../../README.md) · [跨课专题](../paths.md)
