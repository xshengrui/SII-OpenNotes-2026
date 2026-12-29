# 数值计算

从函数逼近、求积和迭代，走向微分方程与优化。

[课程资料来源](https://github.com/8august8/sii-course/tree/main/courses/numerical-calculation) · 基础章节封面只列同济大学数学科学学院。四份专题讲义的封面署名为程青，部分资料标注 2026 年 5 月。此处记录课件署名，秋季实际授课安排以课程通知为准。

[返回总目录](../../README.md) · [分讲笔记](#分讲笔记) · [作业与考试](../calendar.md)

## 课程资料

| 类型 | 资料 | 署名或主讲 | 来源 | 关联笔记 |
| --- | --- | --- | --- | --- |
| 教材 | [《现代数值计算》第 3 版 · 书目与试读](https://www.ryjiaoyu.com/book/details/45219) | 同济大学计算数学教研室 | 人邮教育 | — |
| 课件 | [↓ PDF · 第 5 章 · 函数逼近](https://raw.githubusercontent.com/8august8/sii-course/main/courses/numerical-calculation/slides/5第五章V2.pdf) | 同济大学数学科学学院 | sii-course | [正交投影](approximation.md) |
| 课件 | [↓ PDF · 第 6 章 · 数值积分与数值微分](https://raw.githubusercontent.com/8august8/sii-course/main/courses/numerical-calculation/slides/第六章.pdf) | 同济大学数学科学学院 | sii-course | [求积与微分](quadrature.md) |
| 课件 | [↓ PDF · 第 7 章 · 非线性方程求解](https://raw.githubusercontent.com/8august8/sii-course/main/courses/numerical-calculation/slides/7第七章V1.pdf) | 同济大学数学科学学院 | sii-course | [求根与收敛阶](iteration.md) |
| 课件 | [↓ PDF · 第 9 章 · 常微分方程初边值问题](https://raw.githubusercontent.com/8august8/sii-course/main/courses/numerical-calculation/slides/9第九章V1.pdf) | 同济大学数学科学学院 | sii-course | [稳定性](ode.md) |
| 课件 | [↓ PDF · 专题 · 正交多项式和谱方法](https://raw.githubusercontent.com/8august8/sii-course/main/courses/numerical-calculation/slides/正交多项式和谱方法.pdf) | 程青 | sii-course | [函数逼近](approximation.md) |
| 课件 | [↓ PDF · 专题 · 微分方程时间离散](https://raw.githubusercontent.com/8august8/sii-course/main/courses/numerical-calculation/slides/微分方程时间离散.pdf) | 程青 | sii-course | [稳定性](ode.md) |
| 课件 | [↓ PDF · 专题 · 泛函分析与应用](https://raw.githubusercontent.com/8august8/sii-course/main/courses/numerical-calculation/slides/泛函分析,%20数值计算.pdf) | 未核实 | sii-course | [函数空间](projection.md) |
| 课件 | [↓ PDF · 专题 · 用深度学习求解微分方程](https://raw.githubusercontent.com/8august8/sii-course/main/courses/numerical-calculation/slides/程青-机器学习.pdf) | 程青 | sii-course | [PINN](pinn.md) |
| 课件 | [↓ PDF · 专题 · 机器学习中的优化算法](https://raw.githubusercontent.com/8august8/sii-course/main/courses/numerical-calculation/slides/优化算法-机器学习.pdf) | 程青 | sii-course | [优化与调度](dispatch.md) |
| 作业 | [↓ DOCX · 第 5–7 章作业题目](https://raw.githubusercontent.com/8august8/sii-course/main/courses/numerical-calculation/assignments/chapters-5-7/创智数学作业.docx) | 未核实 | sii-course | [逼近](approximation.md) · [积分](quadrature.md) · [求根](iteration.md) |
| 作业 | [第 5–7 章作业 · 15 道题](https://github.com/8august8/sii-course/tree/main/courses/numerical-calculation/assignments/chapters-5-7) | 未核实 | sii-course | [逼近](approximation.md) · [积分](quadrature.md) · [求根](iteration.md) |
| 作业 | [第 5–7 章作业 · 参考答案](https://github.com/8august8/sii-course/blob/main/courses/numerical-calculation/assignments/chapters-5-7/参考答案.md) | 未核实 | sii-course | [逼近](approximation.md) · [积分](quadrature.md) · [求根](iteration.md) |
| 复习 | [八讲复习要点](https://github.com/8august8/sii-course/blob/main/courses/numerical-calculation/review-notes.md) | 非官方整理 | sii-course | — |
| 代码 | [PY · 欧拉法的步长与稳定性（Python）](files/ode-stability.py) | OpenNotes 自编 | OpenNotes | [常微分方程](ode.md) |
| 考核 | [期末考试时间、形式与计分](https://github.com/8august8/sii-course/tree/main/courses/numerical-calculation#期末考试) | 未核实 | sii-course | — |

## 分讲笔记

下表按专题编号。前三篇依次对应课件第 5、6、7 章，第四篇对应第 9 章。

| 讲次或专题 | 笔记 | 随堂自测 |
| --- | --- | --- |
| 01 | [函数逼近与正交投影](approximation.md) | 用常数拟合 1、2、9，最小二乘和最小绝对误差分别取什么？ |
| 02 | [数值积分与数值微分](quadrature.md) | 一个公式对 0 到 3 次的单项式都精确，对四次单项式失败，代数精度是多少？ |
| 03 | [方程求根与收敛阶](iteration.md) | 初始区间长度为 2，二分 4 次后取剩余区间中点，误差上界多少？ |
| 04 | [常微分方程与稳定性](ode.md) | 对 y′ = −10y 使用显式欧拉法，步长 0.25 会怎样？ |
| 05 | [函数空间与投影](projection.md) | 投影到一个线性子空间后，误差向量与子空间有什么关系？ |
| 06 | [神经网络如何求解微分方程](pinn.md) | 三个配点上的残差都为零，能证明处处满足方程吗？ |
| 07 | [约束优化与经济调度](dispatch.md) | 两台机组都没触及上下限，边际成本不同，能否直接判为最优？ |

[返回课程目录](../../README.md) · [跨课专题](../paths.md)
