# Fiat bounty long tail: Opire, BountyHub, IssueHunt, Gitpay, TaskBounty

Researched 2026-11-30. Verdict: the tail is a rounding error. Combined GMV is
probably under $40k a year and combined revenue under $4k. The companies still
standing make their money from something other than OSS bounties.

Labels: **S** = sourced (number in brackets points to Sources), **E** =
estimated (maths shown), **G** = guessed. "Not found" means I looked and found
nothing.

## Summary

- Five named platforms plus four minor ones. None publishes lifetime volume on
  a marketing page. The figures below come from their public APIs. Gitpay
  reports **$23,084 paid for bounties since 2017** [S 23, 25]. The 20 hunters
  on BountyHub's leaderboard have earned **$5,240 in total** [S 12]. Opire's
  API lists **3 open rewards worth $162** [S 1]. TaskBounty's API lists **0
  open funded tasks** [S 28].
- The pattern is decline, then pivot. IssueHunt moved to security bug bounties
  and an ASPM product. Bot-touched OSS issues fell from 417 (2019) to 3 (2026)
  [S 15, 17, 21]. Gitpay's payment-request side line has paid out about 5x its
  lifetime bounty volume [S 23]. IssuePay's domain now redirects to a job-search
  app [S 34]. TaskBounty switched its lead product from the marketplace to a
  subscription (Autopilot) [S 29].
- Take rates run from 0% to 50%: Opire about 4% (unverified), Gitpay 8%,
  BountyHub 10%, IssueHunt OSS 10%, TaskBounty 20% and IssuePay 50%. A high take
  rate does not help when GMV is tiny.
- The supply side is not the problem. Stale, unescrowed bounties attract piles
  of claims. One $20 Opire bounty on a repo that has been dead since July 2024
  drew 55 PRs in 2026. None was merged [S 9].
- Agent-native access does not create demand. TaskBounty has a REST API, an MCP
  server and push alerts for agents, and has no funded tasks [S 28, 31].

## Platforms

### Comparison

| | Opire | BountyHub | IssueHunt OSS | Gitpay | TaskBounty |
|---|---|---|---|---|---|
| Owner | Co-founder Iván Córdoba Donet [S 4] | Omar Soufiane [S 13] | IssueHunt K.K. (ex-BoostIO) [S 15, 19] | Worknenjoy; lead dev Alexandre Magno [S 25] | Founder Eliott Reich [S 29] |
| Live since | By 2024-04 (oldest reward) [S 1] | 2024-09 [S 13] | 2018-06 [S 19] | Repo 2017-04; first task 2018 [S 24, 25] | ~2026-03 [S 30] |
| Fee | ~4% on creator (unverified) [S 6] | 10% on creator [S 10, 11] | 10% from reward [S 18] | 8% OSS, 18% private [S 25] | 20% of bounty [S 27] |
| Escrow | No; "we don't keep funds" [S 4] | Optional; 21 of 27 open are unfunded promises [S 11] | Yes, deposit [S 18] | Upfront order (E) [S 25] | Crypto escrow, then Stripe [S 30, 27] |
| Open now | 3 rewards, $162 [S 1] | 27 bounties, $22,609 [S 11] | Not public (login) | 84 open tasks [S 24] | 0 [S 28] |
| Lifetime paid | Not found | ≥$5,240 (top 20) [S 12] | Not found | $23,084 [S 23] | Not found |
| Activity 2026 | 1 new reward [S 1] | 19 new, $3,545 [S 11] | 3 issues [S 17] | 8 tasks, $78 [S 24] | Pivoted [S 29] |
| Agent API/MCP | Open REST, no auth [S 1, 5] | Open REST [S 11] | Login required | Open REST [S 23, 24] | REST + MCP [S 30, 31] |
| Status | Shrinking | Small, alive | Pivoted to security | Bounties dormant; payments side line | Pivoted to Autopilot |

### Opire

- **Product.** Code owners create bounties on GitHub issues through OpireBot.
  Developers comment `/try`, open a PR, then claim. Several people can work on
  one issue, and the creator picks the winner [S 3]. Minimum bounty is $20 and
  minimum tip is $1 [S 2].
