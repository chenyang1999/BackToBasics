"""投机解码的两个小实验。Python 3.8+，只用标准库，直接运行即可。

实验 1 用查表模拟模型的 top-1 输出，展示一轮生成的下标和截断规则。
实验 2 抽样验证一个位置的概率校正。这里没有加载模型或测量 GPU 性能。
"""
from collections import Counter
from random import Random


def greedy_step(prefix, draft_next, target_forward, k):
    """无缓存、无 EOS 的一轮贪心解码。输入和返回值均为 token 列表。"""
    assert prefix and k > 0
    draft = []
    for _ in range(k):                         # 小模型串行走 k 步
        draft.append(draft_next(prefix + draft))

    # 大模型仅调用一次。第 j 行用输入的第 0..j 个 token 预测第 j+1 个。
    predictions = target_forward(prefix + draft)
    checks = predictions[len(prefix) - 1:]    # k 个验收位置，再加 1 个额外位置
    assert len(checks) == k + 1
    for i, token in enumerate(draft):
        if token != checks[i]:
            return draft[:i] + [checks[i]]    # 后续预测基于错误前缀，全部舍弃
    return draft + [checks[-1]]               # 草稿全对，额外输出 1 个


def poem_demo():
    # 教学用假设，每字（含标点）一个 token。键是该位置能看到的完整前缀。
    table = {"床": "前", "床前": "明", "床前明": "月", "床前明月": "光",
             "床前明月光": "，", "床前明月光，": "疑",
             "床前明月亮": "，", "床前明月亮，": "照",
             "床前一": "盏", "床前一盏": "灯", "床前一盏灯": "，", "床前一盏灯，": "照"}

    def target_forward(tokens):
        # 这里只模拟每个位置的输出。真实 Transformer 在同一次前向里并行计算这些行。
        return [table["".join(tokens[:j+1])] for j in range(len(tokens))]

    prefix = list("床前")
    for guess, expected in [("明月亮，", "明月光"), ("明月光，", "明月光，疑"), ("一盏灯，", "明")]:
        def draft_next(tokens):
            return guess[len(tokens) - len(prefix)]

        result = greedy_step(prefix, draft_next, target_forward, len(guess))
        assert "".join(result) == expected
        print(f"草稿「{guess}」  →  本轮新增「{''.join(result)}」  共 {len(result)} 个 token")


def sample_one(p, q, rng, *, wrong=False):
    """在同一个前缀下，p、q 是同一词表上归一化后的目标分布和草稿分布。"""
    ids = range(len(p))
    x = rng.choices(ids, weights=q)[0]        # 从 q 抽到的候选必有 q[x] > 0
    if rng.random() < min(1.0, p[x] / q[x]):
        return x
    # 仅为对照实验保留错误分支。choices 会自动对权重归一化。
    weights = p if wrong else [max(pi - qi, 0.0) for pi, qi in zip(p, q)]
    return rng.choices(ids, weights=weights)[0]


def sampling_demo(n=100_000):
    p = (0.2, 0.5, 0.3)
    q = (0.6, 0.3, 0.1)
    print(f"\n每种方法各抽 {n:,} 次，按 A、B、C 排列")
    print("大模型目标分布       20.00%  50.00%  30.00%")
    for wrong, label in [(False, "残差重采样（正确）"), (True, "直接抽 p（错误）  ")]:
        rng = Random(42)
        counts = Counter(sample_one(p, q, rng, wrong=wrong) for _ in range(n))
        print(label, "  ".join(f"{counts[i]/n:.2%}" for i in range(len(p))))


if __name__ == "__main__":
    poem_demo()
    sampling_demo()
