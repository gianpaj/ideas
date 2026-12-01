# Security bounties: HackerOne, Bugcrowd, Immunefi, Sherlock, Cantina

Researched 2026-11-30. The biggest bounty market moves about $89M a year
through its leader. Its platforms earn from subscriptions and triage, not from
a cut of bounties. AI agents have broken open pay-per-finding at the low end.

Labels: **[S]** sourced, **[E]** estimated (maths shown), **[G]** guessed.
"Not found" means I searched and found no source.

## Summary

- HackerOne, the largest platform, paid researchers $89.1M from July 2025 to
  June 2026 [S]. After 14 years, the category leader's yearly bounty volume is
  still under $100M.
- HackerOne dropped its 20% bounty fee around 2016 and sells SaaS
  subscriptions [S]. Revenue is undisclosed. Every estimate found is 3x to 30x
  what a take rate on bounties would give [E].
- AI agents increased submission volume 2x to 4x in 2026 (HackerOne +130% YoY
  in Q3; Bugcrowd queues +334% in three weeks) [S]. Platforms responded with
  ID checks, reputation gates, bans and AI triage. Automated agents now
  handle nearly 50% of HackerOne's volume [S].
- Money attracts slop. curl's confirmed-report rate fell from over 15% to
  under 5% [S]. It ended its paid bounty and kept a free reporting channel.
  HackerOne paused its open-source Internet Bug Bounty and cut its rewards
  by 76% to 89% [S].
- Agent companies use bounty platforms as a showroom, then sell direct. XBOW
  topped HackerOne's US leaderboard, stopped chasing it, and raised at a $1B+
  valuation [S]. Code4rena wound down in May 2026. Sherlock's docs mark its
  audit contests as replaced by an AI "Audit Engine" [S].

## Platforms

### HackerOne

**Product.** Companies post programs: a scope (apps, APIs, code) and a reward
table. Freelance security researchers find vulnerabilities and file reports.
HackerOne triages them. The customer validates, fixes and pays. A typical task
is one valid finding, such as an XSS, an IDOR or an auth bypass. Programs are
either paid bounties or unpaid vulnerability disclosure programs (VDPs). It
also sells pentests ("PTaaS"), and since January 2026 an "Agentic PTaaS" [S,
The Register 2026-02-18].

**Money.**

- Pricing is quote-based. Customers pay "a committed platform subscription plus
  prepaid credits." Editions are Professional, Enterprise and Enterprise Plus
  [S, hackerone.com/h1-pricing, accessed 2026-11-30].
- "A rewards service fee applies to the bounty program and is confirmed in the
  quote." No percentage is published [S, same].
- The original 20% reward fee was "retired ... six years ago" (about 2016).
  Customers "are now charged via a SaaS subscription" [S, TechTarget
  2022-10-26, quoting HackerOne CISO Chris Evans].
- The open-source IBB page states a 5% payment processing fee on top of cash
  bounties [S, hackerone.com/company/internet-bug-bounty, accessed
  2026-11-30]. Whether this applies to enterprise programs: not found.
- Third-party estimate of platform fees: $50k to $150k+ a year for a
  self-managed bounty program [S, Vendr, accessed 2026-11-30; not
  HackerOne-confirmed].
- The customer sets the reward table and approves each payout. Bounties are
  separate from the subscription [S, h1-pricing]. Escrow is not mentioned.
  Currency: USD [G].
- Payout trigger: the customer accepts a triaged valid report.

**Traction.**

| Metric | Value | Source, date |
|---|---|---|
| Bounties paid, Jul 2025–Jun 2026 | $89.1M (record) | [S] HackerOne Security Research Report 2026 |
| Bounties paid, "2025" report year | $81M, +13% YoY | [S] HackerOne press release 2025-10-01 |
| Cumulative paid | >$300M by Oct 2023 | [S] HackerOne press release 2023-10-26 |
| Cumulative paid, mid-2026 | ~$524M | [E] see Economics |
| Valid reports analyzed, 2026 report | 92,194 | [S] HackerOne report 2026 |
| Programs with AI in scope | 1,121 (+270%) | [S] press release 2025-10-01 |
| Researchers / customers | not found | — |
| Revenue | undisclosed; Similarweb est. $50–75M | [S] Similarweb, May 2026 (third-party estimate) |
| Funding | ~$159M total; Series E Jan 2022 at ~$841M post | [S] third-party profiles (siliconvalleyinvestclub, ecosistemastartup); unverified |
| Layoffs | 12% of staff, Aug 2023 | [S] Axios 2023-08-04 |

