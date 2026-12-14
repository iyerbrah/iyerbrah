"""Build the profile README and its banner from one table of figures.

Every figure comes from a public eval page; re-read them before each build:
  https://quoterunner.ramiyer.tech/evals
  https://jhola.ramiyer.tech/results
  https://plainsight.ramiyer.tech/scorecard

Run with any Python that has Playwright (for the banner PNG), e.g.
  ~/Code/QuoteRunner/.venv/bin/python tools/build.py
Set CHROME to a Chromium binary if the venv's own browser isn't installed.
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

FIG = {
    "tests": "1,640",  # Jhola 592 + Plainsight 525 + QuoteRunner 523
    "qr_sent": "2,081", "qr_subs": "303", "qr_extract": "99.8%", "qr_values": "912", "qr_cites": "1,217",
    "qr_unseen": "8/8", "qr_memo": "29/29", "qr_cost": "$0.0017", "qr_carriers": "6",
    "jh_products": "4,036", "jh_chats": "123", "jh_pass": "118", "jh_ready": "100%", "jh_turn": "$0.0010",
    "jh_median": "3.7 s",
    "ps_items": "197", "ps_right": "89%", "ps_exam": "87%", "ps_cost": "$0.0011", "ps_charts": "11/12",
    "ps_stats": "6/6",
}

BANNER = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600;700&family=IBM+Plex+Mono&display=swap');
body {{ margin:0; width:1800px; height:560px; font-family:'IBM Plex Sans',sans-serif; color:#f1ede4;
  background: radial-gradient(60% 90% at 0% 100%, #3a2f5a 0%, transparent 60%),
              radial-gradient(50% 80% at 100% 0%, #3b3326 0%, transparent 60%), #14131c; overflow:hidden; }}
.grid {{ position:absolute; inset:0; background-image: linear-gradient(rgba(255,255,255,.035) 1px, transparent 1px),
  linear-gradient(90deg, rgba(255,255,255,.035) 1px, transparent 1px); background-size:40px 40px; }}
.l {{ position:absolute; left:96px; top:84px; width:1000px; }}
.who {{ font-weight:600; font-size:26px; color:#c9c4ba; letter-spacing:.02em; }}
h1 {{ font-size:76px; line-height:1.12; margin:18px 0 22px; font-weight:700; }}
.sub {{ font-size:30px; line-height:1.4; color:#bdb8ae; }}
.foot {{ font-family:'IBM Plex Mono',monospace; font-size:22px; color:#8d887f; margin-top:58px; }}
.foot i {{ display:inline-block; width:14px; height:14px; border-radius:50%; background:#4cc27a; margin-right:12px; }}
.r {{ position:absolute; right:84px; top:58px; width:536px; display:grid; gap:16px; }}
.c {{ border-radius:16px; padding:17px 28px 15px; border-left:6px solid var(--a); background:var(--bg); }}
.c b {{ color:var(--a); font-size:19px; letter-spacing:.05em; }} .c span {{ font-size:19px; color:#d8d3c8; margin-left:10px; }}
.n {{ font-size:44px; font-weight:700; margin:6px 0 2px; }} .d {{ font-size:19px; color:#d8d3c8; }}
</style></head><body><div class="grid"></div>
<div class="l"><div class="who">RAM IYER</div><h1>I build AI agents<br>that ship to production.</h1>
<div class="sub">The model plans. Code guarantees what's true,<br>and evals in public measure the result.</div>
<div class="foot"><i></i>AI Engineer Intern @ Anibrain &nbsp;·&nbsp; BITS Pilani '27</div></div>
<div class="r">
<div class="c" style="--a:#f2c14e;--bg:#123a33"><b>QUOTERUNNER</b><span>insurance-broker agent</span>
<div class="n">{qr_sent} / {qr_sent}</div><div class="d">values reached carrier portals as approved, 0 invented</div></div>
<div class="c" style="--a:#f5a524;--bg:#1f2b5c"><b>JHOLA</b><span>shopping agent for hosts</span>
<div class="n">{jh_pass} / {jh_chats}</div><div class="d">scripted chats pass on the real model, scored in code</div></div>
<div class="c" style="--a:#e4f36b;--bg:#241b3d"><b>PLAINSIGHT</b><span>data analyst agent</span>
<div class="n">{ps_right}</div><div class="d">right on {ps_items} data questions over 3 passes</div></div>
</div></body></html>"""

