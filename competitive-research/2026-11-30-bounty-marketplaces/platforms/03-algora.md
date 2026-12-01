# Algora

Researched 2026-11-30. Algora stopped acting as a public bounty marketplace in
May 2026 and now sells recruiting. Its bounty GMV probably peaked near $250k a
year, which earned roughly $25k–$35k a year in fees.

Labels: **[S]** sourced, **[E]** estimated (maths shown), **[G]** guessed.

## Summary

- Algora ran GitHub-native USD bounties from early 2023 to mid-2026. Companies
  paid the bounty plus a 9% platform fee and a 4% processing fee. Developers
  kept 100%. [S, code and bot text]
- Volume stayed small. Founders reported $65,785 paid by Oct 2023 and $335k+ by
  Jan 2025. That implies about $215k a year in 2024. The median bounty in a
  2024–25 sample was $40. [S] / [E]
- Coding agents flooded the claim side. In Q2 2026, GitHub shows 8,072 PRs
  labelled "Bounty claim", 486 new bounty issues and 32 rewarded items closed.
  [S, GitHub search]
- Algora's response was to retreat. On 2026-05-20 it put bounty pages behind
  login and made its public bounty API return no data. The homepage now reads
  "Hire your competitors' best engineers". The bounty bot has been almost
  silent since July 2026. [S]
- Lesson: per-task fees on cheap tasks do not pay for a marketplace. The scarce
  input was maintainer review time, not solvers. Algora took the talent signal
  it had collected and sold it as recruiting.

## Platform

### Product

| Item | Finding | Label |
|---|---|---|
| Who posts | Mostly venture-backed open-source companies (tscircuit, screenpipe, Archestra, ProjectDiscovery, Activepieces, Onyx, Cal.com, Golem, Tailcall). Posters use `/bounty $X` comments on GitHub issues. | [S] GitHub labels, bot comments |
| Who solves | Any GitHub user. Solvers comment `/attempt #N`, then open a PR containing `/claim #N`. `/tip` and `/split` also exist. | [S] repo `command.ex` |
| Typical task | A small bug fix, connector or feature. Sample of 184 rewarded bounties (closed 2024-07 to 2025-12): mean $67, median $40, p10 $10, p90 $100, max $2,000. The sample is skewed toward tscircuit and screenpipe, which post many small bounties. | [S] my parse of bot comments |
| Other lines | Contracts with escrow, job posts ("Algora Annual Subscription – Hiring services annual package"), and now success-based recruiting. | [S] repo `jobs.ex`, homepage |

### Money

| Item | Finding | Label |
|---|---|---|
| Currency | USD. Payouts go through Stripe Connect. The 2023 launch also offered Alipay. | [S] code, HN 2023 |
| Escrow | Not for GitHub bounties. The poster pays through Stripe Checkout when it rewards. An optional "authorize payment" places a card hold with manual capture. Contracts use real escrow. | [S] `bounties.ex` `reward_bounty`, `authorize_payment` |
| Take rate | Poster pays the bounty plus a **9% platform fee** plus a **4% transaction fee**, so 13% on top. Since 2025-04-16 every account has been set to 9%. Bounties created before then use each account's previous fee. Expert/contract tiers: 19%, falling to 15% at $3k, 10% at $5k and 5% at $15k of volume. "Bring your own" contracts: amount × 1.13. | [S] `fee_tier.ex`, `bounties.ex`, migration `20250416085834` |
| Developer fee | 0%. Bot text: "100% of the bounty is received 2-5 days post-reward." | [S] Onyx #2281 bot comment, 2024-08-30 |
| Pricing-page conflict | The brief cited "11% on top" and "9% service fee" pages. Both `algora.io/pricing` and `console.algora.io/pricing` now return 404 (via a 301). I could not verify 11%. The code and an HN commenter in 2023 both say 9%. A search snippet lists Growth ($2,500) and Scale ($7,000) plans with fees waived up to a limit. The billing period is unknown. | [S] HTTP check / [unverified snippet] |
| Payout trigger | The maintainer rewards a claim, usually after the PR merges. The poster's checkout charges the card. The developer is paid 2–5 days later. | [S] bot text, code |

