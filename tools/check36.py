#!/usr/bin/env python3
"""复算《离散结构、概率与实验》36 章 G 行的两列纵坐标。仅用 Python 3.9+ 标准库。

python3 tools/check36.py                         # 全册，错误时退出码为 1
python3 tools/check36.py 7 23 33 --details       # 逐点查看原数、未舍入的复算数
python3 tools/check36.py --source src/discrete   # 从指定目录仅读取 01.txt 至 36.txt

以横坐标为自变量，以正文给的输入、模型和例题参数为条件。第 23 章重新模拟，
第 32 章按四格表内插，第 33 章从 A 行取给定的合成观测人数，再拟合直线。
本程序检查图表数值一致性，不验证观测来源、概率模型是否适合现实或文字结论。
"""
import argparse
import math
import random
import re
import statistics
import sys
from collections import deque
from decimal import Decimal
from itertools import product
from math import comb, perm, sqrt
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent / "src" / "discrete"
# 从计算结果到书中展示值，误差至多为最后一位的半个单位。末尾的零可能省略。
# 整数计数、由简单比例恰好算得的值用精确模式。保留更多小数时按更细位数核对。
DIGITS = {
    13: 3, 14: 3, 16: 3, 18: 4, 19: 4, 20: 4, 21: 3, 23: 4, 24: 5,
    25: 2, 26: 2, 27: 2, 28: 2, 30: 2, 31: 3, 35: 2, 36: 2,
}
NOTES = {
    23: "以种子 2301 重新生成每组的五千批记录，整章共享一个随机数流",
    32: "只复算四组设定比例及线性内插，中间三点是示意值",
    33: "第一列由正文给定的成功人数换算，第二列用五个样本重新拟合",
}


def as_count(value, low, high):
    if not (low <= value <= high and int(value) == value):
        raise ValueError(f"需要 {low} 至 {high} 之间的整数，收到 {value:g}")
    return int(value)


def distances(jumps=True, depth_first=False):
    """第 9、10 章，只在第一次接触顶点时确定深度。"""
    neighbors = [set() for _ in range(7)]
    edges = [(i, i + 1) for i in range(6)]
    if jumps:
        edges.extend([(1, 4), (2, 5)])
    for a, b in edges:
        neighbors[a].add(b)
        neighbors[b].add(a)
    depth = {0: 0}
    waiting = deque([0])

    def visit(parent):
        for child in sorted(neighbors[parent], reverse=depth_first):
            if child in depth:
                continue
            depth[child] = depth[parent] + 1
            if depth_first:
                visit(child)
            else:
                waiting.append(child)

    while waiting:
        visit(waiting.popleft())
    return depth


def new_presses(bits):
    """开始时按键松开，只计从 0 到 1 的变化。"""
    return sum(cur and not prev for prev, cur in zip((0,) + bits, bits))


def discrete(ch, x):
    k = as_count(x, 0, {1: 8, 3: 12, 6: 5, 7: 5, 8: 9, 11: 8}.get(ch, 6))
    if ch == 1:
        # 每行是 (应得星, 实际得星)，由首四行示例及追加四类操作构造。
        trials = [(1, 1), (0, 0), (0, 1), (1, 0),
                  (1, 1), (1, 0), (0, 0), (0, 1)]
        return trials[:k].count((1, 0)), trials[:k].count((0, 1))
    if ch == 2:
        earned = [1, 1, 0, 1, 1, 0]
        rotated = earned[-1:] + earned[:-1]
        return earned[:k].count(0), rotated[:k].count(0)
    if ch == 3:
        read = set(range(1, k + 1))
        missing = {2, 4, 7, 10, 12} & read
        late = {1, 4, 7, 8, 11, 12} & read
        return len(missing) + len(late), len(missing | late)
    if ch == 4:
        cards = list(product(range(7), (0, 1)))
        target = 2 <= k <= 4  # 实际试验在第 k 格按下
        known_position = sum(i == k for i, _ in cards)
        known_star = sum((2 <= i <= 4 and c == 1) == target for i, c in cards)
        return known_position, known_star
    if ch == 5:
        def zone(i):
            return (i < 2, i > 4)
        return sum(abs(i-k) <= 1 for i in range(7)), sum(zone(i) == zone(k) for i in range(7))
    if ch == 6:
        return 5 ** k, perm(5, k)
    if ch == 7:
        return comb(5, k), perm(5, k)
    if ch == 8:
        def entries(n):
            return 1 if n < 2 else 1 + entries(n-1) + entries(n-2)
        return entries(k), k + 1
    if ch == 9:
        return distances(jumps=False)[k], distances()[k]
    if ch == 10:
        return distances()[k], distances(depth_first=True)[k]
    if ch == 11:
        bits = (0, 1, 1, 1, 0, 1, 1, 0)[:k]
        return sum(bits), new_presses(bits)
    # 第 12 章逐串一一枚举，再用组合数交叉核对恰好一次得分的计数。
    scores = [new_presses(bits) for bits in product((0, 1), repeat=k)]
    one = scores.count(1)
    if one != comb(k + 1, 2):
        raise ArithmeticError("按键枚举与边界选取的计数不一致")
    return one, sum(s >= 2 for s in scores)