README = """<img src="assets/banner.png" alt="Ram Iyer: I build AI agents that ship to production. QuoteRunner: {qr_sent} of {qr_sent} values reached carrier portals as approved, 0 invented. Jhola: {jh_pass} of {jh_chats} scripted chats pass on the real model. Plainsight: {ps_right} right on {ps_items} data questions over 3 passes." width="100%">

<p align="center">
  <a href="https://ramiyer.tech"><b>Portfolio</b></a> ·
  <a href="https://ramiyer.tech/agents.html"><b>How I build agents</b></a> ·
  <a href="https://quoterunner.ramiyer.tech">QuoteRunner</a> ·
  <a href="https://jhola.ramiyer.tech">Jhola</a> ·
  <a href="https://plainsight.ramiyer.tech">Plainsight</a> ·
  <a href="https://www.linkedin.com/in/iyer-ram/">LinkedIn</a>
</p>

I build AI agents and everything they need to be trusted: the evals that measure them, the code that checks them, and the servers they run on. Three are live, each with its evals and its failures in public.

The rule behind all of it: **the model plans; code guarantees.** Every value sent to an insurance carrier and every price in a cart is computed or checked in tested code, and an analyst's numbers come from queries it can show you, never from the model's word alone.

<table>
  <tr>
    <td align="center" valign="top" width="25%"><h3>3</h3>AI agents live, each with public evals</td>
    <td align="center" valign="top" width="25%"><h3>{jh_pass}/{jh_chats}</h3>scripted shopping chats pass on the real model</td>
    <td align="center" valign="top" width="25%"><h3>0</h3>values invented in {qr_sent} sent to carrier portals</td>
    <td align="center" valign="top" width="25%"><h3>{ps_cost}</h3>per right answer from the data analyst agent</td>
  </tr>
</table>

## Shipped

<a href="https://quoterunner.ramiyer.tech"><img align="right" width="380" src="assets/quoterunner.jpg" alt="QuoteRunner replaying a real run for a Thai restaurant"></a>

### [QuoteRunner](https://github.com/iyerbrah/QuoteRunner) · AI insurance-broker agent

A broker drops in what arrives for a new small-business account: the owner's email, last year's policy and the loss runs. QuoteRunner extracts a cited ACORD 125-style application, asks the owner only for what's missing, waits for the broker's approval, works {qr_carriers} carrier portals in a headless browser and writes an advice memo the broker signs off before the client sees anything.

- **No invented values:** every extracted value must quote the words it came from, and code reads the value back out of them. **{qr_extract} of {qr_values} values extracted correctly; 100% of {qr_cites} citations support their value.**
- **A browser agent that's safe on real forms:** the model maps field names, never values; code fills every value from the approved application. **{qr_sent} of {qr_sent} values reached the portals as approved across {qr_subs} submissions, 0 invented.** On a portal it had never seen, a bounded model fallback with every action checked in code got **{qr_unseen}** outcomes right.
- **Advice in plain rules, not model output:** coverage gaps (like liquor liability), quotes that expire before the policy starts, premiums far off last year's. The memo raised **{qr_memo}** expected flags.
- **{qr_cost} a submission** on the cheapest model that cleared every hard bar in a bake-off.

`Python` `FastAPI` `Pydantic` `Playwright` `PostgreSQL` `OpenAI` · [Live](https://quoterunner.ramiyer.tech) · [Watch it work](https://quoterunner.ramiyer.tech/replay) · [Evals](https://quoterunner.ramiyer.tech/evals) · [Code](https://github.com/iyerbrah/QuoteRunner)

<br clear="right">

<a href="https://jhola.ramiyer.tech"><img align="right" width="380" src="assets/jhola.jpg" alt="Jhola: tell me the occasion, I'll pack the jhola"></a>

### [Jhola](https://github.com/iyerbrah/Jhola) · AI shopping agent for hosts

Say "kal raat 10 log aa rahe hain movie night ke liye, 2000 tak, jaldi chahiye", typed or spoken, in English, Hindi or Hinglish, and get a complete cart from {jh_products} real products: drinks, snacks, dips, ice, cups and plates in the right amounts, inside the budget, from the fastest store worth paying for. Friends can add their own wishes to a shared cart.

- **The model plans, code guarantees:** the agent states the occasion and needs through strict tools; an exact solver picks products, packs and prices, with diets and allergies as hard filters and delivery time weighed against price across stores.
- **Measured on {jh_chats} scripted chats** against the real model, scored in code with no AI judge: **{jh_pass}/{jh_chats} pass, {jh_ready} of carts ready to order, 0 prompt injections obeyed.**
- **Fast and cheap:** most turns take one or two model calls, **{jh_turn} a turn** and {jh_median} median; taps on the cart need no model at all.
- Every run traced in PostgreSQL, with public [Results](https://jhola.ramiyer.tech/results) and [History](https://jhola.ramiyer.tech/history) pages.

`TypeScript` `Next.js` `OpenRouter` `Zod` `PostgreSQL` `Redis` · [Live](https://jhola.ramiyer.tech) · [Results](https://jhola.ramiyer.tech/results) · [Code](https://github.com/iyerbrah/Jhola)

<br clear="right">

<a href="https://plainsight.ramiyer.tech"><img align="right" width="380" src="assets/plainsight.jpg" alt="Plainsight: first-look charts with every checked number marked"></a>

### [Plainsight](https://github.com/iyerbrah/Plainsight) · AI data analyst agent

Drop in CSV, Excel or JSON files. Plainsight cleans them and says what it changed in plain words, briefs you with charts, and answers follow-up "why" questions in a thread, with numbers checked against the query that produced them. Take the analysis home as a runnable Jupyter notebook.

- **Every number checked:** a multi-step agent writes read-only SQL (single-SELECT allow-list via sqlglot, read-only DuckDB) and runs statistics in a locked-down Python sandbox; code checks each number against the row and column its claim names.
- **Measured honestly:** {ps_items} questions × 3 passes against checked reference queries, **{ps_right} right**, {ps_exam} on the half never used for tuning; charts {ps_charts}, statistics {ps_stats}. The bars were set before any run, and the ones it missed are shown with replays of what went wrong.
- **Model output treated as untrusted code:** nothing but a read-only SELECT reached the database in any adversarial run, and a sandbox escape I found in review is closed with a regression test.
- **{ps_cost} per right answer.**

`Python` `FastAPI` `DuckDB` `sqlglot` `SciPy` `OpenRouter` · [Live](https://plainsight.ramiyer.tech) · [Scorecard](https://plainsight.ramiyer.tech/scorecard) · [How it's built](https://plainsight.ramiyer.tech/how) · [Code](https://github.com/iyerbrah/Plainsight)

<br clear="right">

## At work

**AI Engineer Intern · Anibrain Digital Technologies** · Pune · Jul 2026 – present

- **SocialSync**, used daily by the marketing team: writes captions to brand guidelines and publishes to 5 social platforms through their OAuth APIs, with scheduling, validation and retries.
- **Image Studio**, in production with the design team: turns raw product photos into publish-ready posts and carousels, with a Canva integration and per-image cost and latency tracking.
- **One pipeline from photo to post:** joined the two so a raw product photo becomes a post scheduled on 5 platforms, with no manual export.
- **A sales CRM** (PostgreSQL, Docker) used by the sales team: migrated 541 opportunities with role-based access and audited imports.

**Product Development Intern · My Learning Plus** · Hyderabad · May – Jul 2024 · Funnel analysis, A/B tests and 15+ customer interviews on SMB onboarding; the redesign they drove cut drop-offs by 28% and lifted CTA conversion by 34%.

## How I build

The same six rules in all three agents, each with where to see it live: [ramiyer.tech/agents.html](https://ramiyer.tech/agents.html).

| | |
| --- | --- |
| **The model plans; code guarantees** | Prices, totals, carrier values and whether a query may run are code, not model output. |
| **Every claim cites its source** | Extracted values quote their document; answers point at the query behind each number. |
| **Evals in CI, misses in public** | Code-scored evals on the real model, with every failure and its reason published. |
| **Every run traced** | Each model call is logged with cost and latency, and runs can be replayed step by step. |
| **Nothing irreversible without a person** | A broker approves before any carrier sees a submission; a shopper presses the button. |
| **The cheapest model that clears the bar** | Bars set first, candidates tried cheapest first: {qr_cost} a submission, {jh_turn} a turn, {ps_cost} a right answer. |

## Also built

- **[IPL win probability](https://github.com/iyerbrah/ipl-chase-win-probability)**: ball-by-ball win probability for every IPL chase from 2008 to 2026; 82% accuracy on unseen seasons against a 56% baseline, with a leverage score for the tensest moments. `scikit-learn` `LightGBM`
- **[Recommender lift experiment](https://github.com/iyerbrah/personalisation-lift)**: what a video recommender is worth, from a randomised experiment on 1.36 million impressions; recommended videos got long views 4.6× as often as random ones. `pandas` `NumPy`

## Toolbox

| | |
| --- | --- |
| **Languages** | Python, TypeScript, SQL, JavaScript |
| **AI** | OpenAI, Anthropic and Gemini APIs, OpenRouter; tool calling, structured outputs, agent loops, browser agents, RAG, evals, guardrails |
| **Backend and data** | FastAPI, Next.js, Pydantic, Zod, PostgreSQL, DuckDB, Redis, Playwright, data pipelines, OAuth integrations |
| **Infrastructure** | Linux, nginx, systemd, Docker, Cloudflare, GitHub Actions (CI/CD), pytest, Vitest |
| **Data science** | pandas, NumPy, SciPy, scikit-learn, LightGBM, experiment analysis |

**BITS Pilani, Hyderabad** · Dual degree: M.Sc. Physics + B.E. Mechanical Engineering, Minor in Finance · 2022 – 2027

**Looking for** a full-time AI engineering or forward-deployed internship from January to June 2027, shipping agents that people use every day. [Say hello on LinkedIn](https://www.linkedin.com/in/iyer-ram/).
"""


def main() -> None:
    (ROOT / "README.md").write_text(README.format(**FIG), encoding="utf-8")
    html = ROOT / "tools" / "banner.html"
    html.write_text(BANNER.format(**FIG), encoding="utf-8")
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        chrome = os.environ.get("CHROME")
        browser = pw.chromium.launch(executable_path=chrome) if chrome else pw.chromium.launch()
        page = browser.new_page(viewport={"width": 1800, "height": 560})
        page.goto(html.as_uri(), wait_until="networkidle")
        page.screenshot(path=str(ROOT / "assets" / "banner.png"))
        browser.close()
    print("README.md and assets/banner.png written")


if __name__ == "__main__":
    main()
