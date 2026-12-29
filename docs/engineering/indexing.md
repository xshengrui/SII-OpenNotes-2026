# 线程坐标与矩阵下标

> 给 10 个元素分配线程，再把一维下标扩展到矩阵，找出哪些线程不能读写数组。

## 从线程坐标找到它负责的那个数

先把线程编号写在纸上。目标是逐个计算 C[i]=A[i]+B[i]。每个线程都执行相同的一段程序，但能读到自己的块编号和块内编号。下图故意使用很小的线程块，这样每一个下标都可以手算。

![10 个元素，为什么启动了 12 个线程？](../figures/lesson25.svg)

为什么乘的是 blockDim.x？前面每个完整块都占了 blockDim.x 个位置。第 2 号块内的第 1 号线程，全局下标为 $2\times4+1=9$。如果错乘 gridDim.x，就会得到 7，与其他线程的任务重叠。gridDim.x 数块，blockDim.x 数每块的线程。

末尾为什么多出两个线程？所需块数是 $\lceil N/B\rceil$。当 N=10、B=4 时，向下取整只会启动两块，最后两个元素就漏了。向上取整保证完整覆盖，再让下标小于 N 的线程进行读写。程序通过结果检查后，再分别看核函数耗时、数据传输耗时和端到端耗时。

升级到矩阵。分别沿 x、y 方向计算列号 col 和行号 row。行优先连续存储时，下标是 row×列数+col。例如 3 行 5 列的矩阵中，第 2 行第 4 列按零起始编号是第 14 号元素。行与列都要单独检查边界。

## 合上笔记试一试

行优先的紧密矩阵有 10 列，零起点坐标第 2 行第 3 列对应哪个线性下标？

<details>
<summary>展开解析</summary>

2 × 10 + 3 = 23。若每行实际跨度包含额外填充，必须使用实际跨度。

</details>

## 延伸阅读

- [配套讲义 05 · CUDA 编程入门](https://visionary-laboratory.github.io/parallel-computing-course/lectures/05-cuda-introduction/)

---

[返回AI 工程学](index.md) · [全部课程](../../README.md)

**配套资料**

- [↓ PDF · 并行计算 02 · 并行硬件与执行模型](https://visionary-laboratory.github.io/ai-engineering-course/courseware/parallel-computing/02-execution-models.pdf) · 署名　未核实 · AI 工程学课程组
- [↓ PDF · 并行计算 03 · CUDA 编程入门（上）](https://visionary-laboratory.github.io/ai-engineering-course/courseware/parallel-computing/05-cuda-introduction.pdf) · 署名　未核实 · AI 工程学课程组
- [并行计算 · 性能模型、CUDA 与 GPU 实践](https://visionary-laboratory.github.io/ai-engineering-course/parallel-computing/) · 署名　未核实 · AI 工程学课程组