Note: $89.1M / $81M = +10%. One secondary summary says +18%. HackerOne may
have restated the prior year. I could not confirm which.

**Status.** Growing bounty volume, record report volume, heavy AI investment
("Hai" agents, Agentic PTaaS, agentic credits). The open-source arm is in
retreat: IBB paused in April 2026 and its reward table was cut in May 2026
[S, InfoWorld 2026-04-03; The Register 2026-05-21].

### Bugcrowd

**Product.** Same model as HackerOne: managed bug bounties, VDPs, pentests
and attack-surface management. It added AI offense through the Mayhem
Security acquisition (November 2025) and "Savant Pathseeker" agentic
pentesting [S, Help Net Security 2025-11-04; bugcrowd.com banner].

**Money.** Pricing is not published. Take rate: not found. Payout currency
and escrow: not found.

**Traction.**

| Metric | Value | Source, date |
|---|---|---|
| Funding round | $102M strategic growth, led by General Catalyst | [S] TechCrunch 2024-02-12 |
| Total funding | "just over $180M" | [S] TechCrunch 2024-02-12 |
| Valuation | >$1B, "sources close to the deal" | [S] VentureBeat 2024-02 |
| Revenue | "yet to achieve $100M"; grew >40% in 2023 | [S] CEO Dave Gerry, via Yahoo/TechCrunch 2024-02-12 |
| Researchers | "500K+ hackers" | [S] TechCrunch headline 2024-02-12 |
| Mayhem deal | "nearly doubled its valuation" (company claim) | [S] SecurityWeek 2025-11 |
| Bounties paid (yearly or cumulative) | not found | — |

**Status.** Pivoting to "AI-powered, human-led" testing. In March 2026 it
published the most specific anti-slop penalties of the five (see Coding
agents).

### Immunefi

**Product.** Web3 bug bounties. Crypto protocols post programs, often with
critical rewards tied to funds at risk. Whitehats find smart-contract and
infrastructure bugs. Immunefi also runs audit competitions, managed triage
and a "Vaults" product [S, immunefi.com/bug-bounty-program, accessed
2026-11-30].

**Money.**

- Default: a 10% platform fee on payouts, charged to the project on top of
  the bounty [S, same page: the subscription "removes the 10% platform fee on
  all payouts"; a 2022 community note also lists a 10% performance fee].
- Alternative: "BBP Subscription", an annual flat fee with zero commission on
  payouts. Price not published [S, same page].
- Currency: crypto, typically stablecoins or project tokens [G]. Escrow:
  "Vaults" exists; terms not found.

**Traction.**

| Metric | Value | Source, date |
|---|---|---|
| Cumulative paid | $66M | [S] Cointelegraph, Dec 2022 |
| Cumulative paid | $100M | [S] The Block 2024-06-20 |
| Cumulative paid | $140.8M (Jun 2026), $143.1M (Jul 2026) | [S] The Block 2026-08-10 |
| Paid in July 2026 | $2.32M | [S] The Block 2026-08-10 |
| Cumulative paid | $144.7M by 2026-09-30, $18.4M in 2026 | unverified: one search snippet; source page not located |
| Largest payout | $10M (Wormhole) | [S] immunefi.com/bug-bounty-program |
| $1M+ single bugs | 29; 10,000+ paid reports | [S] Immunefi X post Oct 2026, via Solana Compass (secondary) |
| Registered researchers | 83,000+ | [S] immunefi.com, accessed 2026-11-30 |
| Funding | $24M Series A | [S] TechCrunch 2022-09-22 |
| Revenue | not found | — |

**Status.** Consolidating. It absorbed Code4rena's customers and wardens
in May 2026 [S, The Block 2026-05-13]. It now sells subscriptions next to
the 10% fee.

### Sherlock

**Product.** Smart-contract audit contests: a protocol funds a fixed prize
pool and many "Watsons" compete to find bugs in a time box. Example: Ripple
XRP Ledger contest, 2026-04-13 to 2026-04-27, max pool $550,000 [S, The
Block 2026-04]. Sherlock also sells collaborative audits, bug bounties and
exploit coverage. It says it pays protocols "up to $2M in the event of a
missed vulnerability" [S, github.com/sherlock-protocol/sherlock-reports,
undated].