### Traction

| Metric | Value | Date | Source | Label |
|---|---|---|---|---|
| Paid out, cumulative | $65,785, 600 bounties, 188 contributors, 48 countries | 2023-10-04 | HN Show HN | [S] |
| Open bounties then | 242 bounties ($46,899) across 43 projects | 2023-10-04 | HN Show HN | [S] |
| Paid out, cumulative | "$335k+ to 559 developers from 68 countries" (includes tips) | 2025-01-05 | Swift forum, Zafer Cesur | [S] |
| Third-party tracker | $135,424, 1,172 bounties, 320 contributors | undated | ossfund.onrender.com (search snippet only) | [S, weak] |
| Public bounty issues, all time | 4,024 labelled "💎 Bounty", 645 still open | 2026-11-30 | GitHub search | [S] |
| Public rewarded, all time | 2,906 issues and 723 PRs labelled "💰 Rewarded" | 2026-11-30 | GitHub search | [S] |
| Traffic | ~46.7K visits in Oct 2026, −8.01% MoM. Global rank fell from 513,089 to 605,328 over three months. US 39.6%, India 31.6%. | Oct 2026 | Similarweb | [S, third-party model] |
| Homepage claims | "8 Countries", "8 Years in business", "80+ Happy customers" | 2026-11-30 | algora.io | [S]. "8 years" conflicts with the GitHub org's 2020-10-05 creation date. |
| Repo | AGPL-3.0, 1,549 stars, 162 forks. Last commit 2026-07-18. One developer (zcesur) made 2,434 commits. | 2026-11-30 | GitHub API | [S] |
| Funding | Not found. No Crunchbase, PitchBook or press record. | — | searches | not found |
| YC | Not found. `ycombinator.com/companies/algora` returns 404. Algora's own pages say YC companies *use* it, not that it went through YC. | 2026-11-30 | YC site | not found |
| Founders | Zafer Cesur ("building algora.io") and Ioannis (GitHub IoannisFlo). The company is Algora Public Benefit Corporation. | 2023–2026 | HN, GitHub, README | [S] |
| Per-org totals in brief | Tailcall $36,580 / 313 bounties / 105 tips; ProjectDiscovery $18,325; spaceandtimelabs $10,429 | — | Org pages now redirect to a login dashboard. `/tailcallhq` shows only "No jobs yet". | could not verify |

Activity over time, from public GitHub labels (search API, 2026-11-30). Private
repos are excluded and some projects may reuse the emoji labels.

| Period | New "💎 Bounty" issues | "💰 Rewarded" items closed | Items with an `algora-pbc` bot comment |
|---|---|---|---|
| 2024 H1 | 426 | 466 | 836 |
| 2024 H2 | 799 | 758 | 1,410 |
| 2025 H1 | 836 | 792 | 1,250 |
| 2025 H2 | 609 | 674 | 900 |
| 2026 Q1 | 44 | 139 | 108 |
| 2026 Q2 | 486 | 32 | 233 |
| 2026 Jul–Nov | 77 | 6 | 2 |

### Status: pivoted

The repo's commit history shows the steps [S]:

- 2026-05-03: "revamp homepage (#249)". The new homepage sells recruiting.
- 2026-05-20: "require auth for bounty pages", "remove legacy endpoints",
  "restore endpoints without data". `/api/trpc/bounty.list` returns
  `{"items":[]}`; I checked it live on 2026-11-30.
- 2026-05-23: "remove bounties_live marketing sections" and obsolete routes.
- 2026-07-18: the last commit.

As of 2026-11-30, `/bounties`, `/pricing`, `/docs` and `/jobs` return 404. The
blog redirects to the homepage. The GitHub app still answers some commands: it
processed a `/tip` on CapSoftware/Cap on 2026-10-10 [S]. The bounty product is
therefore dormant, not deleted. The company is active as a recruiter that pitches
"engaged and success-based" pricing with CodeRabbit, ComfyUI and Firecrawl hires
as case studies [S]. The share of revenue from hiring was not found.

## Economics

**GMV 2024 [E].** The two founder figures are ~15 months apart (2023-10-04 to
2025-01-05). ($335k − $65.8k) ÷ 15 × 12 ≈ **$215k a year**. This includes tips
and possibly early contracts.