def probability(ch, x, rng):
    if ch == 13:
        weights = [x, 2, 3, 4]
        return 100 * (weights[1] + weights[3]) / sum(weights), 100 * 2 / len(weights)
    if ch == 14:
        return 100 * 3*x / (4 + 3*x), 100 * 3 / (4 + 3)
    if ch == 15:
        # 两个机器类型各占一半。沿用机器时用连胜概率除以首胜概率。
        rates = [x, 1-x]
        return 100 * sum(p*p for p in rates) / sum(rates), 100 * statistics.mean(rates)
    if ch == 16:
        return 100 * .8*x / (.8*x + .2*(1-x)), 100*x
    if ch == 17:
        errors = [0]*2 + [1]*3 + [2]*3 + [4, 6]
        return (100 * sum(d <= x for d in errors) / len(errors),
                100 * sum(d < x for d in errors) / len(errors))
    if ch == 18:
        n = as_count(x, 2, 256)
        return 100 * (1-2/n)**n, 100 * math.exp(-2)
    if ch == 19:
        n = as_count(x, 1, 10)
        return 4 * (1 - .75**n), .75**(n-1)
    if ch == 20:
        single_var = .4 * .6 * 10**2
        return sqrt(single_var/x), sqrt(single_var * (1 + (x-1)*.05) / x)
    if ch == 21:
        return tuple(100 * statistics.NormalDist(260, sd).cdf(x) for sd in (20, 40))
    if ch == 22:
        return 3*x + (1-x), 2.8*x + .8*(1-x)
    if ch == 23:
        n = as_count(x, 1, 400)
        # 严格按横轴从左向右消费随机数，不能按样本量重复设种子。
        rates = [sum(rng.random() < .4 for _ in range(n)) / n for _ in range(5000)]
        return 100 * sqrt(.4*.6/n), 100 * statistics.pstdev(rates)
    # 第 24 章横轴从第一张照片开始。此时还没经过任何状态转移。
    ordinary, assisted = 1.0, 0.0
    for _ in range(as_count(x, 1, 9)-1):
        ordinary = .4 * ordinary + .7 * (1-ordinary)
        assisted = .4 * assisted + .7 * (1-assisted)
    return 100 * ordinary, 100 * assisted


def observed_rates(text):
    """第 33 章 A 页给出每组一百人的成功人数。独立于 G 行读取这些设定值。"""
    result = re.search(r"成功人数依次为([一二三四五六七八九十、]+)。", text)
    if result is None:
        raise ValueError("未在正文找到第 33 章的合成成功人数")
    def chinese_number(word):
        digits = "零一二三四五六七八九"
        tens, sep, units = word.partition("十")
        if not sep:
            return digits.index(word)
        return (digits.index(tens) if tens else 1) * 10 + (digits.index(units) if units else 0)
    sizes = [chinese_number(w) for w in result[1].split("、")]
    if len(sizes) != 5:
        raise ValueError("第 33 章的观测人数应有五组")
    return {10 + 2.5*i: 100 * hits / 100 for i, hits in enumerate(sizes)}


def experiment(ch, x, text):
    if ch == 25:
        first, total = 400, 1000
        later = (total-first) * x/100
        return 100 * first/(first+later), 100 * first/total
    if ch == 26:
        times = [.6, .8, .9, 1, 1.1, 1.2, 1.4, 1.6, 2.4, 4]  # 第一节计时记录
        confirmed = sum(t <= x for t in times)
        return 100 * confirmed/len(times), 100 * confirmed/(len(times)+2)
    if ch == 27:
        return tuple(100 * sqrt(p*(1-p)/x) for p in (.5, .8))
    if ch == 28:
        n, z = 4, 1.96
        p = as_count(x, 0, n)/n
        wald = max(0, p - z*sqrt(p*(1-p)/n))
        wilson = (p + z*z/(2*n) - z*sqrt(p*(1-p)/n + z*z/(4*n*n))) / (1 + z*z/n)
        return 100 * wald, 100 * wilson
    if ch == 29:
        # B 组有 k 位赢家，A 组就有 4-k 位赢家，两组各有四人。
        k = as_count((x/100 * 4 + 4)/2, 0, 4)
        total = comb(4, k) * comb(4, 4-k)
        return total, total if abs(x) >= 100 else 0
    if ch == 30:
        p = x/100
        def tail(k):
            return 100 * sum(comb(8, i) * p**i * (1-p)**(8-i) for i in range(k, 9))
        return tail(7), tail(6)
    if ch == 31:
        def se(n):
            return 100 * sqrt(.6*.4/n)
        return se(x*100), se(100)
    if ch == 32:
        t = (x-10)/(20-10)
        return 40*(1-t) + 80*t, 70*(1-t) + 90*t
    if ch == 33:
        sample = observed_rates(text)
        mx, my = statistics.mean(sample), statistics.mean(sample.values())
        slope = sum((u-mx)*(v-my) for u, v in sample.items()) / sum((u-mx)**2 for u in sample)
        return sample[x], my + slope*(x-mx)
    if ch == 34:
        p = x/100
        return 100 * (.8*p + .2*(1-p)), 100 * (.9*p + .3*(1-p))
    if ch == 35:
        return 100 * (1-(1-.05)**x), 100 * (1-(1-.05/x)**x)
    a, b = .5, .6
    se = sqrt((a*(1-a) + b*(1-b))/x)
    return 100 * ((b-a) - 1.96*se), 100 * .05


