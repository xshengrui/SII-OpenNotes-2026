# 变分推断与重参数化

> 比较证据下界里出现的两个 KL 散度，再用一维正态分布手算正则项和一次重参数化采样。

## 为什么 VAE 同时关心重建和 KL？

先分清两个未知量。给定一张图 x，想知道哪些潜变量 z 能产生它，这对应后验。要评价模型给这张图分配了多大概率，还得把所有 z 的贡献加起来，这一步积分往往太贵。编码器给出容易采样的近似后验 q。

![VAE 训练时，梯度怎样穿过采样？](../figures/lesson13.svg)

从一个恒等式看下界。把贝叶斯公式代进 KL 的定义，得到 $\log p_\theta(x)=\mathcal L+D_{\rm KL}(q_\phi(z\mid x)\Vert p_\theta(z\mid x))$。右边第二项非负，所以最大化 $\mathcal L$ 就在抬高证据下界。若 q 恰好等于真后验，间隙为零。

训练到底算哪一项？展开可算的部分， $\mathcal L=\mathbb E_q[\log p_\theta(x\mid z)]-D_{\rm KL}(q_\phi(z\mid x)\Vert p(z))$。第一项要求 z 足以重建输入，第二项约束它与先验的差异。此处比较的是先验，上一个式子中的间隙比较的是真后验。

算例。若 q 是均值 1、标准差 0.5 的一维正态，先验是标准正态，则需减去的 KL 散度为 $(1+0.25-1-\ln0.25)/2\approx0.818$ nat。代码若输出对数方差 ℓ，采样时乘的标准差是 $\exp(\ell/2)$。把随机性放进标准正态变量 $\epsilon$，写成 $z=\mu+\sigma\epsilon$。例如抽到 $\epsilon=-2$，就有 $z=1+0.5\times(-2)=0$。固定这次抽样值时，$z$ 对 $\mu$、$\sigma$ 的偏导分别为 1 和 −2。

## 合上笔记试一试

若近似后验恰好等于真实后验，ELBO 与对数边缘似然差多少？

<details>
<summary>展开解析</summary>

差为零。这个差等于近似后验相对真实后验的 KL 散度，和 ELBO 内相对先验的 KL 项不同。

</details>

## 延伸阅读

- 《VAE》PDF 第 8–12、28–31、35–42 页

---

[返回高级机器学习及深度学习应用](index.md) · [全部课程](../../README.md)

**配套资料**

- [↓ PDF · 11 月 25 日 · 变分推断与 VAE](https://raw.githubusercontent.com/8august8/sii-course/main/courses/advanced-machine-learning/slides/VAE.pdf) · 署名　Zengfeng Huang · sii-course