**Money.** Contest pricing: not found. Payout trigger: judged valid,
deduplicated findings share the pool. Who pays: the protocol funds the pool
[G].

**Traction.** Total paid to Watsons: not found. "1500+ audits / security
reviews" [S, sherlock.xyz, accessed 2026-11-30]. "More than 200 high-profile
security engagements" in H1 2026 [S, Decrypt sponsored release 2026-08-18].
Funding and revenue: not found.

**Status.** Moving from human contests to AI orchestration. "Audit Engine"
(announced 2026-08-18) runs frontier LLMs, AI auditors and human researchers
on the same code. Sherlock then judges, validates and dedupes the findings
[S, Decrypt 2026-08-18]. Its docs file contest pages under a path named
"audit-contests-deprecated-replaced-by-audit-engine" [S,
docs.sherlock.xyz/llms.txt, accessed 2026-11-30]. The marketing site still
sells contests [S, sherlock.xyz].

### Cantina

**Product.** Web3 bug bounties, contest-style "competitions" and audits.
Competitions draw "hundreds" of researchers chosen by reputation [S,
cantina.xyz/solutions/competitions]. Bounty triage is hybrid: "AI filters"
submissions, then human triagers decide. Findings flow into "Clarion", its
agentic security platform [S, cantina.security/solutions/bounties, accessed
2026-11-30]. Customers named: Coinbase, Uniswap, Aave, Morpho; Robinhood
bounty from 2026-09-08 [S, same pages].

**Money.** Three bounty pricing options: "flat percentage on bounties paid
out", "fixed annual fee with triaging support", "monthly subscriptions with
triaging support" [S, Cantina bounty page via search snippet]. Percentages and
prices: not found.

**Traction.**

| Metric | Value | Source, date |
|---|---|---|
| Total paid out | $57.2M | [S] cantina.xyz/opportunities, accessed 2026-11-30 |
| Payouts available | $59.3M | [S] same |
| Vulnerabilities found | 8,527 | [S] same |
| Researchers | 26,572 | [S] same |
| Earlier snapshot | $56.8M paid, 25,148 researchers | [S] search snippet, undated |
| Invalid share of submissions | 60–80% | [S] cantina.security/solutions/bounties |
| Revenue, funding | not found | — |

The brief's "$54.8M in Sept 2026" and "23,149 researchers": not verified.

**Status.** Growing. It is one of the Web3 survivors after Code4rena.

### Code4rena (brief)

Zellic bought it in 2024. It announced a wind-down on 2026-05-13. Open
contests ran to completion, and Immunefi took over customers and wardens [S,
The Block 2026-05-13; Crypto Times 2026-05-13]. A dev.to claim that Zellic's
"V12" AI findings were excluded from Code4rena payouts: not verified. Another
report covers its death in detail.

### Comparison

| | HackerOne | Bugcrowd | Immunefi | Sherlock | Cantina |
|---|---|---|---|---|---|
| Posts work | Enterprises, govts | Enterprises | Crypto protocols | Crypto protocols | Crypto protocols, fintech |
| Does work | Researchers + hackbots | Researchers | Whitehats | Watsons + AI | Researchers |
| Format | Open bounty, VDP, pentest | Same | Open bounty, competitions | Time-boxed contest pool, AI audit | Bounty, competition |
| Fee model | SaaS + undisclosed rewards fee (20% retired ~2016) | not found | 10% on payouts or flat subscription | not found | %, annual fee or monthly sub |
| Yearly paid | $89.1M (FY to Jun 2026) | not found | ~$21M [E] | not found | not found |
| Cumulative paid | ~$524M [E] | not found | $143.1M (Jul 2026) | not found | $57.2M |
| Funding | ~$159M [unverified] | >$180M | $24M+ | not found | not found |
| Trajectory | Growing, AI-first | Pivot to AI + humans | Consolidating | Contests to AI engine | Growing |

## Economics

**HackerOne cumulative paid [E].**
Yearly paid before the 2025 report: $81M / 1.13 = $71.7M (Jul 2023–Jun 2024).
Oct 2023 to Jun 2024 is 9 of those 12 months: 0.75 × $71.7M = $53.8M.
$300M + $53.8M + $81M + $89.1M = **~$524M** by June 2026. This assumes even
monthly spend.

