# 模式崩塌与 InfoGAN

> 生成器反复画出同一类图，单看一张很难发现。用一个二元潜变量算出 InfoGAN 的互信息下界，看看它能鼓励什么。

## 从模式崩塌到 InfoGAN 的互信息下界

为什么单看一张图不够？判别器判断当前样本像不像真的，生成器可能反复输出同一种很逼真的图。拿一批不同的随机输入，检查生成结果覆盖了哪些真实模式，才能看到多样性怎样丢失。

![生成得逼真，为什么仍可能只会画一种？](../figures/lesson3.svg)

给潜变量分工。让 z 提供一般随机性，c 表示想保留的信息。比如 c 是等概率的两种笔画粗细，目标是看到生成图 $X=G(z,c)$ 后仍能猜回 c。用自然对数时 $I(c;X)=H(c)+\mathbb E\log p(c\mid X)$。困难在于生成过程给了样本，却没有直接给出这个后验。

把难算的项换成能训练的项。用辅助网络 Q 从图像预测 c。把 $\log Q(c\mid X)$ 加一次再减一次，得到 $I(c;X)=H(c)+\mathbb E\log Q(c\mid X)+\mathbb E_X D_{\rm KL}(p(c\mid X)\Vert Q(c\mid X))$。最后一项非负，去掉它得到可优化的下界。

代一个数。二元等概率的 c 有熵 ln 2。若 Q 每次给正确值 0.8 的概率，下界是 $\ln2+\ln0.8=\ln1.6\approx0.470$ nat。若 Q 每次对两类都给出 0.5 的概率，下界是 0。提高下界鼓励输出携带 c 的信息，但没有保证 c 恰好对应人想要的语义，也没有保证覆盖全部真实模式。

和 VAE 一起看。两者都引入了可计算的分布，再靠 KL 非负得到下界。InfoGAN 要保留潜变量的信息，VAE 则为观测数据的对数似然构造下界。

## 合上笔记试一试

样本单张很清晰却总是同一类，单看保真度漏了什么？

<details>
<summary>展开解析</summary>

漏掉了分布覆盖度。可以按类别检查生成频率与类内多样性，同时检验潜变量是否真正改变输出。

</details>

## 延伸阅读

- [InfoGAN 原论文第 3–4 节](https://arxiv.org/abs/1606.03657)

---

[返回高级机器学习及深度学习应用](index.md) · [全部课程](../../README.md)

**配套资料**

- [↓ PDF · 12 月 9 日 · 生成对抗网络 GAN](https://raw.githubusercontent.com/8august8/sii-course/main/courses/advanced-machine-learning/slides/classGAN.pdf) · 署名　未核实 · sii-course
