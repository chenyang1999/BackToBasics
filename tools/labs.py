from pathlib import Path as P
base=P('src/web/lab.txt').read_text()
raw=P('src/previous/speculative-widget.html').read_text().split('  const restore =')[0]
sd=base+'''<title>猜对了几个字？ · 回归基本功</title><h1>“明月亮”里，哪个字得重写？</h1>
<p>假设每个汉字和标点各占一个词元。小模型已经写了四个字，大模型可以一次算完五个位置。先猜猜它最终能交出几个字，再点下面三份草稿。</p><div class="panel">'''+raw+''' buttons.forEach((b,i)=>b.addEventListener('click',()=>render(i)));render(0)})();</script></div>
<h2>为什么明明猜对了逗号，还要丢掉？</h2><p>第三个字把“亮”纠正成“光”以后，下一行看到的还是“床前明月亮”。那个逗号回答的是另一个问题。即便它恰好相同，也不能沿用这行的计算结果。正确做法是在第一次分歧处停下，下一轮用纠正后的前缀接着算。</p>
<details><summary>如果全猜对，怎么多了一个“疑”？</summary><p>最后一行的输入含整个草稿，它已经预测了下一个字。前四行全部被接受，最后一行看到的就是正确前缀，结果自然也能拿走。实现中别忘了终止符和剩余长度。</p></details>
<h2>能否用前几轮循环起草，后几轮补算？</h2><p>先看计算图。假设一个共享块要执行六轮，第二轮接一个草稿头。如果前两轮的输入、位置、掩码、缓存版本、精度和更新规则都与全深度路径相同，而且后面几轮不反过来改变它们，就能保存第二轮的状态和相应各轮的键值，再从第三轮继续。若草稿走了不同的跨轮捷径，复用前就得逐位置核对。</p>
<p>代价也要算。候选字仍要依次提出，存状态、处理回滚和搬运缓存都花时间。上面只模拟贪心验证，查表结果是教学设定。随机采样要做接受概率与剩余分布校正，不能直接照抄这个比较字符的规则。</p><a href="../AI-Five-Tracks.pdf#page=8">细读投机解码推导</a> · <a href="speculative_decoding.py">查看 Python 例程</a></main></html>'''
P('release/labs/draft.html').write_text(sd)
P('release/labs/state.html').write_text(base+P('src/web/state.txt').read_text())
