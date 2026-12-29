# 并行加速的上限

> 把 100 毫秒拆成三段，算清核函数提速 8 倍后，整项任务还要等多久。

## 核函数快 8 倍，用户为什么只感觉快了 3 倍多？

假设一项任务按顺序经历准备、矩阵乘法、收尾三个阶段，分别耗时 10、80、10 ms。原来矩阵乘法占总时间的 80%。核函数提速 8 倍后，乘法只用 10 ms，仍要加上前后两段的 20 ms，用户共等 30 ms。

![只加速矩阵乘法，整条流程能快多少？](../figures/lesson28.svg)

从时间轴推出 Amdahl 定律。设可优化部分占原耗时的 f，这部分加速 s 倍，新的总时间相对原来是 $(1-f)+f/s$。整体加速比就是倒数。取 f=0.8、s=8 得 $1/(0.2+0.8/8)=3.33$。若继续把 s 提到 16，总时间为 25 ms，相对 30 ms 的版本，加速比为 1.2。

下一步该优化哪里？假设固定开销能从 20 ms 减到 10 ms，同时保留已经优化好的 10 ms 乘法。总时间变成 20 ms，比继续把矩阵乘法再提速一倍省时更多。先找新的瓶颈，再决定把精力花在哪里。

在一个算子内部也要算两笔账。算术强度等于运算量除以从目标存储层搬运的字节数。乘以该层带宽得到一个算力上限，再与硬件计算峰值取较小者。这是 Roofline 模型的上界。若搬运受限，减少重复读取通常比继续增加计算单元更值得试。

## 合上笔记试一试

若程序有 25% 的时间无法加速，固定工作量下总加速比最多是多少？

<details>
<summary>展开解析</summary>

最多趋近 4 倍。即便其余 75% 瞬间完成，仍须支付四分之一的原始耗时。

</details>

## 延伸阅读

- [配套讲义 01 · 并行基础与性能模型](https://visionary-laboratory.github.io/parallel-computing-course/lectures/01-introduction/)

- [02 · 硬件与执行模型](https://visionary-laboratory.github.io/parallel-computing-course/lectures/02-execution-models/)

---

[返回AI 工程学](index.md) · [全部课程](../../README.md)

**配套资料**

- [↓ PDF · 并行计算 01 · 并行基础与性能模型](https://visionary-laboratory.github.io/ai-engineering-course/courseware/parallel-computing/01-introduction.pdf) · 署名　未核实 · AI 工程学课程组
- [并行计算 · 性能模型、CUDA 与 GPU 实践](https://visionary-laboratory.github.io/ai-engineering-course/parallel-computing/) · 署名　未核实 · AI 工程学课程组
