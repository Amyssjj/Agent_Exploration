# Internal AI platform strategy: an AI PM interview case you can actually run

**English quick start** · 中文说明在下面

> Interview question: **"You own an internal AI platform that other teams build agents on. What's your strategy, and if you could only own one metric, what would it be?"** This case answers it with the *Agent Platform Console*: a paved road for teams' agents, measured by one metric, weekly verified agent outcomes. It's a concept for interview practice, not any company's real product; all data is mock.

| Folder / file | What it is |
|---|---|
| `product/` | The product one-pager (`PRODUCT.md`), clickable SaaS prototype (`demo.html`), MVP Slack-to-PR workflow (`migration-workflow.svg`), governance workflow (`workflow.svg`), and architecture chart (`agent-platform-architecture.svg`) |
| `sandbox/` | The product itself, running: `app/` (metric, decisions, policies, judge) and `evals/` (16 leadership decisions, 24 judge cases, and a scoreboard with gates) |
| `CHALLENGES.md` | The interview question plus 8 follow-ups. Questions only |
| `INTERVIEW_PACK.md` | Your blank answer sheet |
| `reference/` | A PM's breakdown of every question and a reference implementation. Read after you answer |

```bash
cd sandbox
```

```bash
python3 -m evals.run -v
```

Then open `CHALLENGES.md`, use an AI coding agent to change the product, and watch the scoreboard. `python3 -m evals.explain` shows what your change did. Model calls are optional: they use Antigravity (Gemini 4 Neon High) by default, then Claude Code (Opus 5.5, medium), then the Claude API (see section 7 below).

---

# 如何使用这个案例

这份指南假设你没有任何技术背景。

## 零、语言说明和术语对照

**为什么这里中英文混用：** 解释和道理用中文，让你理解得更快；屏幕上的产品、终端、图表，以及你要讲出来的答案用英文，因为你实际工作和面试的环境就是英文。所以 `INTERVIEW_PACK.md` 请**用英文写答案**，就当是在练口语。

| English | 中文 | 在这个案例里 |
|---|---|---|
| north star (metric) | 北极星指标 | 最重要的那一个数字 |
| verified agent outcomes (VAO) | 经过验证的 agent 成果 | 平台的北极星 |
| system of record | 业务系统（记录系统） | 能确认"做成了"的外部系统：工单系统、账本、代码库 |
| reversal window | 撤销窗口 | 成果在多少天内还可能被撤销 |
| guardrail | 护栏 | 必须一起看、不能变坏的指标 |
| gate | 硬门槛 | 不通过，北极星就不算数 |
| eval | 评测 | 一套标准考题 |
| eval gate / launch gate | 评测门槛 / 上线门槛 | agent 上线前必须通过的检查 |
| permission tier (T0–T3) | 权限等级 | 风险越高，要求越严 |
| audit precision | 审计准确率 | 人工抽查和成功信号一致的比例 |
| LLM judge | 模型评委 | 用模型判断一份产出有没有被用上 |
| false accept / false reject | 错误接受 / 错误拒绝 | 把没用上的算成用上 / 把用上的算成没用上 |
| escape hatch / adapter | 逃生通道 / 适配器 | 不走平台、自己编排的团队通过适配器接入 |
| paved road | 铺好的路 | 平台提供的标准做法：模板、权限、预算、评测、度量 |
| cost per outcome | 每个成果的成本 | 成本护栏 |
| baseline | 基线 | 改动之前的分数 |

---

## 一、这个案例是什么

面试题是：**"You own an internal AI platform that other teams build agents on. What's your strategy, and if you could only own one metric, what would it be?"**（你负责一个公司内部的 AI 平台，其他团队在上面构建 agent。你的策略是什么？如果只能负责一个指标，你选哪个？）

这个案例给出的一种回答叫 **Agent Platform Console**：

> 平台负责每个 agent 都需要的东西（权限、预算、评测门槛、度量），团队负责自己的工作；平台只看一个数字："每周经过验证的 agent 成果"，也就是被 agent 控制不了的系统确认过、没被撤销、没违规、没超预算的真实工作。

这个文件夹里有这个平台的一个**能跑的版本**：

