"""数值计算第 4 讲 · 欧拉法的步长与稳定性（ode.md）

python3 ode-stability.py --decay 5 --step 0.45
python3 ode-stability.py --decay 1 --step 0.2 --steps 5

求解 y' = -k y，y(0) = 1。输入衰减率 k、固定步长 h 与步数 N。
用 h = 0.35、0.4、0.45 比较 k = 5 时的振幅。若比较终点误差，应固定 N × h。
"""

import argparse
import math


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    parser.add_argument("--decay", type=float, default=5.0, help="衰减率 k")
    parser.add_argument("--step", type=float, default=0.45, help="步长 h")
    parser.add_argument("--steps", type=int, default=8, help="步数 N")
    args = parser.parse_args()
    k, h = args.decay, args.step
    if k <= 0 or h <= 0 or args.steps <= 0 or not math.isfinite(k * h):
        parser.error("衰减率、步长和步数须为正，k × h 须为有限数")

    forward = 1 - k * h
    backward = 1 / (1 + k * h)
    print(f"显式因子 {forward:.8g}，隐式因子 {backward:.8g}，显式衰减要求 h < {2 / k:.8g}")
    print("  n         t         精确解       显式欧拉       隐式欧拉")
    explicit = implicit = 1.0
    for n in range(args.steps + 1):
        t = n * h
        print(f"{n:3} {t:9.5g} {math.exp(-k * t):14.7g} {explicit:14.7g} {implicit:14.7g}")
        explicit *= forward
        implicit *= backward


if __name__ == "__main__":
    main()