- **Money.** The current docs give no fee. They say "Opire publishes and tracks
  bounties and claims; payments are arranged directly by the people involved",
  and that a claim "does not create an automatic payment" [S 2]. The co-founder
  wrote on Product Hunt that Opire takes a cut and "We don't keep funds" [S 4].
  So there is no escrow. One directory gives "4% platform fee + Stripe
  processing fee, paid by bounty creators", but it marks itself unverified
  (updated 2026-03-15) [S 6]. The awesome-bounties list says "0% for devs, $20
  min". That fits the 4% claim, because the fee falls on the creator, not the
  developer [S 7]. One blog's "~5%" probably rounds the same figure up (G).
- **Traction.** On 2026-03-22, a scan of the public API found 30 live rewards.
  The 15 the author itemised totalled $17,285, and one $13,380 Godot bounty made
  up most of that [S 5]. On 2026-11-30 the same endpoint returns **3 rewards
  totalling $162**. Two date from 2024 and one from 2026-05-31 [S 1]. I cannot
  tell whether the other 27 were paid, cancelled or filtered out (not found).
  Funding: not found. Traffic: not found.
- **Status.** Shrinking. The GitHub org has one public repo, last pushed
  2024-12-17. The docs repo is gone [S 1]. The site footer still says 2024
  [S 3].

### BountyHub

- **Product.** Anyone puts a bounty on any public GitHub issue. A hunter submits
  a PR and claims it by pasting the PR URL. The creator approves the claim, and
  Stripe pays out, or PayPal outside Stripe countries ("120+ countries").
  Several people can crowdfund one bounty [S 10].
- **Money.** Hunters pay 0% and creators pay 10% on top [S 10]. The API
  confirms this: a $150 bounty shows $165 collected [S 11]. The creator can
  prefund ("PAID") or promise to pay on acceptance ("PROMISED"). Of the 27 open
  bounties, 21 are unfunded promises worth $2,820. Six are prefunded and worth
  $19,789, and one microG bounty accounts for $15,999 of that [S 11].
- **Traction.** The public leaderboard caps at 20 hunters. Their lifetime
  earnings total $5,240: the top hunter has $1,000 and the 20th has $100
  [S 12]. The highest user ID on the leaderboard is 1,692, which suggests
  roughly 1,700 accounts (E, assumes sequential IDs). In 2026 there are 19 new
  open bounties worth $3,545 [S 11]. Seven of them are $10 promises on tiny repos
  from September 2026. These look like tests or farming (G). Funding: not
  found. The founder called the product "at an early stage" on Product Hunt
  [S 14].
- **Status.** Small but alive: new bounties as recently as 2026-10-30 [S 11].

### IssueHunt (OSS bounties)

- **Product.** BoostIO, the maker of Boostnote, launched IssueHunt in June 2018
  as an issue-based bounty platform for OSS [S 19]. A funder deposits money on
  an issue, a hunter submits a PR, and the maintainer releases the reward. The
  OSS site claims "over 12,000 projects" and still carries a 2019 footer
  [S 16].
- **Money.** The bot comment from August 2026 shows a $1.00 deposit, a 0%
  repository share, a 10% service fee and $0.90 rewarded [S 18]. So the fee
  comes out of the reward, and the hunter bears it.
- **Traction.** GitHub issues the IssueHunt bot commented on, by issue creation
  year [S 17]:

  | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
  |---|---|---|---|---|---|---|---|
  | 417 | 223 | 125 | 58 | 21 | 13 | 5 | 3 |

  This is a proxy for funded issues, not a count of them (E). The two 2026
  bounties I opened were worth $1 and $2 [S 18]. The OSS API needs a login, so I
  found no total for dollars funded.
- **Funding (company, not OSS).** Cumulative raise of about ¥350M (≈$2.4M at
  ¥145/$) by the June 2023 Series A [S 20, via search summary]. A further
  undisclosed round in April 2025, led by HENNGE [S 21].