- **产品是真的**：成果怎么算、控制台给领导什么建议、成本政策怎么定、文案"有没有被用上"怎么判断，都是真实运行的逻辑。你改什么，结果就跟着变。
- **世界是模拟的**：8 个团队、13 周的使用数据都是假的，但每个数字背后都有一个"真实答案"。就像飞行模拟器：世界是假的，你的操作和后果是真的。
- **你可以随便改**：用 AI agent（Claude Code 或 Antigravity）帮你改，记分板会告诉你改得好不好。

| 部分 | 是什么 | 什么时候用 |
|---|---|---|
| **`product/`** | 产品简介、用户流程、可点击的控制台原型、流程图、架构图 | **最先看** |
| **`sandbox/`** | 能跑、能改的产品（`app/`）和记分板（`evals/`） | 一直在用 |
| **`CHALLENGES.md`** | 原题加 8 道追问，只有题 | 你要思考和回答的 |
| **`INTERVIEW_PACK.md`** | 你自己填写的回答 | 边练边填 |
| **`reference/`** | 每道题的参考思路和答案、参考实现 | **自己答完之后再看** |

**你会得到什么：** 一道平台策略和指标的经典题，加上 8 道常见追问，每道你都有自己的回答，而且有在真实产品里试过的数据和故事支撑。

---

## 二、先懂几个概念

| 概念 | 大白话解释 | 在这个产品里 |
|---|---|---|
| **Agent（智能体）** | 能替人办事的程序 | 各个团队的 agent：处理工单、做对账、改代码、写文案、研究客户…… |
| **平台** | 让各个团队更容易、更安全地做出 agent 的公共基础 | 权限、预算、评测门槛、度量 |
| **北极星指标** | 最重要的那一个数字 | 平台的北极星是 **VAO**（每周经过验证的 agent 成果） |
| **"领导决定的正确率"** | 这个练习用来给你打分的数字 | 16 个领导一个季度里会问的问题，看平台的指标能不能让人做对决定 |
| **Eval（评测）** | 一套标准考题，改完就重新考一遍 | 16 个领导决定 + 24 份营销文案的判断 |
| **护栏 / Gate** | 再怎么提分也不能违反的底线 | 比如"被计入的成果，必须都在自己的预算之内" |
| **模型（LLM）** | Claude、Gemini 这类 AI | 只用在 2 个地方：判断营销文案"有没有真的被用上"，以及给 CTO 写每周说明 |

这个产品的核心设计思想：**模型负责说话，代码负责做决定。** 指标怎么算、团队怎么排名、钱怎么分，都由代码来做。

---

## 三、准备：打开终端

"终端"是一个可以打字给电脑下命令的窗口。下面所有灰色框里的内容，都是要在终端里输入的命令。

1. 按 `Command + 空格`，输入 `Terminal`，按回车。
2. 复制灰色框里的整行，粘贴到终端，按回车。等它跑完，再输入下一条。

**先复制一份再练**，改坏了可以从原版重新复制。最简单的方法：在 Finder 里右键这个文件夹（就是放着这份 README 的文件夹）→"复制"，再在别处"粘贴"，比如桌面。也可以在终端里复制（两个路径换成你自己的）：

```bash
cp -R "原版文件夹的路径" "$HOME/Desktop/my-practice"
```

然后进入**你那一份**里的 `sandbox` 子文件夹。路径就是"放着这份 README 的文件夹"后面加 `/sandbox`。一个省事的办法：在终端里输入 `cd `（cd 后面有个空格），再把 Finder 里的 `sandbox` 文件夹拖进终端窗口，按回车。

```bash
cd "$HOME/Desktop/my-practice/sandbox"
```

> 下面所有命令，都在 `sandbox` 文件夹里运行。

**怎么打开 `.html` 和 `.svg` 文件：** 双击一般会用浏览器打开。如果打开的是一堆代码，就右键这个文件 →"打开方式"→ 选 Chrome 或 Safari。

**怎么打开 AI agent：** 这个练习需要一个会改代码的 AI 助手，二选一：
- **Claude Code**：装好之后，在终端里先 `cd` 进 `sandbox` 文件夹，再输入 `claude`，回车。
- **Antigravity**：打开 Antigravity 应用，用"打开文件夹"选你那份 `sandbox` 文件夹。

没有 agent 也能练：只读、只跑记分板、自己思考回答，同样有效；只是没法亲手改产品。

---

