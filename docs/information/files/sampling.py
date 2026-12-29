"""信息科学理论第 12 讲 · 采样与混叠实验（sampling.md）

下载后在解压目录运行，生成的数据保留在仓库外。
python3 sampling.py > samples.csv
python3 sampling.py --rate 20 > samples-20.csv
python3 sampling.py --rate 12 --freqs 3 9

从 t = 0 开始等间隔采样两个单位振幅、零初相的余弦，频率均以整数 Hz 输入。
默认每秒采 10 次，输出第一秒 [0, 1) 内的样本。CSV 的最后一列是两者的绝对差。
"""

import argparse
import csv
import math
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    parser.add_argument("--rate", type=int, default=10, help="采样率")
    parser.add_argument("--freqs", type=int, nargs=2, default=(2, 8), help="两个信号频率")
    parser.add_argument("--count", type=int, help="指定采样点数，默认等于采样率")
    args = parser.parse_args()
    if args.rate <= 0 or min(args.freqs) < 0 or (args.count is not None and args.count <= 0):
        parser.error("采样率和点数须为正，信号频率须非负")

    def sample(freq, n):
        # 整圈不影响余弦值，半圈以后用对称性折回，避免混叠样本出现浮点尾差。
        phase = (freq * n) % args.rate
        return math.cos(math.tau * (min(phase, args.rate - phase) / args.rate))

    a, b = args.freqs
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["n", "time_s", f"a_{a}Hz", f"b_{b}Hz", "abs_diff"])
    for n in range(args.count or args.rate):
        x, y = sample(a, n), sample(b, n)
        writer.writerow([n, n / args.rate, x, y, abs(x - y)])


if __name__ == "__main__":
    main()