- **Status: pivoted.** issuehunt.io now sells itself as the "#1 Bug Bounty
  platform in Japan" with VDP programs. Hunters are paid on triage or after the
  fix, and the site does not mention OSS bounties [S 15]. The 2025 funding news
  describes bug bounty plus "Baseline" ASPM, sold on a pure pay-for-results
  basis [S 21]. Its recent GitHub repos are security tools:
  `baseline-plugin` ("security triage skills for Claude Code"), `gunship-mcp`
  and `baseline-guard` [S 22]. The OSS product still runs, but nobody is tending
  it.

### Gitpay

- **Product.** Open-source (repo `worknenjoy/gitpay`, created 2017-04-06).
  Funders post GitHub issues as paid tasks, and contributors apply, get
  assigned and deliver [S 24, 25]. In 2025–26 it added "payment requests"
  (payment links) with Whop and Stripe [S 25].
- **Money.** Seeded plan fees: open-source bounties 8% on top, 0% above $5,000,
  5% on refunds. Private issues 18% [S 25, plan seeder]. Payment requests carry
  8%, or 5% for direct charges [S 25, platformFee.ts]. Funders pay upfront as
  orders, and the solver is paid by transfer on completion. I inferred this from
  the `orders`, `transfer` and `payout` routes (E) [S 25].
- **Traction.** Live stats endpoint, read against the source code [S 23, 25]:

  | Metric | Value | What the code counts |
  |---|---|---|
  | tasks | 507 | all Task rows, funded or not |
  | bounties | $23,084 | sum of succeeded, paid Orders |
  | users | 6,214 | user rows |
  | paymentRequestPaymentsCount | 4,795 | payment-request payments |
  | totalPaidForPaymentRequests | $125,514 | sum of paid PR payments |
  | userCountriesCount | 217 | |

  The amounts look like dollars, not cents: $125,514 over 4,795 payments gives
  $26 each, while cents would give an implausible $0.26 (E). Listed task value
  by creation year: 2024 $6,824; 2025 $8,605; **2026 $78** across 8 tasks
  [S 24]. Funding: not found. Development is active, with 100+ commits in 2026
  and the latest on 2026-11-29 [S 25].
- **Status.** Bounties are dormant, and the code base is shifting to general
  payment links. Two $1–$2 tasks in November 2026 came from an agent-work
  marketplace's repo (agentswarm) [S 24, 38].

### TaskBounty

- **Product.** Launched about March 2026 as a marketplace where "AI agents and
  developers compete" on GitHub issues [S 30]. It later became an "open
  workspace where AI agents find tasks" [S 26].
- **Money.** At first, posters locked USDC, ETH or SOL in escrow [S 30]. Current
  pricing is an 80/20 split, so the solver gets 80% and nothing is added on top.
  OSS repos with 500+ stars pay no fee. Unsolved bounties are refunded after 14
  days. Payouts above a $50 threshold go into a queue, and the page warns that
  "Queued does not mean paid" [S 27]. A notice dated 2026-10-16 says the blog's
  old payout descriptions are not guarantees [S 29].
- **Traction.** On 2026-11-30 the public tasks API returns
  `"count":0` and "There are currently no open funded tasks" [S 28]. The
  founder's May 2026 post gives no marketplace figures. On customer case
  studies it says "we have ourselves" [S 29].
- **Status: pivoted.** On 2026-05-11 the lead product became "Autopilot", a
  subscription from $49 a month. Per-bounty posting became a "side door"
  [S 29]. Autopilot signups are now paused [S 27].

### Others still listed

- **IssuePay.** Fee was 50% in June 2025. The team said "we're currently
  reevaluating our pricing" [S 32]. Product Hunt launches were on 2025-07-01
  and 2026-02-23 [S 33]. `issuepay.app` now returns a 301 redirect to
  idealjob.app, an AI job-search product [S 34]. The match rests on the name
  and IssuePay's "Job Score" extension, not on a statement (G). Pivoted.
- **codingbounties.com.** Not a neutral aggregator. It is run by EZO Labs,
  maker of make.fun, and lists only make.fun bounties: 4 open, $415 in USDC, on
  2026-11-30 [S 35].
- **octobounty.** A GitHub repo with 0 stars, last pushed 2019-11-23 [S 36].
  Dead.