## 四、怎么练（大约 1–3 小时）

### 第 0 步：先冷答原题（5 分钟）

在看任何产品材料**之前**，先打开 `CHALLENGES.md`，只读 C0 这一道原题，用 5 分钟写下你自己的答案（写进 `INTERVIEW_PACK.md` 的 C0）。产品材料里就有一种答案，先看就等于先看了答案。

### 第 0.5 步：认识产品（15 分钟）

1. 读 `product/PRODUCT.md`：平台给谁用、平台负责什么、团队负责什么、一个 agent 怎么上线。
2. 双击打开 `product/demo.html`。它是一个平台产品的原型，长得像真的 SaaS 后台。跟着右下角的 **Guided tour** 点 Next（9 步，约 5 分钟）：先用**客服团队**的身份建一个 agent 并让它通过上线流水线，再用左下角切换成**平台 PM**，看整个平台有没有在创造价值。每步一句话，并写明它对应面试答案的哪一点。
3. 用浏览器打开 `product/migration-workflow.svg`（MVP 端到端 Slack → PR 体验流）、`product/workflow.svg`（上线门槛与每一步由代码/模型/人负责）和 `product/agent-platform-architecture.svg`（三层平台架构）。

> `demo.html` 是界面原型，用的是同一个季度的数据，但不会因为你改代码而变；`sandbox/app/` 是真正运行的引擎，你改的是它。

### 第 1 步：看产品现在考几分（10 分钟）

```bash
python3 -m evals.run -v
```

你会看到一个记分板：
- **Leadership decisions right 62%**：16 个领导决定里只做对了 10 个，这是这个练习的北极星。
- **Judge accuracy 62%**：判断营销文案"有没有被用上"，规则只对了六成多。
- **Guardrails**：超预算的成果、受成本政策伤害的团队、每个成果的成本。
- **Gates**：有没有 FAIL。
- **Wrong decisions**：做错的决定编号，以及"控制台说了什么 / 真实答案是什么"。D12 没有标准答案：在 `app/policy.py` 里记下你对销售团队的决定（`SALES_OPS_DECISION`），它就算做对。

注意两件事：
- **一开始就有一条 Gate 是 FAIL**（评委的错误接受太多）。这是 C6 要解决的问题，不是你弄坏的。下面"Gate 永远先修"说的是：**你的改动把哪条 Gate 从 PASS 变成了 FAIL，就先修那条。**
- 评委的分数只影响评委自己那条 Gate，不影响 16 个领导决定；营销相关的决定（D05、D09）由成功信号和审计决定。

### 第 2 步：亲手看看这个平台（10 分钟）

看控制台：每个团队整个季度的成果、每个团队的"验证通过率"，以及控制台给领导的 16 条建议：

```bash
python3 -m app
```

换一个指标看，比如 token 用量，对比哪些团队"看起来赢了"，16 条建议也会跟着换（可选的指标：`vao`、`tokens`、`runs`、`agents`、`self_reported`）：

```bash
python3 -m app --metric tokens
```

用另一个指标给 16 个决定打分（不会改动任何文件）：

```bash
python3 -m evals.run --north-star tokens
```

试试规则评委：一份文案被改写了语气发出去，算不算"被用上"？

```bash
python3 -m app --judge "Spring Sale: 20% off all running shoes this weekend only." "This weekend only, every pair of running shoes is 20% off."
```

规则评委会说 **NOT USED**。但这份文案只是换了说法，优惠和产品都没变，正确答案应该是"用上了"：这就是规则评委的盲区（C6）。加上 `--llm`，换成模型来判断（需要第七节里的模型，可能要等十几秒）。

还可以看给 CTO 的每周说明（不加 `--llm` 时是固定模板）：

```bash
python3 -m app --note
```

### 第 3 步：读题，然后在产品里找答案（每道题 15–30 分钟）

打开 `CHALLENGES.md`。先答原题 C0，再答 8 道追问。每道追问都写了它对应产品里的哪个情况。

1. **先自己想**：你会怎么回答？
2. **去产品里看**：看记分板、看做错的决定、换个指标看看。
3. **用 agent 改产品**（可选，但最能积累真实经验）：在 `sandbox` 文件夹里打开 Claude Code 或 Antigravity，告诉它你想改什么。见下面的"和 agent 一起改产品"。
4. **写下你的回答**：填进 `INTERVIEW_PACK.md`。
5. **对照参考思路**：看 `reference/PM视角问题拆解.md` 里对应的那一节。

