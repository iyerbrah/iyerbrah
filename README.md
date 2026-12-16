<img src="assets/banner.png" alt="Ram Iyer: I ship AI agents to real users, and prove they work. QuoteRunner: 2,081 of 2,081 values reached simulated carrier portals as approved, 0 invented. Jhola: 118 of 123 scripted chats pass on the real model. Plainsight: 89% right on 197 data questions over 3 passes." width="100%">

<p align="center">
  <a href="https://ramiyer.tech"><b>Portfolio</b></a> ·
  <a href="https://ramiyer.tech/agents.html"><b>How I build agents</b></a> ·
  <a href="https://quoterunner.ramiyer.tech">QuoteRunner</a> ·
  <a href="https://jhola.ramiyer.tech">Jhola</a> ·
  <a href="https://plainsight.ramiyer.tech">Plainsight</a> ·
  <a href="https://www.linkedin.com/in/iyer-ram/">LinkedIn</a>
</p>

Most AI demos never reach real users; mine do. I sit with the people who have the problem, ship the LLM agent that solves it, and prove it works with evals, guardrails and real usage: 3 tools live inside Anibrain, built with the teams that use them, and 3 public agents you can try today.

The rule behind all of it: **the model plans; code guarantees.** Every value sent to a simulated insurance carrier and every price in a cart is computed or checked in tested code, and an analyst's numbers come from queries it can show you, never from the model's word alone.

<table>
  <tr>
    <td align="center" valign="top" width="25%"><h3>3</h3>AI agents live, each with public evals</td>
    <td align="center" valign="top" width="25%"><h3>118/123</h3>scripted shopping chats pass on the real model</td>
    <td align="center" valign="top" width="25%"><h3>0</h3>values invented in 2,081 sent to simulated carrier portals</td>
    <td align="center" valign="top" width="25%"><h3>$0.0011</h3>per right answer from the data analyst agent</td>
  </tr>
</table>

## At work

**AI Engineer Intern · Anibrain Digital Technologies** · Pune · Jul 2026 – present

Embedded with Anibrain's teams as their AI engineer, reporting directly to the founder/CEO. I took 3 AI tools from requirements and live demos to launch and iteration, each on the company's server with sign-in, roles and cost limits.

- **Image Studio:** a generative AI product-photo studio that turns real catalogue photos into on-brand shots, posts and carousels with AI-written headlines. **1,670 images** made by the design and marketing team in 10 weeks; a feedback loop learns the team's taste from their ratings, and benchmarking image models **cut cost per image ~3×**.
- **Meeting Intelligence** (rolling out to the team): transcripts become structured documents with a summary, decisions and action items, and a tool-calling agent with 6 retrieval tools answers questions, cited to the exact dialogue turn or transcript page. 30 meetings searchable.
- **Social Sync:** schedules and publishes to Instagram, YouTube, LinkedIn, X and Facebook via OAuth, straight from Image Studio. A vision model reads each image, on-brand examples are retrieved, code rejects weak drafts and an LLM judge ranks the rest; an analyzer scores every post against the account's own baseline.

**Product Development Intern · My Learning Plus** · Hyderabad · May – Jul 2024

Ran funnel analysis, A/B tests and 15+ customer interviews on SMB onboarding. The redesign they drove, including a new website and content, **cut drop-offs by 28%** and lifted CTA conversion by 34%.

## Public agents

<a href="https://quoterunner.ramiyer.tech"><img align="right" width="380" src="assets/quoterunner.jpg" alt="QuoteRunner replaying a real run for a Thai restaurant"></a>

### [QuoteRunner](https://github.com/iyerbrah/QuoteRunner) · AI insurance-broker agent

A broker drops in what arrives for a new small-business account: the owner's email, last year's policy and the loss runs. QuoteRunner extracts a cited ACORD 125-style application, asks the owner only for what's missing, waits for the broker's approval, works 6 simulated carrier portals in a headless browser and writes an advice memo the broker signs off before the client sees anything.

- **No invented values:** every extracted value must quote the words it came from, and code reads the value back out of them. **99.8% of 912 values extracted correctly; 100% of 1,217 citations support their value.**
- **A browser agent that's safe on real forms:** the model maps field names, never values; code fills every value from the approved application. **2,081 of 2,081 values reached 5 portals as approved across 303 submissions, 0 invented.** On a sixth portal it had never seen, a bounded model fallback with every action checked in code got **8/8** outcomes right and **90/90** values as approved.
- **Advice in plain rules, not model output:** coverage gaps (like liquor liability), quotes that expire before the policy starts, premiums far off last year's. The memo raised **29/29** expected flags.
- **$0.0017 a submission** on the cheapest model that cleared every hard bar in a bake-off.

