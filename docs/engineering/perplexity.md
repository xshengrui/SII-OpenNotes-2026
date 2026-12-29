# 下一词预测与困惑度

> 用三个词元的条件概率算出困惑度，再看切词方式和评分范围为什么会影响比较结果。

## 怎样把下一词的预测概率换成困惑度？

评价一段已有文本。每个位置先把前面的真实文本交给模型，只取它分给实际下一个 token 的概率。即使模型最想选的是另一个词，仍然记录真实词的概率。这样就能比较模型给同一段文本分配了多大的概率。

![下一词预测怎样变成困惑度？](../figures/lesson10.svg)

手算一次。三个条件概率的乘积是 1/64。整段负对数概率是 6 bit，平均每个位置 2 bit，困惑度为 $2^{6/3}=4$。若改用自然对数，先对负对数概率求平均，再取指数，结果仍为 4。这里的 4 是等效的不确定性，每一步候选词的真实数量可能远大于 4。

什么时候可以比较？尽量固定文本、切词方式、上下文长度及计分位置。切词不同会改变分母和每次预测的单位。困惑度本身只衡量模型给真实后续的概率，无法单独证明它能正确调用工具、满足任务要求或预先设计了多少步推理。

接到提示工程。补充背景会改变模型看到的条件，评分规则决定最终检查什么。比如让模型提取课件页码，生成一段通顺的话和找对那一页需要分别检查。

## 合上笔记试一试

若每一步模型都给真实词元 1/4 的概率，困惑度是多少？

<details>
<summary>展开解析</summary>

4。平均负对数似然为 ln 4，取指数得到 4。使用不同切词方案时不能直接比较这个数字。

</details>

## 延伸阅读

- [困惑度的定义与上下文窗口](https://huggingface.co/docs/transformers/perplexity)

- [AI 工程学 · 语言模型与提示工程](https://visionary-laboratory.github.io/ai-engineering-course/agent-development/lectures/02-prompt-engineering)

---

[返回AI 工程学](index.md) · [全部课程](../../README.md)

**配套资料**

- [↓ PPTX · 智能体 02 · 大语言模型与提示工程](https://visionary-laboratory.github.io/ai-engineering-course/courseware/agent-development/lecture2.pptx) · 署名　未核实 · AI 工程学课程组