### 第 4 步：讲出来（10 分钟）

对着镜子，用 `INTERVIEW_PACK.md` 讲 3 分钟："我的平台策略是什么，唯一的指标是什么，我在产品里发现了什么问题，做了哪些取舍，数据怎么变化。"

---

## 五、和 agent 一起改产品

AI 会帮你写代码，但**面试时被追问的是你**。所以每一步都按这个顺序：

**改之前：先要一张"计划卡"。** 告诉 agent 你想改什么，再加上这段话（可以直接复制）：

> Before changing any code, explain your plan in plain language (no code): what's going wrong for the teams or for leadership, the rule now, the rule you propose (with numbers), the trade-off, and which decisions you expect to change. Wait for my OK. After each change, run `python3 -m evals.run` and then `python3 -m evals.explain`.

看懂了、同意了，再让它改。看不懂就让它再讲简单一点。**这一步就是 PM 在做决定。**

**改之后：看清楚改了什么。**

```bash
python3 -m evals.explain
```

它会列出：改了哪个函数、哪些分数变了、哪些决定和评委案例从错变对（或从对变错）。全是事实，不用 AI，也不花钱。想看具体改了哪几行代码，加 `--diff`。

`explain` 是和"基线"比的。**每完成一个你满意的改动，就存一次基线**，这样下一次 `explain` 只显示新的变化：

```bash
python3 -m evals.run --save-baseline
```

想要一张大白话的"改动卡片"（包括面试时怎么说、可能被追问什么），加上 `--ai`（需要第七节里的模型）：

```bash
python3 -m evals.explain --ai
```

卡片会自动存进 `sandbox/CHANGES.md`。读一遍，把不对的地方改掉，变成你自己的话。

> **判断标准：** 合上电脑，说不出"规则从什么改成了什么、为什么、代价是什么"，这一步就还没做完。

**agent 问你"选哪个"时，三条原则：**
1. **Gate 永远先修。** Gate 没过，北极星分数就是假的。
2. **一次只改一件事。** 否则分数变了，你分不清是哪个改动造成的。
3. **只信诚实的分数。** 问自己：这些"成功"里，有没有是靠违反规则换来的？

**一个完整的例子**（和挑战无关，只是示范流程）：

1. 你对 agent 说："动钱的 T3 团队扩大使用的门槛是 70%，我想提到 75%。先别改代码，用大白话讲讲你的计划。"再加上上面那段英文。
2. agent 回答："现在 `decisions.py` 里 T3 的门槛是 70%。平台上只有财务一个 T3 团队，控制台算出它的验证通过率是 84%，改成 75% 后仍然过线，所以 D08 的建议预计不变，正确率也不变。代价是以后 T3 团队要更可靠才能扩大使用。"
3. 你同意后，它改代码、跑 `evals.run` 和 `evals.explain`。你确认：数字和它说的一致（正确率仍是 62%）。
4. 你在 `INTERVIEW_PACK.md` 里写一句："把 T3 的扩展门槛从 70% 提到 75%，因为动钱的错误代价最高；代价是……；分数没变，说明问题不在门槛，在别处。"然后存基线。

---

## 六、文件夹里都有什么

