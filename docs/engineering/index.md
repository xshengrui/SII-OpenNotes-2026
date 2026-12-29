# AI 工程学

从神经网络到 GPU 算子，再到智能体的实际评测。

[授课团队](https://visionary-laboratory.github.io/ai-engineering-course/#faculty)列有杨学、张少锋、钟志航、夏纫秋、任麒冰，课程负责人为钟志航。[下载中心](https://visionary-laboratory.github.io/ai-engineering-course/downloads)列出的 19 份原件见下表。模型原理课件第 1 页标有 Lecturer，其余两组暂未核实单份课件的主讲人。

[返回总目录](../../README.md) · [分讲笔记](#分讲笔记) · [作业与考试](../calendar.md)

## 课程资料

| 类型 | 资料 | 署名或主讲 | 来源 | 关联笔记 |
| --- | --- | --- | --- | --- |
| 课件 | [↓ PDF · 模型原理 01 · 人工神经网络基础](https://visionary-laboratory.github.io/ai-engineering-course/courseware/model-foundations/Fundamentals%20of%20Artificial%20Neural%20Networks.pdf) | 主讲 杨学 | AI 工程学课程组 | [训练与评估](learning.md) |
| 课件 | [↓ PDF · 模型原理 02 · 卷积神经网络与图像识别](https://visionary-laboratory.github.io/ai-engineering-course/courseware/model-foundations/CNNs%20and%20Image%20Recognition.pdf) | 主讲 杨学 | AI 工程学课程组 | [卷积](cnn.md) |
| 课件 | [↓ PDF · 模型原理 03 · 循环神经网络与长短期记忆](https://visionary-laboratory.github.io/ai-engineering-course/courseware/model-foundations/RNNs%20and%20LSTMs.pdf) | 主讲 杨学 | AI 工程学课程组 | — |
| 课件 | [↓ PDF · 模型原理 04 · Transformer 模型](https://visionary-laboratory.github.io/ai-engineering-course/courseware/model-foundations/Transformer%20Models.pdf) | 主讲 杨学 | AI 工程学课程组 | [多头注意力](transformer.md) |
| 课件 | [↓ PDF · 模型原理 05 · 自监督学习](https://visionary-laboratory.github.io/ai-engineering-course/courseware/model-foundations/Self-supervised%20Learning.pdf) | 主讲 杨学 | AI 工程学课程组 | [掩码自编码器](mae.md) |
| 课件 | [↓ PDF · 模型原理 06 · 生成模型 I](https://visionary-laboratory.github.io/ai-engineering-course/courseware/model-foundations/Part%20I-Generative.pdf) | 主讲 张少锋 | AI 工程学课程组 | [生成模型](generative.md) |
| 课件 | [↓ PDF · 模型原理 07 · 生成模型 II](https://visionary-laboratory.github.io/ai-engineering-course/courseware/model-foundations/Part%20II-Generative.pdf) | 主讲 张少锋 | AI 工程学课程组 | [GAN](gan.md) |
| 课件 | [↓ PDF · 智能体 01 · 智能体基础与发展脉络](https://visionary-laboratory.github.io/ai-engineering-course/courseware/agent-development/lecture1-2.pdf) | 未核实 | AI 工程学课程组 | [感知与行动](agents.md) |
| 课件 | [↓ PPTX · 智能体 02 · 大语言模型与提示工程](https://visionary-laboratory.github.io/ai-engineering-course/courseware/agent-development/lecture2.pptx) | 未核实 | AI 工程学课程组 | [困惑度](perplexity.md) |
| 课件 | [↓ PPTX · 智能体 03 · 多智能体与安全](https://visionary-laboratory.github.io/ai-engineering-course/courseware/agent-development/lecture3%E5%A4%9A%E6%99%BA%E8%83%BD%E4%BD%93%E5%92%8C%E5%AE%89%E5%85%A8.pptx) | 未核实 | AI 工程学课程组 | [多智能体](coordination.md) |
| 课件 | [↓ PDF · 智能体 04 · 智能体评估、架构与记忆](https://visionary-laboratory.github.io/ai-engineering-course/courseware/agent-development/lecture4.pdf) | 未核实 | AI 工程学课程组 | [评测与检索](evaluation.md) |
| 课件 | [↓ PDF · 智能体 05 · 工具调用与推理规划](https://visionary-laboratory.github.io/ai-engineering-course/courseware/agent-development/lecture5.pdf) | 未核实 | AI 工程学课程组 | — |
| 课件 | [↓ PDF · 智能体 06 · 多智能体推理与自主协作](https://visionary-laboratory.github.io/ai-engineering-course/courseware/agent-development/lecture6.pdf) | 未核实 | AI 工程学课程组 | [多智能体](coordination.md) |
| 课件 | [↓ PDF · 并行计算 01 · 并行基础与性能模型](https://visionary-laboratory.github.io/ai-engineering-course/courseware/parallel-computing/01-introduction.pdf) | 未核实 | AI 工程学课程组 | [加速上限](amdahl.md) |
| 课件 | [↓ PDF · 并行计算 02 · 并行硬件与执行模型](https://visionary-laboratory.github.io/ai-engineering-course/courseware/parallel-computing/02-execution-models.pdf) | 未核实 | AI 工程学课程组 | [线程下标](indexing.md) |
| 课件 | [↓ PDF · 并行计算 03 · CUDA 编程入门（上）](https://visionary-laboratory.github.io/ai-engineering-course/courseware/parallel-computing/05-cuda-introduction.pdf) | 未核实 | AI 工程学课程组 | [线程下标](indexing.md) |
| 课件 | [↓ PDF · 并行计算 04 · CUDA 编程入门（下）](https://visionary-laboratory.github.io/ai-engineering-course/courseware/parallel-computing/06-memory-hierarchy.pdf) | 未核实 | AI 工程学课程组 | [共享内存](transpose.md) |
| 课件 | [↓ PDF · 并行计算 05 · FlashAttention](https://visionary-laboratory.github.io/ai-engineering-course/courseware/parallel-computing/10-flash-attention.pdf) | 未核实 | AI 工程学课程组 | [算子优化](transpose.md) |
| 课件 | [↓ PDF · 并行计算 06 · 3D Gaussian Splatting](https://visionary-laboratory.github.io/ai-engineering-course/courseware/parallel-computing/11-gaussian-splatting.pdf) | 未核实 | AI 工程学课程组 | [高斯溅射](transpose.md) |
| 课件 | [模型原理 · 神经网络、CNN 与序列模型](https://visionary-laboratory.github.io/ai-engineering-course/model-foundations/) | 未核实 | AI 工程学课程组 | [训练与评估](learning.md) · [卷积](cnn.md) · [掩码自编码器](mae.md) |
| 课件 | [Transformer · 自注意力、编码器与解码器](https://visionary-laboratory.github.io/ai-engineering-course/model-foundations/lectures/04-transformers) | 未核实 | AI 工程学课程组 | [多头注意力](transformer.md) |
| 课件 | [生成模型 · 自回归、VAE、GAN 与扩散](https://visionary-laboratory.github.io/ai-engineering-course/model-foundations/lectures/06-generative) | 未核实 | AI 工程学课程组 | [生成模型](generative.md) · [GAN](gan.md) |
| 课件 | [并行计算 · 性能模型、CUDA 与 GPU 实践](https://visionary-laboratory.github.io/ai-engineering-course/parallel-computing/) | 未核实 | AI 工程学课程组 | [加速上限](amdahl.md) · [线程下标](indexing.md) |
| 代码 | [CNN 编程练习](https://visionary-laboratory.github.io/ai-engineering-course/model-foundations/lectures/02-cnns#topic-119) | 未核实 | AI 工程学课程组 | [卷积与感受野](cnn.md) |
| 代码 | [CUDA 内存层次与配套源码](https://visionary-laboratory.github.io/parallel-computing-course/lectures/06-memory-hierarchy/) | 未核实 | 并行计算与算子编程 | [矩阵转置与分块](transpose.md) |
| 课件 | [智能体开发 · 从提示工程到多智能体协作](https://visionary-laboratory.github.io/ai-engineering-course/agent-development/) | 未核实 | AI 工程学课程组 | [感知与行动](agents.md) · [困惑度](perplexity.md) · [多智能体](coordination.md) |
| 课件 | [智能体评估、架构与记忆检索](https://visionary-laboratory.github.io/ai-engineering-course/agent-development/lectures/04-evaluation-architecture-memory) | 未核实 | AI 工程学课程组 | [评测与检索](evaluation.md) |
| 考核 | [工程习题、课堂表现与期末考试占比](https://visionary-laboratory.github.io/ai-engineering-course/#assessment) | 课程说明 | AI 工程学课程组 | — |

## 分讲笔记

| 讲次或专题 | 笔记 | 随堂自测 |
| --- | --- | --- |
| 01 | [从一个神经元到训练与评估](learning.md) | 一段视频的相邻帧分别进入训练集与测试集，会有什么影响？ |
| 02 | [卷积的形状、参数与感受野](cnn.md) | 输入 3 通道，输出 8 通道，卷积核 3 × 3，含偏置的普通卷积有多少参数？ |
| 03 | [多头注意力与位置编码](transformer.md) | 序列长度翻倍，标准全注意力中每头分数矩阵的元素个数怎么变？ |
| 05 | [掩码自编码器如何学习表征](mae.md) | 一张图片拆成 196 块，随机遮住 75%，编码器接收多少个可见块？ |
| 06 | [判别模型和生成模型](generative.md) | 已知不同类别的先验和类条件密度，能否做分类？ |
| 07 | [生成对抗网络的训练循环](gan.md) | 更新生成器时冻结判别器参数，为什么还要通过判别器求导？ |
| 08 | [并行加速的上限](amdahl.md) | 若程序有 25% 的时间无法加速，固定工作量下总加速比最多是多少？ |
| 09 | [线程坐标与矩阵下标](indexing.md) | 行优先的紧密矩阵有 10 列，零起点坐标第 2 行第 3 列对应哪个线性下标？ |
| 10 | [矩阵转置、分块 GEMM 与算子优化](transpose.md) | 32 个 bank、每次访问一个 32 位字。若行跨度为 34 个字，同一列的 32 行会用几个 bank？ |
| 11 | [智能体的感知与行动](agents.md) | 预约系统返回时段已满，怎样体现智能体形成了反馈闭环？ |
| 12 | [下一词预测与困惑度](perplexity.md) | 若每一步模型都给真实词元 1/4 的概率，困惑度是多少？ |
| 13 | [多智能体协作与通信成本](coordination.md) | 五个执行者分别向每个其他人发送一条消息，共发送多少条？ |
| 14 | [智能体评测、记忆与检索](evaluation.md) | 10 次任务中检索命中 8 次，其中回答正确 6 次。命中率和命中后的正确率分别是多少？ |

编号沿用原讲次或专题次序，部分讲次暂缺。

[返回课程目录](../../README.md) · [跨课专题](../paths.md)