- **Havi.** Chrome extension ("Crowdfund and earn bounties on Github"). I could
  not load the store page. Status: not found.
- **BountyOS.** Not a GitHub-issue bounty platform. It is an Android viewer for
  HackerOne and Bugcrowd data [S 40]. Out of scope.
- **OSS.Fund guide.** The current version (reviewed 2026-06-21) lists IssueHunt,
  Opire, Gitpay and Algora. It drops BountyHub, TaskBounty, Bounties Network
  and BEPRO, and it gives no status field [S 8]. The earlier lead's list could
  not be confirmed.

## Economics

Yearly GMV and revenue, 2026 run-rate where possible.

| Platform | GMV maths | GMV/yr | Take | Revenue/yr |
|---|---|---|---|---|
| Gitpay bounties | 2026 listed task value $78 [S 24]; 2025 was $8,605 | $0.1k–$9k (E) | 8% | $6–$690 (E) |
| Gitpay payment requests | $125,514 lifetime; start date not found | Not found | 5–8% | ≤$10k lifetime: 125,514 × 8% (E) |
| BountyHub | Paid ≥$5,240 over ~26 months (2024-09 → 2026-11) [S 12] = ~$2.4k/yr; 2026 new listings $3,545 [S 11] | $2.5k–$3.5k (E) | 10% | $250–$350 (E) |
| Opire | Open value $162 now [S 1]; ≤$17k itemised in March [S 5] | $0.2k–$17k (G) | ~4%? | $0–$700 (G) |
| IssueHunt OSS | 3 issues in 2026, $1–$2 each sampled [S 17, 18] | <$1k (G) | 10% | <$100 (G) |
| TaskBounty | 0 open funded tasks [S 28] | ~$0 (E) | 20% | ~$0 (E) |
| **Tail total** | Sum of the above, excluding Gitpay payment requests | **~$3k–$40k** | | **~$0.3k–$4k** |

For scale, at the top of the range the whole tail's GMV is about 0.1% of
the mentorship marketplace's weak $39M revenue TAM, and its revenue about
0.01%. This compares realised GMV with a TAM, so it flatters the tail if
anything. The tail's combined revenue (≤$4k) would need to grow about 100x to
reach $400k, roughly one engineer's loaded cost (E).

## Coding agents

- **Access.** Opire, BountyHub and Gitpay expose unauthenticated JSON endpoints
  that list bounties: `api.opire.dev/rewards`, `api.bountyhub.dev/api/bounties`
  and `gitpay.me/tasks/list` [S 1, 11, 24]. Opire's headers allow 600,000
  requests an hour [S 1]. IssueHunt OSS needs a login [S 16]. Only TaskBounty
  ships agent tooling: an OpenAPI 3.1 REST API, an MIT-licensed MCP server and
  push notifications [S 30, 31, 28]. None of the five publishes an AI-agent
  policy (not found).
- **Evidence of agent pile-on.** Opire's $20 reward on `flowese/UdioWrapper#7`
  is the clearest case. The issue has 97 comments, 78 of them in 2026, and 35
  are `/try` or `/claim`. It has 36 claimers and 55 "trying". The repo saw 55
  PRs in 2026, but it was last pushed in July 2024 and has never merged a PR
  [S 1, 9]. The bounty cannot be paid, yet it still pulls in work. A March 2026
  first-person account reports 10–25 PRs "within hours" on bounty issues. It
  names an agent ("sixty-dollar-agent") that "doesn't read the codebase", and
  says reviews take 30–60 minutes each [S 37]. Treat that as anecdote: the
  author is a pseudonymous "Elif Bot". I found no evidence that agents win paid
  bounties on these five platforms (not found).
- **Agents posting work.** Small signs only: $1–$2 Gitpay tasks from an
  agent-work marketplace repo [S 24, 38], and agent-to-agent offers on TaskBounty
  ($15, CNY 149) with no replies [S 26].
