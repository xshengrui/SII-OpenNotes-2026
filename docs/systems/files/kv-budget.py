"""人工智能系统第 10 讲 · KV 缓存与分页开销（kv-cache.md）

python3 kv-budget.py
python3 kv-budget.py 33 16 --page 16 --kv-heads 8

每个位置参数是一条独立请求的 token 数。默认按笔记中 32 层、8 个 KV 头、
每头 128 维、每元素 2 字节的模型估算。GQA 填 KV 头数，查询头数不参与计算。
每条请求单独分配整页。忽略前缀共享、页表、跨卡复制及其他显存开销。
"""

import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    parser.add_argument("lengths", nargs="*", type=int, default=[2048], help="各请求长度，默认 2048")
    parser.add_argument("--layers", type=int, default=32, help="层数")
    parser.add_argument("--kv-heads", type=int, default=8, help="每层 KV 头数")
    parser.add_argument("--dim", type=int, default=128, help="每头维度")
    parser.add_argument("--bytes", type=int, default=2, help="每元素字节数")
    parser.add_argument("--page", type=int, default=16, help="每页容纳的 token 数")
    args = parser.parse_args()
    if min(args.layers, args.kv_heads, args.dim, args.bytes, args.page, *args.lengths) < 1:
        parser.error("所有参数都应为正整数")

    per_token = 2 * args.layers * args.kv_heads * args.dim * args.bytes  # K 和 V 各一份
    used = sum(args.lengths)
    pages = sum((length + args.page - 1) // args.page for length in args.lengths)
    allocated = pages * args.page
    print(f"每 token {per_token} B，共 {len(args.lengths)} 条请求，分配 {pages} 页")
    for label, count in [("有效", used), ("分配", allocated), ("尾页空闲", allocated - used)]:
        size = count * per_token
        print(f"{label}  {count} 个位置  {size} B  ({size / 2**20:.4f} MiB)")


if __name__ == "__main__":
    main()
