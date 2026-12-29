# 扩散模型中的三个方差

> 用两步加噪分别算出单步方差、累计方差和条件后验方差，再辨认采样公式里的两种噪声。

## DDPM 的三个方差和一条采样公式

先统一字母。下面沿用常见的 DDPM 记号，单步加噪方差是 $\beta_t$， $\alpha_t=1-\beta_t$， $\bar\alpha_t=\prod_{s=1}^t\alpha_s$。

![扩散模型中的三个方差，分别在问什么？](../figures/lesson8.svg)

先算前向。每一步把信号乘以 $\sqrt{\alpha_t}$，再加上方差为 $\beta_t$ 的独立零均值高斯噪声。取 $\alpha_1=0.9,\ \alpha_2=0.8$，令 $\epsilon$ 为标准正态噪声。两步后信号的系数是 $\sqrt{\alpha_1\alpha_2}$。两次独立噪声相加时，第一次的方差已经被第二步缩小，所以总方差为 $0.8\times0.1+0.2=0.28$。于是可直接抽 $x_t=\sqrt{\bar\alpha_t}x_0+\sqrt{1-\bar\alpha_t}\epsilon$，其中 $\epsilon$ 服从标准正态分布。训练无需从第 1 步逐步模拟。

再算后验。当 $t\ge2$，知道原图和当前图时，把 $q(x_t\mid x_{t-1})$ 与 $q(x_{t-1}\mid x_0)$ 相乘。关于中间态的二次项系数给出精度 $1/\tilde\beta_t=\alpha_t/\beta_t+1/(1-\bar\alpha_{t-1})$。取倒数就得到 $\tilde\beta_t=\beta_t(1-\bar\alpha_{t-1})/(1-\bar\alpha_t)$。图中精度等于 4+10，故方差是 1/14。

训练在学什么？负 ELBO 分成终点先验匹配、中间各步后验与反向模型的 KL、最后一步重建。固定方差后，中间的 KL 可化为加权噪声预测误差。简化目标把权重设为 1，训练时让网络从含噪输入和时间预测从 $x_0$ 直接得到 $x_t$ 时的合成噪声 $\epsilon$。

生成时怎么走？先抽标准高斯，再从 T 倒着走。用 $\mu_\theta=(x_t-\beta_t\epsilon_\theta(x_t,t)/\sqrt{1-\bar\alpha_t})/\sqrt{\alpha_t}$，取 $x_{t-1}=\mu_\theta+\sigma_t z$。常见选择之一是 $\sigma_t^2=\tilde\beta_t$，最后一步令 z=0。这里 z 是本步新抽的噪声，与网络预测的噪声作用不同。

## 合上笔记试一试

每一步保留系数 α 都是 0.9，两步后原始信号的系数是多少？

<details>
<summary>展开解析</summary>

两个 α 相乘为 0.81，开平方才是信号系数 0.9。累计噪声方差为 1 − 0.81 = 0.19。

</details>

## 延伸阅读

- 《Diffusion1》PDF 第 25–38、41–44 页

---

[返回高级机器学习及深度学习应用](index.md) · [全部课程](../../README.md)

**配套资料**

- [↓ PDF · 12 月 2 日 · 扩散模型与 DDPM](https://raw.githubusercontent.com/8august8/sii-course/main/courses/advanced-machine-learning/slides/Diffusion1.pdf) · 署名　Zengfeng Huang · sii-course