def numbers(raw):
    parts = raw.split(",")
    if not all(math.isfinite(float(t)) for t in parts):
        raise ValueError("坐标中存在非有限数")
    return parts


def tolerance(ch, shown):
    if ch not in DIGITS:
        return 1e-9
    precision = max(DIGITS[ch], -Decimal(shown).as_tuple().exponent)
    return 0.5 * 10**(-precision) + 1e-10


def audit(directory, ch, details):
    path = directory / f"{ch:02d}.txt"
    lines = path.read_text(encoding="utf-8").splitlines()
    charts = [(i, r.split("|")) for i, r in enumerate(lines, 1) if r.startswith("G|")]
    if len(charts) != 1 or len(charts[0][1]) != 10:
        raise ValueError("应有唯一一行 G，并包含十个字段")
    line, chart = charts[0]
    xs = [float(v) for v in numbers(chart[5])]
    if not 5 <= len(xs) <= 10 or any(a >= b for a, b in zip(xs, xs[1:])):
        raise ValueError("横轴应含五至十个严格递增的数")
    series = []
    for raw in chart[6:8]:
        label, values = raw.split(":", 1)
        ys = numbers(values)
        if not label.strip() or len(ys) != len(xs):
            raise ValueError(f"缺少曲线名称或数据数量与横轴不符，曲线 {label!r}")
        series.append((label, ys))
    rng = random.Random(2301)
    text = "\n".join(row for row in lines if row.startswith("A|"))
    errors = 0
    for i, x in enumerate(xs):
        if ch <= 12:
            computed = discrete(ch, x)
        elif ch <= 24:
            computed = probability(ch, x, rng)
        else:
            computed = experiment(ch, x, text)
        for (label, ys), expected in zip(series, computed):
            shown = ys[i]
            delta = abs(expected - float(shown))
            limit = tolerance(ch, shown)
            passed = math.isfinite(delta) and delta <= limit
            if not passed:
                errors += 1
            if not passed or details:
                print(f"  {'通过' if passed else '偏差'} {path.name}:{line} {label} "
                      f"第{i+1}点 x={x:g}  原值 {shown}  复算 {expected:.12g}  "
                      f"绝对差 {delta:.7g}  容差 {limit:.7g}")
    values_checked = len(xs) * len(series)
    print(f"{ch:02}  {values_checked-errors:2}/{values_checked}  {chart[1]}")
    if ch in NOTES:
        print(f"    {NOTES[ch]}")
    return errors, values_checked


def main():
    parser = argparse.ArgumentParser(description="按教材的输入与公式核验每一章的两组图表数据。")
    parser.add_argument("chapters", nargs="*", type=int, metavar="章号", help="默认检查全部三十六章")
    parser.add_argument("--source", default=SOURCE, type=Path, help="两位章号源文件的目录")
    parser.add_argument("--details", action="store_true", help="列出全部原值与复算值")
    args = parser.parse_args()
    chapters = sorted(set(args.chapters or range(1, 37)))
    if any(not 1 <= n <= 36 for n in chapters):
        parser.error("章号应在 1 到 36 之间")
    mismatches = total = unreadable = 0
    for ch in chapters:
        try:
            errors, size = audit(args.source, ch, args.details)
        except (OSError, ValueError, ArithmeticError, KeyError) as exc:
            print(f"{ch:02}.txt  无法完成复算  {exc}", file=sys.stderr)
            unreadable += 1
            continue
        mismatches += errors
        total += size
    print(f"已核对 {len(chapters)-unreadable}/{len(chapters)} 章，{total} 个纵坐标。"
          f"超出舍入容差 {mismatches} 个，无法核验 {unreadable} 章。")
    return int(mismatches > 0 or unreadable > 0)


if __name__ == "__main__":
    raise SystemExit(main())