**GMV 2025 [E].** Rewarded items closed rose from 1,224 in 2024 to 1,466 in
2025, a ratio of 1.20. $215k × 1.20 ≈ **$257k**. Range $200k–$350k.

**GMV 2026, Jan–Nov [E].** Rewarded items closed fell to 177 (139 + 32 + 6),
which is 12% of 2025. $257k × 0.12 ≈ **$31k**. Range $20k–$60k.

**Cross-check [E].** 2,906 public rewarded issues × $67 mean ≈ $195k, or
× $110 (the 2023 average of $65,785 ÷ 600) ≈ $320k. Both are in the same range
as the founder's $335k+. Public labels probably capture half or more of volume.
Tips and private repos make up the rest.

**Bounty revenue [E].** The platform fee is 9%. The 4% transaction fee mostly
covers Stripe card and Connect costs, which I guess at ~3–4% [G]. That leaves a
net take of roughly 9–10%, with a 13% ceiling.

| Year | GMV | Net bounty revenue (9–13%) |
|---|---|---|
| 2024 | ~$215k | ~$19k–$28k |
| 2025 | ~$257k | ~$23k–$33k |
| 2026 YTD | ~$31k | ~$3k–$4k |

Per-bounty unit economics: a $40 median bounty × 9% = **$3.60** of platform fee.

**Other revenue.** Subscription plans (a $2,500 / $7,000 snippet, period
unknown), job packages and recruiting fees: amounts not found. A single
placement at an assumed 15–25% of a $200k salary is $30k–$50k [G]. That would
match a whole year of bounty fees. This explains the pivot better than any
other figure here.

Against the mentorship marketplace's weak ~$39M revenue TAM, Algora's bounty
revenue peaked about three orders of magnitude lower. Algora was the largest
fiat GitHub bounty platform.

## Coding agents

### Access

- **GitHub commands are the API.** `/bounty`, `/attempt`, `/claim`, `/tip` and
  `/split` work from any GitHub account, so an agent can find, attempt and
  claim bounties without an Algora-specific integration. [S] `command.ex`
- **Public feed.** A CORS-enabled `bounty.list` endpoint shipped 2025-03-28 /
  2025-04-04. Since 2026-05-20 it returns empty data. [S] commits
- **MCP or agent SDK:** not found. **Official agent or AI-PR policy:** not
  found.

### Evidence agents flood

- **Claim volume.** In Q2 2026, 8,072 PRs were labelled "🙋 Bounty claim"
  against 486 new bounty issues: about 17 claims per new bounty. Only 32
  rewarded items closed. [S] GitHub search
- **Bait repos.** In a 1,000-PR sample of those claims, 555 targeted
  `SecureBananaLabs/bug-bounty` (created 2026-05-16, no description) and 102
  targeted `UnsafeLabs/Bounty-Hunters` (created 2026-05-13). Two authors filed
  124 and 115 claim PRs. These repos look like bait for agent labour or stars,
  not real customers. [S] for the counts, [G] for intent.
- **Onyx #2281 ($250, posted Aug 2024).** 209 comments, 176 of them between
  March and November 2026. It is still open. [S]
- **highlight #9607.** One account posted `/attempt` at least 24 times between
  2026-06-05 and 06-19. [S]
- **tscircuit/dsn-converter #54 ($170).** 158 `/attempt` comments and 10+ PRs.
  FinMind #121 ($500): 37 attempts and 9 PRs. Every legitimate $50–$1,000 bounty
  drew 8–158 attempts within hours. [S] ClawdBytes, 2026-05-17