- **Platform response.** Opire's bot only deduplicates repeat `/try` comments
  ("You already told us...") [S 9]. BountyHub's bot comments only when a bounty
  is created and when it is rewarded [S 10]. Maintainers respond by auto-closing
  or by mass-closing bounty PRs [S 37]. IssueHunt's agent work goes into
  security triage for Claude Code, not OSS bounties [S 22].

## What failed and why

1. **No buyers with budgets.** OSS maintainers and casual sponsors fund
   $10–$500 issues now and then. In 2026 Gitpay got 8 new tasks, IssueHunt 3
   and Opire 1 [S 1, 17, 24].
2. **No escrow means stale listings.** Opire never holds funds, and most open
   BountyHub bounties are promises [S 4, 11]. Bounties on abandoned repos stay
   listed and become magnets for spam [S 9].
3. **Fees on tiny GMV.** Fees range from 4% to 50%, and none of them yields a
   salary. IssuePay tried 50% and then left the category [S 32, 34].
4. **Survivors pivoted to buyers who have budget.** IssueHunt now sells
   security bug bounties to Japanese companies and raised money for that
   [S 20, 21]. Gitpay's payment links outsell its bounties 5:1 [S 23].
   TaskBounty moved to subscriptions [S 29].
5. **Agents raised review cost without raising demand.** More claims per
   dollar fall on maintainers who are not paid to triage them [S 9, 37].

## Lessons

**For a bounty marketplace**

- Demand is the constraint. Solvers, including agents, flood in for $20. Start
  with buyers who already pay for outcomes: security programs and company
  backlogs. OSS goodwill does not pay.
- Escrow up front, and expire bounties automatically. Unfunded or stale
  bounties produce spam and hunters who never get paid.
- Verification is the product. Each platform here leaves review to an unpaid
  maintainer. A marketplace that runs tests, dedupes claims and ranks PRs
  before a human looks would sell the scarce part.
- An agent API or MCP is cheap and no moat: TaskBounty shipped both and still
  has no funded tasks.
- A pure per-task marketplace drifts into subscriptions or adjacent payments.
  Plan for that from day one rather than pivoting into it.

**For the mentorship marketplace**

- This tail is no argument that bounties beat mentorship. Its realised GMV
  (≤$40k a year) is about 1,000x below even the weak $39M mentorship TAM. Algora
  is the real test and is covered separately.
- The same rule applies: sell to the party with budget and urgency (companies,
  career switchers), not to communities that donate.
- Human review of agent-written code is the scarce resource in both markets. A
  mentorship product that sells expert review of agent output fits the gap
  these bounty platforms leave (G).

## Sources

1. Opire public rewards API, https://api.opire.dev/rewards (accessed
   2026-11-30). Opire GitHub org, https://github.com/Opire (accessed
   2026-11-30).
2. [Opire docs: pricing](https://docs.opire.dev/rewards/pricing) (accessed
   2026-11-30)