**HackerOne take-rate revenue vs estimated revenue [E].**

| Take rate on $89.1M | Implied revenue |
|---|---|
| 5% (IBB processing fee) | $4.5M |
| 20% (legacy fee) | $17.8M |

Third-party revenue estimates are $50–75M (Similarweb, May 2026) and
$115–165M ARR (template sites, inconsistent, low quality). Divide by
take-rate revenue:

- $50M / $17.8M = 2.8x; $75M / $4.5M = 16.7x.
- $165M / $4.5M = 37x.

So revenue is at least ~3x and plausibly 10x+ what a bounty cut gives. It
comes from subscriptions, triage, pentests and agentic credits. Revenue / GMV
is about $50–165M / $89M = **0.6x to 1.9x** [E]. Customers pay roughly as
much for the platform as for all the bounties.

**Bugcrowd [E].** Revenue was "approaching $100M" in Feb 2024. If its
bounty GMV were near HackerOne's, revenue/GMV would again be near 1x. Its
GMV is not found, so this stays a guess [G].

**Immunefi [E].**
$143.1M (Jul 2026) − $100M (Jun 2024) = $43.1M over ~25 months.
$43.1M / 25 × 12 = **~$20.7M a year** in bounties.
At 10% on all of it: **~$2.1M a year** maximum fee revenue. That is too small
to run a company on. This probably explains the flat subscription and the
move into audits, triage and Vaults [G].
Cross-check: July 2026 alone was $2.32M (× 12 = $27.8M run rate) [E].

**Cantina [E].** If the brief's $54.8M (Sept 2026, unverified) is right,
$57.2M − $54.8M = $2.4M in about 2.5 months, or ~$11.5M a year. Low
confidence.

**Market size [G].** Visible platform bounty GMV: HackerOne $89M + Immunefi
~$21M + Cantina ~$10M + Bugcrowd (unknown, maybe $30–60M) ≈ **$150–180M a
year**. Big vendors also run their own programs. Google alone paid $17M in
2025 [S, Computing 2026]. Treat the total as a guess.

**Takeaway.** Bounty GMV is a cost line the platform routes, not its revenue.
The business is enterprise SaaS sold to the poster, funded from a security
budget that compliance and breach risk force companies to spend.

## Coding agents

### Agent researchers

- **XBOW.** It reached #1 on HackerOne's US reputation leaderboard [S,
  xbow.com 2025-06-24; Bloomberg 2025-06-24]. It filed ~1,060 reports:
  130 resolved, 303 triaged (mostly VDPs, which pay nothing), 208 duplicate,
  209 informative, 36 not applicable, 33 new, 125 pending [S, xbow.com].
  Resolved rate 130 / 1,060 = **12%**. Resolved + triaged = 433 / 1,060 =
  **41%** [E]. "Our security team reviewed them pre-submission to comply with
  HackerOne's policy on automated tools" [S]. Bounty dollars earned: not
  disclosed.
- On 2025-08-18 XBOW said it was "no longer focused on climbing the
  leaderboard" but stays on HackerOne [S, xbow.com]. HackerOne then split
  leaderboards so companies and AI collectives rank apart from individuals
  [S, CyberScoop 2025; HackerOne blog].
- XBOW funding: $75M Series B, total $117M [S, Help Net Security
  2025-06-25]. $120M Series C at $1B+, total $237M [S, SecurityWeek
  2026-03-18]. The leaderboard was a sales demo; the business is direct
  enterprise sales.
- HackerOne admitted hackbots in Feb 2025 "under a special set of rules"
  [S, HackerOne blog 2025-06-26]. Its line: "Treat AIs like humans and hold
  them accountable." Autonomous agents filed "560+ valid reports" in the
  2025 report year [S, press release 2025-10-01].
- **Grego AI** says its multi-agent system found a flaw risking $27.7M and
  earned a $250,000 max-severity bounty via HackenProof [S, SiliconANGLE
  2026-05-12; company claim, protocol unnamed]. The brief's "April 2026"
  date is wrong; reports date it May 2026.
- **Bounties for hacking agents are small.** "Comment and Control" prompt
  injection hijacked Claude Code Security Review, Gemini CLI Action and
  Copilot Agent in GitHub Actions. Payouts: Anthropic $100, GitHub $500,
  Google $1,337 (one outlet says undisclosed). None published a CVE [S, The
  Next Web 2026-04; SecurityWeek 2026-04; original The Register piece of
  2026-04-15 not fetched].