`Python` `FastAPI` `Pydantic` `Playwright` `PostgreSQL` `OpenAI` · [Live](https://quoterunner.ramiyer.tech) · [Watch it work](https://quoterunner.ramiyer.tech/replay) · [Evals](https://quoterunner.ramiyer.tech/evals) · [Code](https://github.com/iyerbrah/QuoteRunner)

<br clear="right">

<a href="https://jhola.ramiyer.tech"><img align="right" width="380" src="assets/jhola.jpg" alt="Jhola: tell me the occasion, I'll pack the jhola"></a>

### [Jhola](https://github.com/iyerbrah/Jhola) · AI shopping agent for hosts

Say "kal raat 10 log aa rahe hain movie night ke liye, 2000 tak, jaldi chahiye", typed or spoken, in English, Hindi or Hinglish, and get a complete cart from 4,036 real products: drinks, snacks, dips, ice, cups and plates in the right amounts, inside the budget, from the fastest store worth paying for. Friends can add their own wishes to a group cart. It's a public demo: the stores are fictional and no orders are placed.

- **The model plans, code guarantees:** the agent states the occasion and needs through strict tools; an exact solver picks products, packs and prices, with diets and allergies as hard filters and delivery time weighed against price across stores.
- **Measured on 123 scripted chats** against the real model, scored in code with no AI judge: **118/123 pass, 100% of carts ready to order, 0 prompt injections obeyed.**
- **Fast and cheap:** most turns take one or two model calls, **$0.0010 a turn** and 3.7 s median; taps on the cart need no model at all.
- Every run traced in PostgreSQL, with public [Results](https://jhola.ramiyer.tech/results) and [History](https://jhola.ramiyer.tech/history) pages.

`TypeScript` `Next.js` `OpenRouter` `Zod` `PostgreSQL` `Redis` · [Live](https://jhola.ramiyer.tech) · [Results](https://jhola.ramiyer.tech/results) · [Code](https://github.com/iyerbrah/Jhola)

<br clear="right">

<a href="https://plainsight.ramiyer.tech"><img align="right" width="380" src="assets/plainsight.jpg" alt="Plainsight: first-look charts with every checked number marked"></a>

### [Plainsight](https://github.com/iyerbrah/Plainsight) · AI data analyst agent

Drop in CSV, Excel or JSON files. Plainsight cleans them and says what it changed in plain words, briefs you with charts, and answers follow-up "why" questions in a thread, with numbers checked against the query that produced them. Take the analysis home as a runnable Jupyter notebook.

- **Every number checked:** a multi-step agent writes read-only SQL (single-SELECT allow-list via sqlglot, read-only DuckDB) and runs statistics in a locked-down Python sandbox; code checks each number against the row and column its claim names.
- **Measured honestly:** 197 questions × 3 passes against checked reference queries, **89% right**, 87% on the half never used for tuning; charts 11/12, statistics 6/6. The bars were set before any run, and the ones it missed are shown with replays of what went wrong.
- **Model output treated as untrusted code:** nothing but a read-only SELECT reached the database in any adversarial run, and a sandbox escape I found in review is closed with a regression test.
- **$0.0011 per right answer.**

`Python` `FastAPI` `DuckDB` `sqlglot` `SciPy` `OpenRouter` · [Live](https://plainsight.ramiyer.tech) · [Scorecard](https://plainsight.ramiyer.tech/scorecard) · [How it's built](https://plainsight.ramiyer.tech/how) · [Code](https://github.com/iyerbrah/Plainsight)

<br clear="right">

## How I build

The same six rules in all three agents, each with where to see it live: [ramiyer.tech/agents.html](https://ramiyer.tech/agents.html).

| | |
| --- | --- |
| **The model plans; code guarantees** | Prices, totals, carrier values and whether a query may run are code, not model output. |
| **Every claim cites its source** | Extracted values quote their document; answers point at the query behind each number. |
| **Evals in CI, misses in public** | Code-scored evals on the real model, with every failure and its reason published. |
| **Every run traced** | Each model call is logged with cost and latency, and runs can be replayed step by step. |
| **Nothing irreversible without a person** | A broker approves before any carrier sees a submission; the shopping agent has no tool to order or pay. |
| **The cheapest model that clears the bar** | Bars set first, candidates tried cheapest first: $0.0017 a submission, $0.0010 a turn, $0.0011 a right answer. |

## Skills

| | |
| --- | --- |
| **Forward-deployed** | Requirements gathering, live demos, API and OAuth integrations, success metrics, launch support |
| **AI engineering** | OpenAI, Anthropic and Gemini APIs, OpenRouter, tool calling, structured outputs, agent loops, browser agents (Playwright), RAG |
| **Evals and safety** | Simulated-user evals, code-scored evals, model bake-offs on cost and quality, CI eval gates, grounding checks, sandboxing, prompt-injection defense |
| **Production** | FastAPI, Next.js, PostgreSQL, DuckDB, Redis, Docker, Linux, nginx, GitHub Actions (CI/CD), LLM tracing |
| **Languages** | Python, TypeScript, SQL (AI-assisted development with Claude Code) |

**BITS Pilani, Hyderabad** · Dual degree: M.Sc. Physics + B.E. Mechanical Engineering, Minor in Finance · 2022 – 2027

[Say hello on LinkedIn](https://www.linkedin.com/in/iyer-ram/) or see [ramiyer.tech](https://ramiyer.tech).
