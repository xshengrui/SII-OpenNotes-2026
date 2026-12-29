# 人工智能系统

从一次参数更新，到多卡训练与推理服务。

[课程官网](https://syfeng.net/pages/teaching.html)列出的任课教师为冯思远，00–13 号课件第 1 页均署名 Siyuan Feng。作业和小测由 [sii-course](https://github.com/8august8/sii-course/tree/main/courses/ai-systems) 收录。这里收录 12 月 17 日的小测题面和三套自编模拟卷。

[返回总目录](../../README.md) · [分讲笔记](#分讲笔记) · [作业与考试](../calendar.md)

## 课程资料

| 类型 | 资料 | 署名或主讲 | 来源 | 关联笔记 |
| --- | --- | --- | --- | --- |
| 课件 | [课程大纲与全套讲义下载](https://syfeng.net/pages/teaching.html) | 主讲 冯思远 | 课程官网 | [训练系统](training.md) · [自动微分](autodiff.md) |
| 课件 | [↓ PDF · 00 · 课程介绍与考核](https://syfeng.net/assets/teaching/system-for-ai/2026/00-course-introduction.pdf) | 主讲 冯思远 | 课程官网 | [训练系统](training.md) |
| 课件 | [↓ PDF · 01 · 机器学习系统导论](https://syfeng.net/assets/teaching/system-for-ai/2026/01-introduction-to-mlsys.pdf) | 主讲 冯思远 | 课程官网 | [训练系统](training.md) |
| 课件 | [↓ PDF · 02 · 计算图与自动微分](https://syfeng.net/assets/teaching/system-for-ai/2026/02-automatic-differentiation.pdf) | 主讲 冯思远 | 课程官网 | [自动微分](autodiff.md) |
| 课件 | [↓ PDF · 03 · 硬件加速与 Roofline](https://syfeng.net/assets/teaching/system-for-ai/2026/03-hardware-acceleration.pdf) | 主讲 冯思远 | 课程官网 | [算术强度](roofline.md) |
| 课件 | [↓ PDF · 04 · CUDA 编程](https://syfeng.net/assets/teaching/system-for-ai/2026/04-cuda-programming.pdf) | 主讲 冯思远 | 课程官网 | [线程定位](cuda.md) · [Warp 与访存](warp.md) |
| 课件 | [↓ PDF · 05 · NPU 架构与 Ascend 编程](https://syfeng.net/assets/teaching/system-for-ai/2026/05-ascend-programming.pdf) | 主讲 冯思远 | 课程官网 | [双缓冲](buffers.md) |
| 课件 | [↓ PDF · 06 · 机器学习编译与算子融合](https://syfeng.net/assets/teaching/system-for-ai/2026/06-ml-compilation.pdf) | 主讲 冯思远 | 课程官网 | [编译优化](compiler.md) |
| 课件 | [↓ PDF · 07 · 大语言模型与注意力机制](https://syfeng.net/assets/teaching/system-for-ai/2026/07-introduction-llm.pdf) | 主讲 冯思远 | 课程官网 | [分块注意力](attention.md) |
| 课件 | [↓ PDF · 08 · 注意力计算优化](https://syfeng.net/assets/teaching/system-for-ai/2026/08-attention-optimizations.pdf) | 主讲 冯思远 | 课程官网 | [分块注意力](attention.md) · [FlashAttention](kv-cache.md) |
| 课件 | [↓ PDF · 09 · 集合通信](https://syfeng.net/assets/teaching/system-for-ai/2026/09-collective-communications.pdf) | 主讲 冯思远 | 课程官网 | [集合通信](collectives.md) |
| 课件 | [↓ PDF · 10 · 并行训练与状态分片](https://syfeng.net/assets/teaching/system-for-ai/2026/10-model-parallelism-1.pdf) | 主讲 冯思远 | 课程官网 | [分片与流水线](collectives.md) |
| 课件 | [↓ PDF · 11 · 张量、序列与专家并行](https://syfeng.net/assets/teaching/system-for-ai/2026/11-model-parallelism-2.pdf) | 主讲 冯思远 | 课程官网 | [模型并行](parallelism.md) |
| 课件 | [↓ PDF · 12 · 大模型推理服务与缓存](https://syfeng.net/assets/teaching/system-for-ai/2026/12-llm-serving-1.pdf) | 主讲 冯思远 | 课程官网 | [推理调度](serving.md) · [KV 缓存](kv-cache.md) |
| 课件 | [↓ PDF · 13 · 量化、预填充流水线与推测解码](https://syfeng.net/assets/teaching/system-for-ai/2026/13-llm-serving-2.pdf) | 主讲 冯思远 | 课程官网 | [量化与预填充](quantization.md) |
| 作业 | [作业一 · CSA 讲解、要求与代码包](https://github.com/8august8/sii-course/tree/main/courses/ai-systems/assignments/01-csa) | 未核实 | sii-course | [稀疏注意力](attention.md) |
| 作业 | [↓ PDF · 作业一 · CSA 要求](https://raw.githubusercontent.com/8august8/sii-course/main/courses/ai-systems/assignments/01-csa/Assignment1_CSA.pdf) | Zijun Yin | sii-course | [稀疏注意力](attention.md) |
| 作业 | [↓ PDF · 作业一 · CSA 讲解](https://raw.githubusercontent.com/8august8/sii-course/main/courses/ai-systems/assignments/01-csa/csa_lecture.pdf) | AISys-course | sii-course | [稀疏注意力](attention.md) |
| 作业 | [↓ ZIP · 作业一 · CSA 文件包](https://raw.githubusercontent.com/8august8/sii-course/main/courses/ai-systems/assignments/01-csa/assignment1-CSA.zip) | 未核实 | sii-course | [稀疏注意力](attention.md) |
| 作业 | [作业二 · 集合通信要求与代码包](https://github.com/8august8/sii-course/tree/main/courses/ai-systems/assignments/02-collective-communications) | 未核实 | sii-course | [集合通信](collectives.md) |
| 作业 | [↓ ZIP · 作业二 · 集合通信学生包](https://raw.githubusercontent.com/8august8/sii-course/main/courses/ai-systems/assignments/02-collective-communications/collective-comm-hw-student.zip) | 未核实 | sii-course | [集合通信](collectives.md) |
| 小测 | [12 月 17 日小测题面](https://github.com/8august8/sii-course/blob/main/courses/ai-systems/quizzes/2026-12-17-classroom-quiz.md) | 未核实 | sii-course | [算子融合](compiler.md) · [KV 缓存](kv-cache.md) · [推理调度](serving.md) |
| 复习 | [逐讲复习要点](https://github.com/8august8/sii-course/blob/main/courses/ai-systems/review-notes.md) | 非官方整理 | sii-course | — |
| 复习 | [原创模拟卷 A · 单位与边界（附解析）](files/practice-a.md) | OpenNotes 自编 | OpenNotes | [分块注意力](attention.md) · [集合通信](collectives.md) |
| 复习 | [原创模拟卷 B · 分块与复用（附解析）](files/practice-b.md) | OpenNotes 自编 | OpenNotes | [KV 缓存](kv-cache.md) · [推理调度](serving.md) |
| 复习 | [原创模拟卷 C · 改动假设（附解析）](files/practice-c.md) | OpenNotes 自编 | OpenNotes | [模型并行](parallelism.md) · [算子融合](compiler.md) |
| 代码 | [PY · KV 缓存与分页开销（Python）](files/kv-budget.py) | OpenNotes 自编 | OpenNotes | [KV 缓存](kv-cache.md) |
| 考核 | [期末复习范围与课堂提示整理](https://github.com/8august8/sii-course/blob/main/courses/ai-systems/exam-scope.md) | 非官方整理 | sii-course | — |

课件与笔记按主题对应。例如课件 13 的前两节对应笔记第 14 讲。A、B、C 三卷是自编练习，每卷 30 分钟、50 分。可直接阅读或打印，卷末附参考答案与解析。

## 分讲笔记

| 讲次或专题 | 笔记 | 随堂自测 |
| --- | --- | --- |
| 01 | [从一次参数更新理解训练系统](training.md) | 若存储带宽翻倍，一步训练能否必然快一倍？ |
| 02 | [计算图与反向自动微分](autodiff.md) | 令 a = 2x，b = x²，y = a + b。取 x = 3，两条路径各贡献多少梯度？ |
| 04 | [算术强度与 Roofline 模型](roofline.md) | 一台机器峰值为 12 TFLOP/s，带宽为 600 GB/s，性能转折点在哪？ |
| 05 | [CUDA 线程如何定位数组元素](cuda.md) | 处理 513 个数，每块 256 个线程，要分配多少个块？ |
| 06 | [Warp 分支与合并访存](warp.md) | 同一个 warp 中所有线程都进入同一分支，是否发生分支发散？ |
| 07 | [NPU 分工与双缓冲](buffers.md) | 两个缓冲区能让搬运和计算完全重叠吗？ |
| 08 | [算子融合与编译优化](compiler.md) | 一次编译需 120 ms，单次运行节省 0.3 ms。第几次开始净节省时间？ |
| 09 | [分块注意力与在线归一化](attention.md) | 两个分块的局部输出为 2 和 8，统一指数尺度后的归一化分母为 3 和 1。合并后是多少？ |
| 10 | [FlashAttention 与分页 KV 缓存](kv-cache.md) | 一页放 16 个 token，序列长度 33 时需要几页？ |
| 11 | [集合通信、分片与流水线](collectives.md) | 每张卡只需要全局求和结果的不同片段，用哪种集合通信？ |
| 12 | [张量、序列与专家并行](parallelism.md) | 矩阵乘法按收缩维拆开之后，应该拼接还是相加？ |
| 13 | [大模型推理服务与调度](serving.md) | 首个 token 用 300 ms，随后 5 个 token 每个间隔 40 ms，总延迟多少？ |
| 14 | [权重量化与分块预填充](quantization.md) | 256 个 INT4 权重，每 64 个共用 2 B 的尺度，总共占多少字节？ |

编号沿用原讲次或专题次序，部分讲次暂缺。

[返回课程目录](../../README.md) · [跨课专题](../paths.md)