### AI slop and volume

| Who | What happened | Source, date |
|---|---|---|
| curl | Confirmed rate >15% in earlier years, <5% from 2025. Ended paid bounty 2026-01-31 after 87 confirmed vulns, >$100K paid | [S] Stenberg 2026-01-26 |
| curl | Back on HackerOne 2026-03-01 with **no money**. Volume 4–5x 2024 by May. Paused HackerOne 2026-07-01 to 08-03. From 2026-10-26 only HIGH/CRITICAL stay private; >90% of reports rated below HIGH | [S] daniel.haxx.se/blog/tag/hackerone |
| Open source | Agents built on OpenClaw file reports automatically against popular projects | [S] Axios 2026-03-10 |
| Bugcrowd | Queues +334% in three weeks, excluding legitimate reports | [S] Bugcrowd blog 2026-03-10 |
| HackerOne | Volume +100% after Feb 2026; Q3 2026 +130% YoY, record | [S] HackerOne blog 2026-05-29, upd. 2026-11-24 |
| HackerOne IBB | Paused submissions; rewards cut: critical $9,250→$2,257, low $597→$68 (−76% to −89%) | [S] InfoWorld 2026-04-03; The Register 2026-05-21 |
| Google OSS VRP | Stopped accepting AI-generated reports, Mar 2026 | [S] InfoWorld 2026-04-03 |
| Node.js | Keeps triage on HackerOne, stops paying without IBB funds | [S] InfoWorld 2026-04-03 |
| Nextcloud | Paused its programme in April 2026 | [S] Computing 2026 |
| Cantina | 60–80% of submissions invalid | [S] cantina.security, accessed 2026-11-30 |

The curl figures differ by source: The Register (2026-01-21) says $86K and
78 vulns; Stenberg's post says >$100K and 87. I use Stenberg's.

By mid-2026 the problem shifted from slop to *valid* volume. Stenberg now gets
"many good reports, almost all made with AI help". Torvalds calls the Linux
security list "almost entirely unmanageable" from AI-assisted duplicates [S,
The Register 2026-05-21]. HackerOne's 2026 report shows open valid reports up
131% and 70% of security leaders saying findings arrive faster than they can
fix them [S]. The bottleneck is the poster's capacity to fix, not discovery.

### Platform policies

- **HackerOne.** Researchers are responsible for quality "regardless of
  whether a human or tool produced the draft". Spam is banned. ID
  verification is required to submit to bounty programs (Jul–Sep 2026).
  Customers can set submission thresholds (Oct 2026). Trusted-researcher
  routing [S, HackerOne blog upd. 2026-11-24]. XBOW-era rule: a human checks
  automated findings before submitting [S, xbow.com 2025-06-24]. HackerOne
  says it does not train generative models on researcher reports, after
  backlash over Agentic PTaaS [S, The Register 2026-02-18].
- **Bugcrowd.** Permanent ban for submission farming. ID verification after
  10 invalid reports. 30-day suspension when 10 straight invalid reports are
  unvalidated AI output. Enforcement against "launch squatting" [S, Bugcrowd
  2026-03-10]. "Automated or unverified outputs are not accepted as valid
  submissions" [S, The Register 2026-02-18]. Reputation priority queue and
  badges for proven researchers [S, Bugcrowd blog, 2026].
- **Cantina, Immunefi.** AI pre-filter plus human triagers [S, their pages].
- AI-use disclosure rules: not found on any platform.

### Triage cost

No platform publishes triage cost per report. What is published:

- HackerOne: triage throughput ~2.4x the prior year in October 2026; agents
  handle close to 50% of volume (spam, duplicate, informative, N/A closures);
  more human triagers hired, numbers not given [S, HackerOne blog upd.
  2026-11-24].
- Bugcrowd: slop "place[s] significant strain on triage teams"; no figures
  [S, 2026-03-10].

### Who wins

- **Platforms with triage automation and enterprise contracts** (HackerOne,
  Bugcrowd). AI volume raises demand for their filtering, and SaaS revenue
  does not depend on bounty volume [E from Economics].
- **AI offense companies selling direct** (XBOW $1B+, Mayhem bought by
  Bugcrowd) [S].
