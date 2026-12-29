# 矩阵转置、分块 GEMM 与算子优化

> 给共享内存中的一行多留一个位置，为什么能减少冲突？再把矩阵乘法切成两段，数清哪些输入能复用。

## 矩阵转置为什么要写成 32 行 33 列？

先识别两个不同的瓶颈。行优先矩阵做转置，若相邻线程连续读输入的一行，就会跨行写输出的一列。把一小块数据暂存到共享内存，等同一块的线程都写完，再交换坐标读取，让写回全局内存的地址也尽量连续。接下来才轮到处理共享内存内部的排队。

![共享内存每行多留一格，为什么能避免冲突？](../figures/lesson20.svg)

用余数看冲突。设行跨度是 S 个 32 位字，线程 r 读第 r 行的同一列 c。在图中的布局下，bank 编号为 $(rS+c)\bmod32$。S=32 时，不同行落在同一 bank 的不同地址。S=33 时，余数是 $(r+c)\bmod32$，32 个线程刚好分散到 32 个 bank。

代价有多大？真正转置的仍是 32×32 个数，每行尾部多留一个 float，额外消耗 $32\times4=128$ 字节。多留两列未必更好，S=34 时余数每次跳 2，只能走遍 16 个 bank。若多个线程读同一个字还可能广播，和同一 bank 的不同地址要分开看。

为什么没有快 32 倍？这里优化了共享内存的特定读法，其他阶段还包括全局内存传输、同步和指令执行。对照讲义的四版实验，先比普通复制与朴素转置，再比共享内存版与填充版。每次只改一个条件，才能判断收益来自哪一步。

## 分块 GEMM 如何复用输入？

计算矩阵乘法 C = A·B 时，A 的一行可用于多个输出列，B 的一列可用于多个输出行。让同一线程块负责一小片输出，就有机会把这些输入放进共享内存供多个线程复用。

![把两个小矩阵沿公共维分成两段，用两个部分和算出结果矩阵](../figures/gemm-parts.svg)

把蓝色两列与蓝色两行相乘，得到第一份部分和。橙色部分重复相同操作，最后将两份部分和逐项相加。

$$
\begin{pmatrix}1&2\\2&0\end{pmatrix}
+\begin{pmatrix}3&4\\1&1\end{pmatrix}
=\begin{pmatrix}4&6\\3&1\end{pmatrix}.
$$

左上角和右上角共用 A 的第一行，左上角和左下角共用 B 的第一列。若四个输出分别独立地从全局内存读两条长度为 4 的向量，需要发起 32 次标量读取。若把每个不同的输入只装入共享内存一次，就只需从全局读 16 个数。这个计算忽略缓存命中，实际显存事务数还要看合并访存。

## 合上笔记试一试

32 个 bank、每次访问一个 32 位字。若行跨度为 34 个字，同一列的 32 行会用几个 bank？

<details>
<summary>展开解析</summary>

16 个。步长 34 对 32 取模为 2，走 16 步就回到起点。在访问不同地址时会形成两路冲突。

</details>

## 延伸阅读

- [配套讲义 06 · 转置与共享内存](https://visionary-laboratory.github.io/parallel-computing-course/lectures/06-memory-hierarchy/)

- [07 · CUDA 基础算子](https://visionary-laboratory.github.io/parallel-computing-course/lectures/07-parallel-primitives/)

---

[返回AI 工程学](index.md) · [全部课程](../../README.md)

**配套资料**

- [↓ PDF · 并行计算 04 · CUDA 编程入门（下）](https://visionary-laboratory.github.io/ai-engineering-course/courseware/parallel-computing/06-memory-hierarchy.pdf) · 署名　未核实 · AI 工程学课程组
- [↓ PDF · 并行计算 05 · FlashAttention](https://visionary-laboratory.github.io/ai-engineering-course/courseware/parallel-computing/10-flash-attention.pdf) · 署名　未核实 · AI 工程学课程组
- [↓ PDF · 并行计算 06 · 3D Gaussian Splatting](https://visionary-laboratory.github.io/ai-engineering-course/courseware/parallel-computing/11-gaussian-splatting.pdf) · 署名　未核实 · AI 工程学课程组
