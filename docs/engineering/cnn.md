# 卷积的形状、参数与感受野

> 从一条竖边出发，手算卷积输出、参数量和两层卷积的感受野。

## 一张图为什么能用同一个卷积核反复扫描？

把一张灰度图片切成很多重叠的小窗口。在每个窗口上，都用同一组权重做点积。窗口内相邻的像素彼此关联，而一条竖边移到别处通常仍是一条竖边。卷积把这两个假设分别写成局部连接和权重共享。

以一个水平方向的差分核为例。把窗口左列都乘 −1，右列都乘 1，中间一列乘 0。若左列的值全为 2，右列全为 5，输出就是 $3(5-2)=9$。把左右对换，输出变成 −9。相同的计算在不同位置给出边缘的位置和方向。

## 先数窗口，再数参数

输入边长 $n$，每侧补 $p$ 个零，核宽 $k$，步长 $s$，膨胀率为 1。最左窗口放下后还剩 $n+2p-k$ 格可移动，所以输出长度为

$$
\left\lfloor\frac{n+2p-k}{s}\right\rfloor+1.
$$

输入为 32 × 32 × 3，用 16 个 3 × 3 的核、步长 2、填充 1。每轴能放 16 个窗口，输出为 16 × 16 × 16。每个核跨越全部输入通道，每个输出通道用 27 个权重加一个偏置。于是共 448 个参数，却有 4096 个输出值。

## 两层小核能看到什么

步长均为 1 且不使用膨胀时，第一层的一个点依赖 3 × 3 个输入。下一层再看相邻 3 × 3 个点，其覆盖范围合起来是 5 × 5。比较两层 3 × 3 与一层 5 × 5 时，还要考虑中间通道数和非线性，感受野相同不保证函数等价。

## 合上笔记试一试

输入 3 通道，输出 8 通道，卷积核 3 × 3，含偏置的普通卷积有多少参数？

<details>
<summary>展开解析</summary>

每个输出通道有 27 个权重和 1 个偏置，合计 8 × 28 = 224。空间大小不改变权重数。

</details>

## 延伸阅读

- [AI 工程学 · 模型基础](https://visionary-laboratory.github.io/ai-engineering-course/model-foundations/lectures/02-cnns)

---

[返回AI 工程学](index.md) · [全部课程](../../README.md)

**配套资料**

- [↓ PDF · 模型原理 02 · 卷积神经网络与图像识别](https://visionary-laboratory.github.io/ai-engineering-course/courseware/model-foundations/CNNs%20and%20Image%20Recognition.pdf) · 主讲 杨学 · AI 工程学课程组
- [CNN 编程练习](https://visionary-laboratory.github.io/ai-engineering-course/model-foundations/lectures/02-cnns#topic-119) · 署名　未核实 · AI 工程学课程组
