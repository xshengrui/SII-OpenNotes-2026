# 判别模型和生成模型

> 同一件带标记的产品更可能来自哪台机器？从这个分类问题看清生成模型还需要哪些信息。

## 从分类问题出发

把一个样本的特征记为 $x$，类别记为 $y$。判别路线可以直接学习 $p(y\mid x)$。生成路线可以先描述每类内部的特征分布 $p(x\mid y)$，结合类别先验 $p(y)$ 得到联合分布，再用贝叶斯公式分类。

$$
p(y\mid x)=\frac{p(x\mid y)p(y)}{\sum_c p(x\mid c)p(c)}.
$$

## 算一算先验如何改变判断

有两台机器 A、B。产品中 80% 来自 A，20% 来自 B。A 的产品有 10% 带某种标记，B 的产品有 30% 带标记。抽到带标记的产品，直觉会偏向 B，因为那台机器更容易产生标记。

设总共 1000 件。A 的 800 件中约 80 件有标记，B 的 200 件中约 60 件有标记。已知有标记，来自 A 的后验概率是 $80/(80+60)=4/7$。更大的先验抵消了较低的标记概率。

## 能分类就能生成吗？

仅知道后验，通常还缺少输入的边缘分布，不能唯一恢复联合分布。若想模拟完整产品，可以先按先验抽机器，再按该机器的条件分布抽特征。另一类生成模型直接把随机噪声变成样本，可以采样，却未必能方便地写出归一化密度。

## 合上笔记试一试

已知不同类别的先验和类条件密度，能否做分类？

<details>
<summary>展开解析</summary>

能。分别计算先验乘类条件密度，归一化得到后验。如果只求最大后验类别，公共分母可以省略。

</details>

## 延伸阅读

- [AI 工程学 · 模型基础](https://visionary-laboratory.github.io/ai-engineering-course/model-foundations/lectures/06-generative)

---

[返回AI 工程学](index.md) · [全部课程](../../README.md)

**配套资料**

- [↓ PDF · 模型原理 06 · 生成模型 I](https://visionary-laboratory.github.io/ai-engineering-course/courseware/model-foundations/Part%20I-Generative.pdf) · 主讲 张少锋 · AI 工程学课程组