| 文件 / 文件夹 | 是什么 | 你需要读吗 |
|---|---|---|
| `README.md` | 就是这份指南 | 是 |
| `product/PRODUCT.md` | 产品简介：用户、平台和团队的分工、上线流程、指标 | 最先看 |
| `product/demo.html` | 可以点击的平台产品原型（含 MVP/Scale 指标视角与双向护栏） | 最先看 |
| `product/migration-workflow.svg` | MVP 用户体验流程图：Slack → Sandbox → 身份 → CI → PR 审核 | 最先看 |
| `product/workflow.svg` | 平台上线与度量流程图：每一步由代码、模型还是人负责 | 最先看 |
| `product/agent-platform-architecture.svg` | 平台三层架构图（团队 / 平台自建 / 平台开源） | 最先看 |
| `CHALLENGES.md` | 原题加 8 道追问 | 是 |
| `INTERVIEW_PACK.md` | 你自己填写的回答 | 是，自己填 |
| `reference/PM视角问题拆解.md` | 每道题的参考思路和答案 | 答完再看 |
| `reference/参考实现说明.md`、`参考实现.patch` | 埋的问题、参考修法、真实模型跑过的结果 | 做完再看 |
| `sandbox/app/world.py` | 模拟的世界：8 个团队、13 周的数据，以及"真实答案" | 不用读 |
| `sandbox/app/metrics.py` | 平台的指标怎么算（撤销窗口、审计、预算） | 不用读，让 agent 读 |
| `sandbox/app/decisions.py` | 控制台给领导的 16 条建议怎么得出 | 不用读 |
| `sandbox/app/policy.py` | 平台的政策：成本政策、对销售团队的决定 | 可以看，这里是你做决定的地方 |
| `sandbox/app/judge.py` | 判断营销文案"有没有被用上"：规则评委和模型评委 | 不用读 |
| `sandbox/app/summary.py` | 给 CTO 的每周说明 | 不用读 |
| `sandbox/app/llm_backends.py` | 调用模型的地方 | 不用读 |
| `sandbox/evals/` | 考题和记分板 | 可以加自己的考题 |
| `sandbox/CHANGES.md` | 每次改动的卡片（跑 `evals.explain --ai` 后自动生成） | 改动后看 |

**游戏规则**
- 可以改任何东西。但如果改了 `world.py`（模拟世界）或考题的标准答案来提高分数，记分板会提醒你，那样的分数不算数。
- 加自己的考题是鼓励的。
- 最后记分板上的 Gate 都要通过。评委那条 Gate 要在 C6 里自己改：有模型就换成模型评委；没有模型时，改进规则评委、把错误接受降到 1 个以内也算通过。北极星再高，Gate 不过也不算。

---

## 七、用模型（可选）

不用模型也能完整练，所有命令默认都离线、免费。需要模型的命令（`--judge llm`、`--llm`、`--llm-text`、`explain --ai`）会按这个顺序自动找可用的模型，某一个用不了就换下一个，都用不了就退回到纯代码：

| 顺序 | 方式 | 默认模型 | 需要什么 |
|---|---|---|---|
| 1 | **Antigravity**（`agy`） | Gemini 4 Neon High | 装了 Antigravity CLI |
| 2 | **Claude Code**（`claude`） | Claude Opus 5.5，medium | 装了 Claude Code，并且已经登录（`claude auth login`） |
| 3 | **Claude API** | Claude Opus 5.5 | `pip install -r requirements.txt`，再 `ant auth login`（或设置 `ANTHROPIC_API_KEY`） |

用模型当评委，对比规则：

```bash
python3 -m evals.run --judge llm
```

让模型写给 CTO 的每周说明，读一读它推荐了什么：

```bash
python3 -m evals.run --llm-text
```

想指定某一种，在命令前面加 `PLATFORM_BACKEND=agy`、`claude` 或 `api`。换模型可以用 `PLATFORM_AGY_MODEL=...` 或 `PLATFORM_CLAUDE_MODEL=...`（`agy models` 会列出 Antigravity 能用的模型）。Claude Code 和 Antigravity 都是 agent 工具，每次调用都比直接调 API 慢、token 多；费用算在订阅里。

---

## 八、卡住了怎么办

| 情况 | 怎么办 |
|---|---|
| 终端报错 `command not found: python3` | 问 Claude，可能需要先装 Python |
| 报错 `No module named evals` 或 `No module named app` | 你不在 `sandbox` 文件夹里，先 `cd` 进去 |
| 用模型的命令很久没反应 | 正常要等几秒到一分钟；超过 2 分钟按 `Control + C` 停掉，再试一次 |
| 改坏了，想从头来 | 删掉你的副本，从原版重新复制一份 |
| 不知道 agent 改了什么 | 跑 `python3 -m evals.explain` |
| 命令的帮助里显示 `python3.14` 之类的名字 | 没关系，就是你电脑上的 Python，照 README 里的 `python3` 输入即可 |
| 不知道某道题怎么想 | 先看 `reference/PM视角问题拆解.md` 第一部分（产品为什么这样设计），再看那道题的"思考方向" |

---

所有产品和数据都是为面试练习设计的概念和模拟数据，不是任何真实公司的产品或数据。