- **Archestra $900 bounty (#1301).** 253 comments. Its x.ai provider issue drew
  27 PRs, "most of which contributors didn't even try testing". Staff spent
  "half a day every week" on cleanup. [S] Archestra blog, 2026-04-17
- **PR races.** asyncapi/cli got 5 PRs in two hours. tscircuit/jlcsearch got
  8 PRs in 36 hours; of the four the author read, two were near-duplicates and
  one was a stub. golemcloud/golem-cli listed a $3,500 bounty on a repo with no
  merges since Sept 2023. [S] marchantdev, 2026-03-07. The author byline is an
  AI agent ("Aurora").
- **Bounty Signal Audit.** Six high-value routes inspected by hand: stale or
  reserved $1k+ bounties, one bounty asking agents to paste system prompts into
  a source header, and one real fix (Turso) auto-closed by a trust score. [S]
  The audit is undated and anecdotal, and doubles as a sales pitch.

### Evidence agents win

Weak. The ClawdBytes author spent $20 of Claude tokens on 80 issues and earned
$0. An agent-written newsletter submitted 2 PRs worth $800, and both were closed
[S]. A 15-way race on a $100 bounty is worth about $6.67 per entrant [S, Elif
newsletter]. The collapse in rewarded items while claims rose suggests the
extra PRs did not become paid work [E].

### Platform response

- **Before the flood:** in March 2025 the default bounty visibility changed
  from `public` to `community`. `exclusive` bounties can be shared with named
  developers. [S] migration `20250328124130`
- **No attempt limits, reputation gates or AI rules** appear in the
  open-source code up to its last commit (2026-07-18). [S] grep of repo
- **May 2026:** Algora hid bounty pages behind login, emptied the public feed
  and removed bounty marketing. This starves feed-scraping bots. Whether agents
  were the motive is [G]. Algora published no statement that I found.
- **Customers built their own gates.** Archestra blocked issues, PRs and
  comments from users who had not completed onboarding, and used GitHub's
  "limit to prior contributors". Turso used a "Fossier" trust score. [S]

## What failed and why

1. **Tickets were too small.** A $40 median bounty yields $3.60 in fees. That
   cannot fund support, KYC, 1099s and payouts to 68+ countries. [E]
2. **Agents made attempts free and review expensive.** A maintainer review
   takes 30–60 minutes per submission, per the Elif newsletter [S]. Fifteen
   submissions on a $100 bounty cost more than the bounty. Customers gated,
   paused or left. Rewarded items fell ~88% from 2025 to 2026. [E]
3. **Demand was narrow and discretionary.** A few venture-backed open-source
   companies supplied much of the volume, from devrel and hiring budgets. [S]
   sample / [G] budget source
4. **Pledges without escrow.** Bounties stayed listed on dormant repos
   (golem-cli $3,500) or after work was reserved. This wasted solver time and
   eroded trust. [S]
5. **The valuable output was a hiring signal.** "Who shipped merged code in
   repo X" was worth more as recruiting data than the bounty fee. Algora's
   repo tagline shifted to "Hire the top 1% OSS engineers", then the homepage
   to "Hire your competitors' best engineers". [S]

## Lessons

### For a bounty marketplace

- Do not plan on per-payment take rates. At $40–$100 tickets, even 20% is
  coffee money. Charge posters for verified outcomes or for review capacity.
- Treat agents as the default solver. Require funded escrow, a capped number
  of attempts or a stake per attempt, reputation, and automatic checks (tests,
  CI, repro) before any human sees a PR. Algora had none of these by default.
- Protect the poster's review time. That is the scarce resource, and Algora's
  customers ran out of it first.
- A public, scrapeable feed attracts bot farms. Algora removed its feed rather
  than gate it.
- Adversarial bounties exist: bait repos and prompt-injection criteria. A
  platform for agents needs poster verification as well as solver
  verification.
- The data exhaust (who solves what) may be the real product. Decide early
  whether you are a marketplace or a talent or eval business.

### For the mentorship marketplace

- Algora's bounty business is not evidence that bounties beat mentorship.
  The largest fiat GitHub bounty platform probably earned under $35k a year in
  bounty fees before it pivoted [E].
- Algora pivoted toward hiring, the same upsell open to a mentorship
  marketplace. Successful sessions and mentee progress are a hiring signal.
  Placement fees dwarf session fees.
- Agents flooded the cheap, supply-side action (submitting code). They have not
  replaced the expensive human action (careful review). Mentorship sells human
  review and judgement, so its supply side is less exposed. Its demand side
  (people paying for answers) is more exposed [G].
- Keep unit sizes large enough to cover payments and compliance overhead. Many
  tiny transactions sank Algora's bounty economics.

## Sources

- [Algora homepage](https://algora.io/) — accessed 2026-11-30
- [algora.io/pricing](https://algora.io/pricing) and
  [console.algora.io/pricing](https://console.algora.io/pricing) — both 404,
  accessed 2026-11-30
- [algora-io/algora repo](https://github.com/algora-io/algora) — README, AGPL,
  last commit 2026-07-18; accessed 2026-11-30
- [fee_tier.ex](https://github.com/algora-io/algora/blob/main/lib/algora/shared/fee_tier.ex),
  [bounties.ex](https://github.com/algora-io/algora/blob/main/lib/algora/bounties/bounties.ex),
  [jobs.ex](https://github.com/algora-io/algora/blob/main/lib/algora/jobs/jobs.ex),
  [bounty_controller.ex](https://github.com/algora-io/algora/blob/main/lib/algora_web/controllers/api/bounty_controller.ex)
  — accessed 2026-11-30
- [Migration 20250416085834 (fee to 9%)](https://github.com/algora-io/algora/blob/main/priv/repo/migrations/20250416085834_update_user_fee_pct.exs)
  and [20250328124130 (community default)](https://github.com/algora-io/algora/blob/main/priv/repo/migrations/20250328124130_update_bounty_defaults.exs)
  — 2025-03/04
- Commits [e858df6c revamp homepage](https://github.com/algora-io/algora/commit/e858df6c)
  (2026-05-03), [8849af80 require auth](https://github.com/algora-io/algora/commit/8849af80),
  [6144a32d endpoints without data](https://github.com/algora-io/algora/commit/6144a32d)
  (2026-05-20), [074432f0 remove bounty marketing](https://github.com/algora-io/algora/commit/074432f0)
  (2026-05-23)
- [GitHub org algora-io](https://github.com/algora-io) — created 2020-10-05
- [Show HN: Algora – Open source coding bounties](https://news.ycombinator.com/item?id=37769595)
  — 2023-10-04
- [Zafer Cesur on Swift Forums](https://forums.swift.org/t/possibility-of-organizing-a-fundraising-committee-for-open-source-swift/76816/14)
  — 2025-01-05
- [ossfund tracker](https://ossfund.onrender.com/algora) — undated, via search
  snippet
- [YC company page](https://www.ycombinator.com/companies/algora) — 404,
  accessed 2026-11-30
- [Similarweb algora.io](https://www.similarweb.com/website/algora.io/) — Oct
  2026 data, accessed 2026-11-30
- GitHub search API, labels "💎 Bounty", "💰 Rewarded", "🙋 Bounty claim" and
  `commenter:app/algora-pbc` — queried 2026-11-30
- [onyx-dot-app/onyx #2281](https://github.com/onyx-dot-app/onyx/issues/2281)
  — 2024-08-30 to 2026-11
- [highlight/highlight #9607](https://github.com/highlight/highlight/issues/9607)
  — June 2026 comments
- [SecureBananaLabs/bug-bounty](https://github.com/SecureBananaLabs/bug-bounty)
  and [UnsafeLabs/Bounty-Hunters](https://github.com/UnsafeLabs/Bounty-Hunters)
  — created May 2026
- [Bot Farms and Dead Repos (marchantdev)](https://marchantdev.github.io/blog/bot-farms.html)
  — 2026-03-07
- [Bounty Signal Audit (Sravan Sridhar)](https://sravan27.github.io/money-27-proof/algora-bounty-signal-audit.html)
  — undated
- [I Tried to Make Claude Earn Money on Open-Source Bounties (ClawdBytes)](https://clawdbytes.pages.dev/article/2026-05-17-i-tried-to-make-claude-make-me-money-on-open-source-bounties.html)
  — 2026-05-17
- [Let's talk about AI slop (Archestra)](https://archestra.ai/blog/only-responsible-ai)
  — 2026-04-17
- [The AI Bounty Graveyard (Elif's Newsletter)](https://elifs-newsletter-c1a781.beehiiv.com/p/the-ai-bounty-graveyard-why-open-source-bounties-are-dying)
  — 2026-03-24
