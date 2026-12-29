# 偏微分方程数值解

用物理约束理解神经网络，用神经网络逼近方程的解。

[孙琪老师的课程仓库](https://github.com/q1sun/Tutorial-AI4SC-SC4AI)提供本学期四讲的原件。下表按 PDF 首页记录署名。第一讲最优控制讲义标有「Do not distribute」，请到原目录阅读，勿转载。Notebook 如需图片等配套文件，请打开对应代码目录。

[返回总目录](../../README.md) · [分讲笔记](#分讲笔记) · [作业与考试](../calendar.md)

## 课程资料

| 类型 | 资料 | 署名或主讲 | 来源 | 关联笔记 |
| --- | --- | --- | --- | --- |
| 课件 | [↓ PDF · 第 1 讲 · 残差网络与神经微分方程](https://raw.githubusercontent.com/q1sun/Tutorial-AI4SC-SC4AI/main/Lect4-SC4AI-神经微分方程最优控制问题/0.%20课堂讲义/残差网络与神经微分方程.pdf) | 孙琪 | 孙琪课程仓库 | [神经微分方程](neural-ode.md) |
| 课件 | [↓ PDF · 第 1 讲 · 常微分方程数值解](https://raw.githubusercontent.com/q1sun/Tutorial-AI4SC-SC4AI/main/Lect4-SC4AI-神经微分方程最优控制问题/0.%20课堂讲义/常微分方程数值解.pdf) | 未核实 | 孙琪课程仓库 | [神经微分方程](neural-ode.md) |
| 课件 | [原目录 · 第 1 讲 · 残差网络、神经微分方程与最优控制](https://github.com/q1sun/Tutorial-AI4SC-SC4AI/tree/main/Lect4-SC4AI-神经微分方程最优控制问题/0.%20课堂讲义) | 目录 | 孙琪课程仓库 | [神经微分方程](neural-ode.md) |
| 代码 | [↓ IPYNB · 第 1 讲 · 拟合动力系统 · 示例](https://raw.githubusercontent.com/q1sun/Tutorial-AI4SC-SC4AI/main/Lect4-SC4AI-神经微分方程最优控制问题/1.%20JupyterNotebook-Neural-ODE/1.%20神经微分方程拟合动力系统.ipynb) | 未核实 | 孙琪课程仓库 | [动力系统](neural-ode.md) |
| 代码 | [代码目录 · 神经微分方程 · 动力系统拟合与二分类](https://github.com/q1sun/Tutorial-AI4SC-SC4AI/tree/main/Lect4-SC4AI-神经微分方程最优控制问题/1.%20JupyterNotebook-Neural-ODE) | 目录 | 孙琪课程仓库 | [动力系统](neural-ode.md) |
| 课件 | [↓ PDF · 第 2 讲 · 阻尼简谐运动 · 手写讲义](https://raw.githubusercontent.com/q1sun/Tutorial-AI4SC-SC4AI/main/Lect8-AI4SC-机器学习求解简谐振动问题/0.%20课堂讲义/手写笔记-阻尼简谐运动.pdf) | 未核实 | 孙琪课程仓库 | [阻尼振动](oscillator.md) |
| 代码 | [↓ IPYNB · 第 2 讲 · PINN 求解简谐运动 · 2024 秋学生版](https://raw.githubusercontent.com/q1sun/Tutorial-AI4SC-SC4AI/main/Lect8-AI4SC-机器学习求解简谐振动问题/1.%20JupyterNotebook-Harmonic-Oscillator/2-2.%20物理信息神经网络-简谐运动-学生.ipynb) | 孙琪 | 孙琪课程仓库 | [参数反演](oscillator.md) |
| 代码 | [代码目录 · 简谐振动 · 数据驱动、PINN 示例与学生版](https://github.com/q1sun/Tutorial-AI4SC-SC4AI/tree/main/Lect8-AI4SC-机器学习求解简谐振动问题/1.%20JupyterNotebook-Harmonic-Oscillator) | 目录 | 孙琪课程仓库 | [参数反演](oscillator.md) |
| 课件 | [↓ PDF · 第 3 讲 · 双曲守恒律 · 手写讲义](https://raw.githubusercontent.com/q1sun/Tutorial-AI4SC-SC4AI/main/Lect1-AI4SC-守恒律方程的机器学习解法/0.%20课堂讲义/0.%20双曲守恒律方程的机器学习解法.pdf) | 孙琪 | 孙琪课程仓库 | [双曲守恒律](traffic.md) |
| 课件 | [↓ PDF · 第 3 讲 · 双曲守恒律 · 升维学习](https://raw.githubusercontent.com/q1sun/Tutorial-AI4SC-SC4AI/main/Lect1-AI4SC-守恒律方程的机器学习解法/0.%20课堂讲义/1.%20slides-LELM-HCLs.pdf) | Qi Sun | 孙琪课程仓库 | [双曲守恒律](traffic.md) |
| 代码 | [↓ IPYNB · 第 3 讲 · LWR 交通流 · 未知激波位置学生版](https://raw.githubusercontent.com/q1sun/Tutorial-AI4SC-SC4AI/main/Lect1-AI4SC-守恒律方程的机器学习解法/1.%20JupyterNotebook-Traffic-Jam/LWR%20方程%20-%20交通堵塞%20-%20学生（激波位置未知）.ipynb) | 未核实 | 孙琪课程仓库 | [交通激波](traffic.md) |
| 代码 | [代码目录 · LWR 交通流 · 已知和未知激波位置](https://github.com/q1sun/Tutorial-AI4SC-SC4AI/tree/main/Lect1-AI4SC-守恒律方程的机器学习解法/1.%20JupyterNotebook-Traffic-Jam) | 目录 | 孙琪课程仓库 | [交通激波](traffic.md) |
| 课件 | [↓ PDF · 第 4 讲 · 椭圆型方程 · 手写讲义](https://raw.githubusercontent.com/q1sun/Tutorial-AI4SC-SC4AI/main/Lect2-AI4SC-椭圆型方程的算子学习方法/0.%20课堂讲义/椭圆型方程的算子学习方法.pdf) | 孙琪 | 孙琪课程仓库 | [椭圆型方程](green.md) |
| 课件 | [↓ PDF · 第 4 讲 · 格林函数 · 奇异性编码](https://raw.githubusercontent.com/q1sun/Tutorial-AI4SC-SC4AI/main/Lect2-AI4SC-椭圆型方程的算子学习方法/0.%20课堂讲义/1.%20slides-SgEncd-Green%27s-Fcns.pdf) | Qi Sun | 孙琪课程仓库 | [椭圆型方程](green.md) |
| 代码 | [↓ IPYNB · 第 4 讲 · 格林函数快速求解器 · 学生版](https://raw.githubusercontent.com/q1sun/Tutorial-AI4SC-SC4AI/main/Lect2-AI4SC-椭圆型方程的算子学习方法/1.%20JupyterNotebook-Green_Function/基于格林函数的椭圆型方程快速求解器%20-%20学生.ipynb) | 未核实 | 孙琪课程仓库 | [格林函数](green.md) |
| 代码 | [代码目录 · 格林函数 · 椭圆型方程快速求解器](https://github.com/q1sun/Tutorial-AI4SC-SC4AI/tree/main/Lect2-AI4SC-椭圆型方程的算子学习方法/1.%20JupyterNotebook-Green_Function) | 目录 | 孙琪课程仓库 | [格林函数](green.md) |
| 作业 | [项目选题、组队、Notebook 提交与评分标准](https://github.com/q1sun/Tutorial-AI4SC-SC4AI#作业要求) | 课程说明 | 孙琪课程仓库 | — |
| 考核 | [期末考试安排与项目分值占比](https://github.com/8august8/sii-course/tree/main/courses/pde-numerical-methods#考核) | 非官方整理 | sii-course | — |

讲次按本学期授课顺序排列，依次对应教师仓库的 Lect4、Lect8、Lect1、Lect2。

## 分讲笔记

第 3、4 讲是按教师公开讲义与示例程序编写的预习笔记。

| 讲次或专题 | 笔记 | 随堂自测 |
| --- | --- | --- |
| 01 | [从残差网络到神经微分方程](neural-ode.md) | 解析解衰减，数值解却发散。先检查什么？ |
| 02 | [阻尼振动与 PINN 参数反演](oscillator.md) | 自由振动中，把质量、阻尼和刚度同时翻倍，位移是否改变？ |
| 03 | [双曲守恒律与交通激波](traffic.md) | 归一化流量 f(u) = u(1−u)，左密度为 0.25，右密度为 1，激波速度为多少？ |
| 04 | [椭圆型方程与格林函数](green.md) | 对于 −u″ = 2、两端零位移的单位长度弦，中点位移是多少？ |

[返回课程目录](../../README.md) · [跨课专题](../paths.md)
