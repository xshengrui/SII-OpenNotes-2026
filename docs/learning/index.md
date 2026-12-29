# 高级机器学习及深度学习应用

理解表征、生成与因果推断中容易混淆的假设。

[课件来源与日期](https://github.com/8august8/sii-course/tree/main/courses/advanced-machine-learning#课件) · 姓名按每份文件首页署名记录。11 月 18 日课件明确写有 Lecturer。11 月 23 日、12 月 9 日、14 日、21 日及考试大纲的个人署名尚未核实。

[返回总目录](../../README.md) · [分讲笔记](#分讲笔记) · [作业与考试](../calendar.md)

## 课程资料

| 类型 | 资料 | 署名或主讲 | 来源 | 关联笔记 |
| --- | --- | --- | --- | --- |
| 课件 | [↓ PDF · 11 月 11 日 · 人工智能概述](https://raw.githubusercontent.com/8august8/sii-course/main/courses/advanced-machine-learning/slides/人工智能概述.pdf) | 张少锋 | sii-course | — |
| 课件 | [↓ PDF · 11 月 11 日 · 机器学习基础](https://raw.githubusercontent.com/8august8/sii-course/main/courses/advanced-machine-learning/slides/机器学习基础.pdf) | 张少锋 | sii-course | [经验风险](generalization.md) |
| 课件 | [↓ PDF · 11 月 16 日 · 智能体与环境反馈](https://raw.githubusercontent.com/8august8/sii-course/main/courses/advanced-machine-learning/slides/迈向智能体2-0时代_课件.pdf) | 陈颢天 | sii-course | [反馈闭环](feedback.md) |
| 课件 | [↓ PDF · 11 月 18 日 · 自监督学习](https://raw.githubusercontent.com/8august8/sii-course/main/courses/advanced-machine-learning/slides/自监督学习.pdf) | 主讲 Shaofeng Zhang | sii-course | [对比学习与自蒸馏](simclr.md) |
| 课件 | [↓ PDF · 11 月 23 日 · AI 辅助数学研究](https://raw.githubusercontent.com/8august8/sii-course/main/courses/advanced-machine-learning/slides/11.23课程.pdf) | 未核实 | sii-course | [最优性证明](proof.md) |
| 课件 | [↓ PDF · 11 月 25 日 · 变分推断与 VAE](https://raw.githubusercontent.com/8august8/sii-course/main/courses/advanced-machine-learning/slides/VAE.pdf) | Zengfeng Huang | sii-course | [重参数化](vae.md) |
| 课件 | [↓ PDF · 11 月 30 日 · 因果学习一 · 因果推断与结构模型](https://raw.githubusercontent.com/8august8/sii-course/main/courses/advanced-machine-learning/slides/因果学习_第一次课.pdf) | 范頔 | sii-course | [辛普森悖论](simpson.md) |
| 课件 | [↓ PDF · 12 月 2 日 · 扩散模型与 DDPM](https://raw.githubusercontent.com/8august8/sii-course/main/courses/advanced-machine-learning/slides/Diffusion1.pdf) | Zengfeng Huang | sii-course | [扩散模型](ddpm.md) |
| 课件 | [↓ PDF · 12 月 7 日 · 因果学习二 · 因果图与干预](https://raw.githubusercontent.com/8august8/sii-course/main/courses/advanced-machine-learning/slides/因果学习第二讲.pdf) | 范頔 | sii-course | [链、叉与碰撞](d-separation.md) |
| 课件 | [↓ PDF · 12 月 9 日 · 生成对抗网络 GAN](https://raw.githubusercontent.com/8august8/sii-course/main/courses/advanced-machine-learning/slides/classGAN.pdf) | 未核实 | sii-course | [模式崩塌与 InfoGAN](infogan.md) |
| 课件 | [↓ PDF · 12 月 14 日 · 扩散模型与随机微分方程](https://raw.githubusercontent.com/8august8/sii-course/main/courses/advanced-machine-learning/slides/Diffusion%20Models_SDE.pdf) | 未核实 | sii-course | [反向 SDE](flow.md) |
| 课件 | [↓ PDF · 12 月 16 日 · Transformer](https://raw.githubusercontent.com/8august8/sii-course/main/courses/advanced-machine-learning/slides/Transformer.pdf) | LIANGLIANG SHI | sii-course | [注意力与专家路由](routing.md) |
| 课件 | [↓ PDF · 12 月 21 日 · 计算最优传输](https://raw.githubusercontent.com/8august8/sii-course/main/courses/advanced-machine-learning/slides/OT1.pdf) | 未核实 | sii-course | — |
| 课件 | [↓ PPTX · 12 月 23 日 · 最优传输与量子最优传输](https://raw.githubusercontent.com/8august8/sii-course/main/courses/advanced-machine-learning/slides/OT_2.pptx) | 史良良 | sii-course | — |
| 考核 | [↓ PDF · 考试大纲 · 八个模块](https://raw.githubusercontent.com/8august8/sii-course/main/courses/advanced-machine-learning/高级机器学习考试大纲.pdf) | 未核实 | sii-course | — |
| 复习 | [逐讲复习要点](https://github.com/8august8/sii-course/blob/main/courses/advanced-machine-learning/review-notes.md) | 非官方整理 | sii-course | — |
| 论文 | [Flow Matching for Generative Modeling](https://arxiv.org/abs/2210.02747) | 论文作者见原文 | arXiv | [流匹配](flow.md) |
| 论文 | [Switch Transformers · 稀疏专家与负载均衡](https://www.jmlr.org/papers/v23/21-0998.html) | 论文作者见原文 | JMLR | [专家路由](routing.md) |

## 分讲笔记

| 讲次或专题 | 笔记 | 随堂自测 |
| --- | --- | --- |
| 01 | [经验风险与泛化](generalization.md) | 训练误差持续下降，验证误差先降后升，应优先保留哪个版本？ |
| 02 | [从工具调用到反馈闭环](feedback.md) | 检索工具返回无权访问，能否据此断定资料不存在？ |
| 2.5 | [对比学习与自蒸馏](simclr.md) | SimCLR 每批 8 张原图，每张增强两次。对一个锚点，有几个正例和负例？ |
| 03 | [从候选解到最优性证明](proof.md) | 最小化问题已经找到代价为 6 的可行解，能否证明最优？ |
| 3.5 | [变分推断与重参数化](vae.md) | 若近似后验恰好等于真实后验，ELBO 与对数边缘似然差多少？ |
| 04 | [辛普森悖论与标准化](simpson.md) | 两组内部趋势相同，合并后反向。首先要比较什么？ |
| 4.5 | [扩散模型中的三个方差](ddpm.md) | 每一步保留系数 α 都是 0.9，两步后原始信号的系数是多少？ |
| 05 | [链、叉与碰撞结构](d-separation.md) | 路径 X → M ← Y 原本阻断，只观测 M 的后代可能怎样？ |
| 5.5 | [模式崩塌与 InfoGAN](infogan.md) | 样本单张很清晰却总是同一类，单看保真度漏了什么？ |
| 06 | [反向 SDE、概率流与流匹配](flow.md) | 边缘分布相同的两种采样过程，单个样本经过的轨迹一定相同吗？ |
| 6.5 | [从注意力掩码到专家路由](routing.md) | 4 个 token 各选 2 个专家，在不丢弃的条件下总共几次分配？ |

编号沿用原讲次或专题次序，部分讲次暂缺。

[返回课程目录](../../README.md) · [跨课专题](../paths.md)
