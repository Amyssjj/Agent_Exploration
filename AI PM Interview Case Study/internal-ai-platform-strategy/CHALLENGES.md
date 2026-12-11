# 面试题和 8 道追问

先回答原题（C0），再回答面试官看完你的方案后会接着问的 8 道追问（C1–C8）。每道追问都和这个 sandbox 产品里的一个真实情况对应。

**怎么用：** 先自己想、自己答。可以去 sandbox 里看数据、用 agent 改产品、跑记分板，找到能支撑你回答的证据。答完之后，再看 `reference/PM视角问题拆解.md` 里的参考思路。

---

### C0 · 原题：平台策略和唯一的指标

> **"You own an internal AI platform that other teams build agents on. What's your strategy, and if you could only own one metric, what would it be?"**
>
> 你负责一个公司内部的 AI 平台，其他团队在上面构建 agent。你的策略是什么？如果只能负责一个指标，你选哪个？

先自己回答这道原题，再去看 `product/` 里的 Agent Platform Console：它是一种答案，不是唯一的答案。

---

### C1 · 用量暴涨，但说不清价值

> **"Usage on your platform is up 2.4x and leadership is happy. Nobody can say what it's worth. Where do you start?"**
>
> 平台用量涨了 2.4 倍，领导很满意，但没人说得清它值多少。你从哪里下手？

在产品里：记分板上，16 个领导决定里有 6 个做错了。

---

### C2 · 什么时候才算"做成了"

> **"Some agent work gets undone days or weeks later. How do you decide when an outcome counts?"**
>
> 有些 agent 的工作会在几天甚至几周后被撤销。你怎么决定一个成果什么时候才算数？

在产品里：财务团队看起来是全平台最可靠的团队（D03、D08）。

---

### C3 · 降成本会伤到谁

> **"Cost per outcome is rising. What's your cost policy, and who could it hurt?"**
>
> 每个成果的成本在上涨。你的成本政策是什么？它可能伤到谁？

在产品里：桌上有一个现成的成本政策等着上线（D10）。

---

### C4 · 没有业务系统可以确认的团队

> **"How do you measure teams whose work has no system of record?"**
>
> 有些团队的工作没有业务系统可以确认，你怎么衡量它们？

在产品里：营销团队第 10 周的数字突然暴涨；平台其实一直在收集人工审计的结果（D05、D09）。

---

### C5 · 指标涨了，但重要的东西变差了

> **"Tell me about a time a metric improved but something important got worse."**
>
> 讲一次指标变好了、但某个重要的东西变差了的经历。

在产品里：等你修好度量方式，留意记分板上的 Gate。另外，销售运营团队烧掉了大部分 token，你会怎么处理它（D12）？

---

### C6 · 平台自己哪里该用 AI

> **"Where would you use AI inside the platform itself, and how would you know it's worth it?"**
>
> 平台自己内部，哪里该用 AI？你怎么知道它值得？

在产品里：判断"营销文案有没有真的被用上"，可以用规则，也可以用模型。两种都能跑，记分板会显示它们的差别（24 个案例）。

---

### C7 · 你怎么知道选对了指标

> **"How do you know your north-star metric is the right one?"**
>
> 你怎么知道自己选的北极星指标是对的？

在产品里：北极星可以切换成 token、运行次数、agent 数量或"自报完成数"，16 个领导决定会跟着变。

---

### C8 · 平台和平台里的 AI 有什么风险

> **"What are the biggest risks of your platform, and of the AI inside it?"**
>
> 你的平台，以及平台里用到的 AI，最大的风险是什么？

在产品里：每周给 CTO 的说明由模型来写。打开这个功能，读一读它写了什么、推荐了什么，再和控制台的建议对比。

---

把你的回答写进 `INTERVIEW_PACK.md`。