- **Top humans using AI.** Reputation lanes give them priority [S].
- **Losers:** open-source maintainers, unfunded programs (IBB, curl),
  low-reputation researchers, and contest platforms whose output AI now
  copies (Code4rena closed; Sherlock contests marked deprecated) [S].
  Researcher Jakub Ciolek quit bounty work and calls discovery-first
  "becoming obsolete" [S, The Register 2026-05-21].

## What failed and why

| What | Outcome | Why (sourced where stated) |
|---|---|---|
| HackerOne 20% reward fee | Retired ~2016 for SaaS | Take on bounties too small and lumpy [G]; stated reason not found |
| Immunefi pure 10% fee | Subscription added | ~$21M/yr GMV gives ≤$2M fee revenue [E] |
| curl paid bounty | Ended Jan 2026 | Cash drew AI slop; confirmed rate <5% [S] |
| Internet Bug Bounty | Paused Apr 2026; rewards −76% to −89% | "Balance between findings and remediation capacity ... has substantively shifted" [S]; sponsor-funded pool [S] |
| Code4rena | Wind-down May 2026 | Stated cause not found in sources read |
| Sherlock contests | Docs mark them replaced by Audit Engine | AI orchestration does the contest's job [G from product framing] |
| Open, anonymous pay-per-finding | Replaced by ID checks and reputation gates | Agents make submissions near-free [S] |
| Single human leaderboard | Split for AI collectives | XBOW topped it [S] |

## Lessons

### For a code bounty marketplace

1. **Do not plan on a take rate.** The largest bounty platform routes $89M a
   year. A 10% to 20% cut is $9M to $18M. HackerOne left the % model a
   decade ago. Charge posters a subscription for verification and triage.
2. **Verification is the product.** In security, the platform's value is
   saying "this finding is real". In code bounties, it is saying "this PR
   works and is safe to merge": tests, CI, review. Build the verifier first.
3. **Expect 2x to 4x volume from agents on day one.** Budget for automated
   triage that closes ~50% of submissions, like HackerOne's Hai.
4. **Gate solvers by identity and reputation.** ID before payout, rate limits
   for new accounts, bans for farming, a fast lane for proven solvers.
   Every major platform converged on this in 2026.
5. **Make an accountable operator own each agent.** "Treat AIs like humans";
   a human checks before submitting; agents rank apart from humans.
6. **The poster's review capacity is the real ceiling.** Open valid reports
   rose 131%. For code, maintainers' review time will cap throughput, not
   solver supply.
7. **Agent companies may skip you.** XBOW used the leaderboard as marketing,
   then sold direct. A poster with an agent subscription can run the agent
   itself. Security has a forced budget (compliance, breach cost); general
   code tasks do not [G].
8. **Unpaid or sponsor-funded open-source bounties do not survive AI volume.**
   curl and IBB show it. Paid work needs a paying customer behind it.

### For the mentorship marketplace

1. **Verified humans get scarcer as AI output gets cheaper.** Security now
   pays for reputation lanes and ID-verified researchers. That supports
   "vetted senior engineer" as the core asset.
2. **Commission alone stays small.** The security precedent says revenue
   comes from the buyer-side subscription (teams paying for access and
   curation), not from a cut of sessions.
3. **Build anti-slop gates early.** AI-generated mentor profiles and
   low-effort answers are the same threat as AI bug reports.
4. **A code bounty marketplace is not clearly bigger.** Its closest mature
   analog has a ~$89M/yr leader GMV after 14 years. It also has a compliance
   budget that general code work lacks. A code bounty market's TAM is likely
   smaller per unit of effort than security's, not larger [G].

## Sources

HackerOne