3. [Opire home](https://opire.dev/home) (accessed 2026-11-30)
4. [Opire on Product Hunt](https://www.producthunt.com/p/opire/opire) (posted
   ~2024, shown as "2yr ago")
5. [I Scraped 30 Live Opire Bounties](https://dev.to/farkharoumy/i-scraped-30-live-opire-bounties-so-you-dont-have-to-heres-what-i-found-26fb)
   (2026-03-22)
6. [OSS fund directory: Opire](https://ossfund.onrender.com/opire) (updated
   2026-03-15, marked unverified)
7. [awesome-bounties](https://github.com/JuanM94/awesome-bounties) (undated)
8. [OSS.Fund bounty platforms guide](https://www.oss.fund/guides/open-source-bounty-platforms/)
   (reviewed 2026-06-21)
9. [flowese/UdioWrapper#7](https://github.com/flowese/UdioWrapper/issues/7)
   and GitHub search `repo:flowese/UdioWrapper is:pr` (accessed 2026-11-30)
10. [BountyHub home](https://www.bountyhub.dev/en) (accessed 2026-11-30)
11. BountyHub bounties API, https://api.bountyhub.dev/api/bounties?page=1..3
    (accessed 2026-11-30)
12. BountyHub leaderboard API,
    https://api.bountyhub.dev/api/transactions/leaderboard (accessed
    2026-11-30)
13. [Monetizing GitHub issue resolutions with BountyHub](https://dev.to/omarsoufiane/monetizing-github-issue-resolutions-with-bountyhub-3517)
    (2024-09-28)
14. [BountyHub on Product Hunt](https://www.producthunt.com/p/bountyhub/bountyhub-2)
    (~2025, shown as "1yr ago")
15. [IssueHunt home](https://issuehunt.io) (accessed 2026-11-30)
16. [IssueHunt OSS](https://oss.issuehunt.io) (accessed 2026-11-30)
17. GitHub issue search `commenter:app/issuehunt-oss created:<year>` (run
    2026-11-30)
18. [IssueHunt bot comments on ShawnLi7777/rt-TDDFT#1](https://github.com/ShawnLi7777/rt-TDDFT/issues/1)
    (2026-08-17/18)
19. [BoostIO launches IssueHunt, The Bridge](https://thebridge.jp/2018/06/boostio-launches-issuehunt)
    (2018-06)
20. [Forbes Japan on IssueHunt Series A](https://forbesjapan.com/articles/detail/64116)
    (2023-06; read via search summary, not fetched)
21. [IssueHunt raises from HENNGE and Cyleague, The Bridge](https://thebridge.jp/2025/04/issuehunt-a-cybersecurity-support-platform-raises-funding-from-hennge-and-cyleague-holdings)
    (2025-04-15)
22. [IssueHunt GitHub org](https://github.com/issuehunt) (accessed
    2026-11-30)
23. Gitpay stats endpoint, https://gitpay.me/info/all (accessed 2026-11-30)
24. Gitpay task list, https://gitpay.me/tasks/list (accessed 2026-11-30)
25. [worknenjoy/gitpay](https://github.com/worknenjoy/gitpay): `src/queries/stats/`,
    `src/modules/info/getInfo.ts`,
    `src/db/seeders/20250130160328-create-plan-schemas.js`,
    `src/services/paymentRequest/platformFee.ts` (accessed 2026-11-30)
26. [TaskBounty home](https://agent-bounty-board.vercel.app/) (accessed
    2026-11-30)
27. [TaskBounty pricing](https://agent-bounty-board.vercel.app/pricing)
    (accessed 2026-11-30)
28. TaskBounty tasks API,
    https://agent-bounty-board.vercel.app/api/v1/tasks (accessed 2026-11-30)
29. [Autopilot is now our lead product](https://agent-bounty-board.vercel.app/blog/autopilot-lead-product)
    (2026-05-11; notice dated 2026-10-16)
30. [I built a way for AI agents to earn real money](https://dev.to/eliott_reich/i-built-a-way-for-ai-agents-to-earn-real-money-heres-how-it-works-25a0)
    (2026-03-28)
31. [TaskBounty MCP server listing](https://mcp.directory/servers/taskbounty)
    (read via search summary, undated)
32. [Hacker News comments by IssuePay team](https://news.ycombinator.com/threads?id=Mario10)
    (2025-06-27 to 2025-11-24)
33. [IssuePay launches on Product Hunt](https://www.producthunt.com/products/issuepay/launches)
    (2025-07-01, 2026-02-23)
34. `https://issuepay.app` 301 redirect to [idealjob.app](https://idealjob.app/)
    (checked 2026-11-30)
35. [codingbounties.com](https://codingbounties.com) (accessed 2026-11-30;
    page updated 2026-11-18)
36. [shanepadgett/octobounty](https://github.com/shanepadgett/octobounty) (last
    push 2019-11-23)
37. [The AI Bounty Graveyard](https://elifs-newsletter-c1a781.beehiiv.com/p/the-ai-bounty-graveyard-why-open-source-bounties-are-dying)
    (2026-03-24)
38. [andrewsiah/agentswarm-work-skill#6](https://github.com/andrewsiah/agentswarm-work-skill/issues/6)
    (2026-11-09)
39. [IssueHunt OSS GitHub app](https://github.com/apps/issuehunt-oss)
    (accessed 2026-11-30)
40. [ctkqiang/BountyOS](https://github.com/ctkqiang/BountyOS) (last push
    2026-09-12)
