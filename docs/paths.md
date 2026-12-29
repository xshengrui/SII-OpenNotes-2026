# 跨课专题

任选一个想解决的问题，沿着链接读。读到最后，先试着自己完成每条路线末尾的小任务。

## 01　从一条指令到多卡训练

主机把输入交给 GPU 后，线程怎样读数据？再多加几张卡，哪些数据要在卡之间移动？

1. [CUDA 线程如何定位数组元素](systems/cuda.md) · 人工智能系统
2. [Warp 分支与合并访存](systems/warp.md) · 人工智能系统
3. [矩阵转置、分块 GEMM 与算子优化](engineering/transpose.md) · AI 工程学
4. [算术强度与 Roofline 模型](systems/roofline.md) · 人工智能系统
5. [并行加速的上限](engineering/amdahl.md) · AI 工程学
6. [集合通信、分片与流水线](systems/collectives.md) · 人工智能系统
7. [张量、序列与专家并行](systems/parallelism.md) · 人工智能系统

> **读完后**　用一张表分别记下访存、计算与通信量，判断改动能省下哪个环节的时间。

## 02　从词元到推理服务

先算一行注意力，再把序列分块。关注一次生成任务中哪些值可以留下来给下一步用。

1. [多头注意力与位置编码](engineering/transformer.md) · AI 工程学
2. [从注意力掩码到专家路由](learning/routing.md) · 高级机器学习及深度学习应用
3. [分块注意力与在线归一化](systems/attention.md) · 人工智能系统
4. [FlashAttention 与分页 KV 缓存](systems/kv-cache.md) · 人工智能系统
5. [大模型推理服务与调度](systems/serving.md) · 人工智能系统
6. [权重量化与分块预填充](systems/quantization.md) · 人工智能系统

> **读完后**　固定请求长度和头数，手算每条请求的 KV 容量，再比较两个调度策略的等待时间。

## 03　压缩一条消息

先数清楚观察一次事件能得到多少信息，再逐步放松无损重构要求。

1. [自信息与香农熵](information/entropy.md) · 信息科学理论
2. [条件熵和独立性](information/conditional.md) · 信息科学理论
3. [信息损失与数据处理不等式](information/data-processing.md) · 信息科学理论
4. [从信源熵到 Huffman 编码](information/huffman.md) · 信息科学理论
5. [二元对称信道与重复编码](information/channel.md) · 信息科学理论
6. [有损压缩与率失真](information/distortion.md) · 信息科学理论

> **读完后**　向别人解释为什么相同的 0.531 在两个模型中，一个是传输上限，一个是压缩下限。

## 04　从生成模型到连续时间

先理解生成模型学什么，再把重参数化、加噪和沿向量场移动串起来。

1. [判别模型和生成模型](engineering/generative.md) · AI 工程学
2. [变分推断与重参数化](learning/vae.md) · 高级机器学习及深度学习应用
3. [生成对抗网络的训练循环](engineering/gan.md) · AI 工程学
4. [模式崩塌与 InfoGAN](learning/infogan.md) · 高级机器学习及深度学习应用
5. [扩散模型中的三个方差](learning/ddpm.md) · 高级机器学习及深度学习应用
6. [反向 SDE、概率流与流匹配](learning/flow.md) · 高级机器学习及深度学习应用
7. [从残差网络到神经微分方程](pde/neural-ode.md) · 偏微分方程数值解

> **读完后**　画出各模型的训练输入和生成起点，注明每一个随机量是在何时引入的。

## 05　一个物理问题的三种解法

用能直接验算的初值问题练习数值离散、网络拟合与物理约束。

1. [常微分方程与稳定性](numerical/ode.md) · 数值计算
2. [神经网络如何求解微分方程](numerical/pinn.md) · 数值计算
3. [阻尼振动与 PINN 参数反演](pde/oscillator.md) · 偏微分方程数值解
4. [椭圆型方程与格林函数](pde/green.md) · 偏微分方程数值解

> **读完后**　比较解析解、离散解和网络解，写出一种不会被训练点低残差误导的检验。

## 06　从预测到可核验的行动

什么时候能用观测数据回答因果问题？什么时候还得回到环境核对结果？

1. [经验风险与泛化](learning/generalization.md) · 高级机器学习及深度学习应用
2. [辛普森悖论与标准化](learning/simpson.md) · 高级机器学习及深度学习应用
3. [链、叉与碰撞结构](learning/d-separation.md) · 高级机器学习及深度学习应用
4. [智能体的感知与行动](engineering/agents.md) · AI 工程学
5. [从工具调用到反馈闭环](learning/feedback.md) · 高级机器学习及深度学习应用
6. [多智能体协作与通信成本](engineering/coordination.md) · AI 工程学
7. [智能体评测、记忆与检索](engineering/evaluation.md) · AI 工程学

> **读完后**　给一次检索任务分别定义证据命中、作答正确和目标完成，再构造一个三者不一致的例子。

[返回总目录](../README.md)