- [HackerOne Security Research Report 2026 (10th ed.)](https://www.hackerone.com/report)
  — data Jul 2025–Jun 2026; accessed 2026-11-30
- [HackerOne press release: 210% spike in AI vulnerability reports](https://www.hackerone.com/press-release/hackerone-report-finds-210-spike-ai-vulnerability-reports-amid-rise-ai-autonomy)
  — 2025-10-01
- [HackerOne press release: hackers surpass $300M](https://www.hackerone.com/press-release/hackers-surpass-300-million-all-time-earnings-hackerone-platform)
  — 2023-10-26
- [HackerOne pricing](https://www.hackerone.com/h1-pricing) — accessed 2026-11-30
- [HackerOne Internet Bug Bounty page](https://www.hackerone.com/company/internet-bug-bounty)
  — accessed 2026-11-30 (5% processing fee)
- [TechTarget: Researchers criticize HackerOne](https://www.techtarget.com/searchsecurity/news/252526562/Researchers-criticize-HackerOne-over-triage-mediation-woes)
  — 2022-10-26
- [Vendr: HackerOne buyer guide](https://www.vendr.com/buyer-guides/hackerone)
  — accessed 2026-11-30
- [Similarweb: HackerOne company profile](https://www.similarweb.com/company/hackerone.com)
  — May 2026 estimate
- [Silicon Valley Invest Club: HackerOne](https://siliconvalleyinvestclub.com/companies/hackerone/)
  — accessed 2026-11-30 (funding, unverified)
- [Axios: HackerOne lays off 12%](https://www.axios.com/2023/08/04/hackerone-layoffs-12-percent-workforce)
  — 2023-08-04
- [HackerOne blog: Navigating the AI Wave](https://www.hackerone.com/blog/ai-driven-report-volume-insights-and-actions)
  — 2026-05-29, updated 2026-11-24
- [HackerOne blog: 5 months of hackbot activity](https://www.hackerone.com/blog/ai-hackbots-security-testing-update)
  — 2025-06-26
- [HackerOne blog: leaderboard update, AI vs human](https://www.hackerone.com/blog/hackerone-leaderboard-update-ai-vs-human)
  — 2025, exact date not confirmed
- [The Register: HackerOne AI policy](https://www.theregister.com/2026/02/18/hackerone_ai_policy/)
  — 2026-02-18
- [InfoWorld: Internet Bug Bounty hits pause](https://www.infoworld.com/article/4154210/internet-bug-bounty-program-hits-pause-on-payouts.html)
  — 2026-04-03
- [Privacy Guides: HackerOne pauses IBB](https://www.privacyguides.org/news/2026/04/17/hackerone-pauses-internet-bug-bounty/)
  — 2026-04-17
- [The Register: HackerOne takes an axe to IBB rewards](https://www.theregister.com/security/2026/05/21/hackerone-takes-an-axe-to-its-bug-bounty-rewards/5244458)
  — 2026-05-21

XBOW and agent payouts

- [XBOW: Top 1, how XBOW did it](https://xbow.com/blog/top-1-how-xbow-did-it)
  — 2025-06-24
- [XBOW: XBOW on HackerOne, what's next](https://xbow.com/blog/xbow-on-hackerone-whats-next)
  — 2025-08-18
- [Bloomberg: One of the best hackers in the country is an AI bot](https://www.bloomberg.com/news/articles/2025-06-24/one-of-the-best-hackers-in-the-country-is-an-ai-bot)
  — 2025-06-24
- [Help Net Security: XBOW raises $75M](https://www.helpnetsecurity.com/2025/06/25/xbow-ai-funding/)
  — 2025-06-25
- [SecurityWeek: XBOW raises $120M at $1B+](https://www.securityweek.com/autonomous-offensive-security-firm-xbow-raises-120m-at-1b-valuation/)
  — 2026-03-18
- [CyberScoop: Is XBOW's success the end of human bug hunting?](https://cyberscoop.com/is-xbows-success-the-beginning-of-the-end-of-human-led-bug-hunting-not-yet/)
  — 2025
- [SiliconANGLE: Grego AI claims $250,000 bounty](https://siliconangle.com/2026/05/12/ai-security-startup-grego-ai-debuts-claims-record-250000-bounty-ai-found-exploit/)
  — 2026-05-12
- [The Next Web: Anthropic, Google, Microsoft paid AI agent bounties](https://thenextweb.com/news/ai-agents-hijacked-prompt-injection-bug-bounties-no-cve)
  — 2026-04
- [SecurityWeek: Claude Code, Gemini CLI, Copilot agents prompt injection](https://www.securityweek.com/claude-code-gemini-cli-github-copilot-agents-vulnerable-to-prompt-injection-via-comments/)
  — 2026-04

curl and open source

- [Daniel Stenberg: The end of the curl bug bounty](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/)
  — 2026-01-26
- [Daniel Stenberg: hackerone tag (posts 2026-02-25, 05-26, 06-15, 10-20)](https://daniel.haxx.se/blog/tag/hackerone/)
  — accessed 2026-11-30
- [The Register: curl ends bug bounty](https://www.theregister.com/2026/01/21/curl_ends_bug_bounty/)
  — 2026-01-21
- [Axios: AI agents spam the volunteers securing open-source software](https://www.axios.com/2026/03/10/ai-agents-spam-the-volunteers-securing-open-source-software)
  — 2026-03-10
- [Computing: Bug bounty platforms battle AI slop](https://www.computing.co.uk/news/2026/security/bug-bounty-platforms-battle-ai-slop)
  — 2026, after April

Bugcrowd

- [Bugcrowd: Policy changes to address AI slop](https://www.bugcrowd.com/blog/bugcrowd-policy-changes-to-address-ai-slop-submissions/)
  — 2026-03-10
- [TechCrunch: Bugcrowd raises $102M](https://techcrunch.com/2024/02/12/bugcrowd-snaps-up-102m-for-a-bug-bounty-security-platform-that-taps-500k-hackers)
  — 2024-02-12
- [VentureBeat: Bugcrowd reaches $1B valuation](https://venturebeat.com/security/bug-bounty-leader-bugcrowd-reaches-1-billion-valuation-with-latest-funding)
  — 2024-02
- [Yahoo Finance: Bugcrowd raises $102M](https://uk.finance.yahoo.com/news/bugcrowd-raises-102-million-general-101030901.html)
  — 2024-02-12
- [Help Net Security: Bugcrowd acquires Mayhem](https://www.helpnetsecurity.com/2025/11/04/bugcrowd-mayhem-security-acquisition/)
  — 2025-11-04
- [SecurityWeek: Bugcrowd acquires Mayhem](https://www.securityweek.com/bugcrowd-acquires-application-security-firm-mayhem/)
  — 2025-11

Immunefi and Code4rena

- [Immunefi bug bounty program page](https://immunefi.com/bug-bounty-program/)
  — accessed 2026-11-30
- [The Block: July 2026 hacks, Immunefi payouts](https://theblock.co/news/defi/2026-08-10-crypto-hacks-july-immunefi-411246)
  — 2026-08-10
- [The Block: Immunefi passes $100M](https://www.theblock.co/post/301025/web3-immunefi-ethical-hacker-payouts)
  — 2024-06-20
- [Cointelegraph: Immunefi $66M](https://cointelegraph.com/news/immunefi-says-it-has-facilitated-66m-in-bug-bounty-payouts-to-whitehats-since-inception)
  — Dec 2022
- [TechCrunch: Immunefi raises $24M Series A](https://techcrunch.com/2022/09/22/web3-bug-bounty-platform-immunefi-raises-24m-for-its-series-a-funding-round)
  — 2022-09-22
- [Solana Compass: Immunefi](https://solanacompass.com/projects/immunefi)
  — Oct 2026 figures, secondary
- [The Block: Immunefi to absorb Code4rena customers](https://www.theblock.co/news/regulation/2026-05-13-immufefi-absorb-code4rena-bug-bounty-customers-shutdown-decision-401179)
  — 2026-05-13
- [Crypto Times: Code4rena announces wind-down](https://www.cryptotimes.io/2026/05/13/code4rena-announces-wind-down-after-securing-billions-in-defi/)
  — 2026-05-13

Cantina and Sherlock

- [Cantina opportunities (stats)](https://cantina.xyz/opportunities)
  — accessed 2026-11-30
- [Cantina bounties](https://www.cantina.security/solutions/bounties)
  — accessed 2026-11-30
- [Cantina competitions](https://cantina.xyz/solutions/competitions)
  — accessed 2026-11-30
- [Sherlock reports repo (coverage claim)](https://github.com/sherlock-protocol/sherlock-reports)
  — undated
- [Decrypt (sponsored): Sherlock unveils Audit Engine](https://decrypt.co/375876/sherlock-unveils-audit-engine-as-ai-security-race-accelerates)
  — 2026-08-18
- [Sherlock: Why we built Audit Engine](https://sherlock.xyz/post/why-we-built-sherlock-audit-engine)
  — 2026-08
- [Sherlock docs index](https://docs.sherlock.xyz/llms.txt) — accessed 2026-11-30
- [Sherlock homepage](https://www.sherlock.xyz) — accessed 2026-11-30
- [The Block: Sherlock and Ripple $550K contest](https://www.theblock.co/amp/post/397376/sherlock-and-ripple-launch-550k-security-audit-contest-to-secure-upcoming-features-on-the-xrp-ledger)
  — 2026-04
