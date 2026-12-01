# Gitcoin and Buidlbox

Researched 2026-11-30. Gitcoin Bounties was a small, subsidised business
that its own founder called a dead end. Gitcoin moved to grants, and those have
since shrunk too. Buidlbox, which took over the bounties, was absorbed into
HackQuest. This is evidence against a bounty marketplace.

Labels: **[S]** sourced, **[E]** estimated (maths shown), **[G]** guessed.
"Via search summary" means a search engine summarised the page and the page
itself could not be opened (403, 404, 502 or DNS failure).

## Summary

- Gitcoin Bounties launched in autumn 2017 and charged funders a 10% fee.
  Lifetime bounty value was only about $5M by October 2021 [S, secondary].
  That works out to roughly $1.25M a year, or about $125K a year in fees [E].
- In 2021, founder Kevin Owocki wrote that bounties "were transactional",
  were gig work, were not recurring and did not fit how open source
  contributors work. The app went into maintenance mode in March 2022.
  Bounties and hackathons were handed to Buidlbox in 2023 [S].
- Grants, the product that replaced bounties, paid out $21.4M in 2022 [S]. The
  flagship 2025 round (GG24) was about $1.8M [S]. In 2024 Gitcoin earned about
  $1M against costs of about $4.5M a year. It shut its software unit in May
  2025 because the overhead "outpaced its financial runway" [S].
- Buidlbox launched at ETHDenver 2023 and was acquired by HackQuest, a Web3
  education platform, in September 2025. buidlbox.io now shows only a "part of
  HackQuest" page. No fees, volume or revenue were found [S].
- Coding agents: there is no bounty API, MCP or agent policy, because the
  product is gone. Gitcoin uses AI as an **allocator** (Deep Funding: models
  bid on credit weights and a human jury spot-checks them), not as a worker.
  Owocki names AI-driven Sybil attacks as the main risk [S].

## Platforms

### Gitcoin Bounties (2017 to 2023, dead)

**Product.** Crypto projects and companies posted GitHub issues with a
crypto reward. Developers ("bounty hunters") claimed the issue, opened a PR,
and were paid on-chain when the funder accepted the work. Typical tasks were
small fixes, features and docs for Ethereum projects. Hackathons, Grants, Tips
and Kudos were added later on the same "monolith" app [S].

**Money.**

| Item | Finding | Label |
|---|---|---|
| Currency | ETH and ERC-20 tokens, paid on-chain | [G] from memory, not re-verified |
| Escrow | Funds locked when the bounty was posted (Bounties Network / StandardBounties contracts) | [G] from memory, not re-verified |
| Take rate | 10% platform fee, charged to the **funder** when posting | [S] Gitcoin blog/Medium, ~2019, via search summary |
| Payout trigger | Funder accepts the submitted work | [G] |
| Hunter discipline | Bot reminders; after 6 days, moderators remove or block "claimed but absent" hunters | [S] Gitcoin blog, undated |

**Traction.**

| Metric | Value | Date | Label |
|---|---|---|---|
| Launch | MVP autumn 2017; platform "since the November 2017 launch" | post 2021-12-15 | [S] |
| Early volume | 350 bounties completed, about $47K; 220 daily active users | 2018 | [S] CoinDesk, via search summary (page now 404) |
| Funder concentration | Joe Lubin (ConsenSys) funded 95% of bounties early, falling to 15% | undated, ~2018 | [S] ConsenSys Media, via search summary |
| Lifetime bounty value | "about $5 million in specialized bounty projects" | as of Oct 2021 | [S] Gemini Cryptopedia (secondary) |
| Bounty issues in one study | more than 4,000 | 2023-09-26 | [S] arXiv |
| Platform-wide (all products) | 9,700 unique earners; 59,956 funders; 1,572,067 transactions | 2021-12-15 | [S] |
| Funding | $11.3M round led by Paradigm; spun out of ConsenSys | 2021 | [S] Decrypt headline (page not opened) |
| Revenue from bounties | not found | — | — |
| Bounty count, all time | not found | — | — |

**Status and why.** Dead.

- 2021-12-15: Owocki wrote that by 2017 the team had concluded bounties would
  not achieve the mission. They were transactional, like gig work, not
  recurring, and a poor fit for open source contributors [S].
- 2022-03-06: the gitcoin.co app entered maintenance mode. Hackathons and
  bounties were "still being run out of the maintenance mode monolith" [S].
- 2023: cGrants, the old site that hosted bounties, was sunset. Users had
  until 2023-07-30 to get their data. The FAQ says bounties and hackathons
  "will be taken over by" Buidlbox, so Gitcoin can focus on Grants [S].

### Gitcoin Grants and the Gitcoin organisation (active, shrunk)

**Product.** Quadratic-funding rounds. Donors give small amounts. A matching
pool, paid by sponsors and the DAO, is split according to how many people
donated. Gitcoin.co is now a "Fund What Matters" directory of funding
mechanisms, case studies and campaigns. It has no bounty, escrow or API [S].

**Money.** Grants are not a take-rate business. Matching comes from sponsors
and the treasury. Revenue came from "protocol usage, grants programs, and
partnerships", plus Grants Lab services and fees. No split was found [S].
GTC is a governance token with "no economic rights" [S].

**Traction.**

| Metric | Value | Date | Label |
|---|---|---|---|
| Total distributed | "$60,000,000+"; 3,715 projects; 270k supporters; 5M+ donations; 230+ rounds | read 2026-11-30 | [S] gitcoin.co/impact |
| By year | 2019 $0.7M; 2020 $2.8M; 2021 $13.2M; 2022 $21.4M | read 2026-11-30 | [S] gitcoin.co/impact |
| "Gross Marketplace Value" | ~$50–52M (goal: $500M) | 2023-10-07 | [S] Owocki forum post |
| GG24 (Oct–Nov 2025) | $1.175M Gitcoin matching + $632.5K co-funding = ~$1.8M, six domains | 2025 | [S] via search summary of Gitcoin announcement |
| GG24 OSS rounds on Giveth | $300K matching; $36,657 donations; 1,286 donors; 64 projects | 2025 | [S] via search summary of forum retrospective |
| Revenue | "more than $1m/year"; "~$1m in revenue in 2024" | 2025-02-03, 2025-03-22 | [S] Owocki |
| Costs | "closer to $4.5m/yr"; spend fell from $1.2M/month to ~$400K/month | 2025-02-03, 2025-03-12 | [S] |
| 2025 budget | revenue forecast $2,323,027; budget requested $4,831,109 | quoted 2025-03-22 | [S] |
| Treasury | ~$20M (Dec 2024) to ~$9.8M (Feb 2025), due to token prices | Feb 2025 | unverified: search summary of a governance deck, deck not opened |
| Treasury (3.0 plan) | ~$22M: ~$11M DAO treasury + ~$11M matching pool; "5+ years runway" | 2025 | [S] via search summary of an Owocki 3.0 proposal; thread not opened |
| 2026 strategy | ~$20M treasury plus matching; 4–7 year runway; "lean core team" | 2026-05-10 | weak: AI-generated forum digest posted by Owocki |
| GTC price | down "nearly 100X" from $20+ buys | 2025-03-24 | [S] forum reply; current price not found |
| Forum topics per year | 343 (2021), 375, 337, 315, 227 (2025) | 2026-05-10 | [S] same digest |

**Status and why.** Shrunk and pivoted. Grants Stack and Grants Lab closed in
late May 2025. The stated reason was that "the financial overhead of Grants
Lab has outpaced its financial runway in the current environment". The Block
reported that Owocki saw a "path to profitability" as unrealistic. Grants Lab's
remaining H1 funds went to severance. Human Passport and KERNEL continued [S].
GG24 was branded "the first funding round of Gitcoin 3.0". In June 2026 Owocki
proposed refocusing on "the AI transition" as a public-goods problem [S].

### Buidlbox (2023 to 2025, absorbed by HackQuest)

**Product.** A Web3 hackathon and bounty platform that sold itself as
"modular devrel": hackathons plus leaderboards, badges, education and job
boards for sponsors who want developers on their chain [S, 2024-05-29]. It
debuted at ETHDenver in 2023. Its team included Gitcoin alumni; Irina
Marinescu had been Gitcoin's General Counsel [S].

**Money.** Fees, take rate and escrow: not found. Sponsors probably paid
hosting fees and funded prizes [G].

**Traction.**

| Metric | Value | Date | Label |
|---|---|---|---|
| Developer users | over 50,000, mainly US and Europe | Sept 2025 | [S] ChainCatcher, via search summary |
| Prizes paid, bounty volume, revenue | not found | — | — |
| Funding | not found | — | — |

**Status.** Acquired by HackQuest; the HackerNoon release is dated 2025-09-03.
No terms were disclosed. buidlbox.io now shows only "BuidlBox now is part of
HackQuest" with links to HackQuest [S]. The bounty side gets no mention.

Context on its market: ETHDenver's BUIDLathon prize pool fell from about
$1.03M (2025) to $132K (2026). Sponsor budgets moved toward AI-agent tracks.
Side events fell 68% [S, crypto.news 2026-03-12]. The article does not say
which platform hosted the BUIDLathon.

## Economics

**Gitcoin Bounties, yearly GMV [E].**

- Lifetime bounty value: about $5M by October 2021 [S, secondary].
- Period: November 2017 to October 2021 is about 4 years.
- Average: $5M / 4 = **~$1.25M GMV a year**.
- Revenue at a 10% funder fee: $1.25M × 10% = **~$125K a year, at most**.
- The real figure is lower. The fee was introduced around 2019, and much
  early volume came from ConsenSys/Lubin money [G].
- Early ticket size: $47K / 350 bounties = **~$134 per bounty** (2018) [E].
- Peak-year bounty GMV: not found. Even double the average ($2.5M) would give
  only $250K in fees [G].

**Gitcoin as a whole [E].**

- Best year for grants: $21.4M distributed in 2022 [S].
- 2025 flagship round: ~$1.8M [S]. That is about 92% below 2022's total,
  ($21.4M − $1.8M) / $21.4M. This compares one round with a full year;
  the full-year 2025 total was not found.
- Net burn in 2024: ~$1M revenue − ~$4.5M costs = **~−$3.5M a year**.
- Revenue relative to peak GMV: $1M / $21.4M ≈ 5%. Different years, so this
  is indicative only.

**Buidlbox.** No GMV or revenue data. No estimate is possible.

**Against the mentorship base case (~$39M revenue TAM).**

| | Yearly GMV | Yearly revenue |
|---|---|---|
| Gitcoin Bounties (avg 2017–21) | ~$1.25M [E] | ≤ ~$125K [E] |
| Gitcoin, all products (2024) | not found | ~$1M [S] |
| Mentorship marketplace TAM | — | ~$39M (caller's base case) |

The original crypto bounty marketplace earned less than 1% of the
mentorship TAM that was already called weak.

## Coding agents

**Access.**

| Item | Gitcoin | Buidlbox |
|---|---|---|
| Bounty API / MCP | none; bounty product gone | not found; site redirects to HackQuest |
| Agent policy | not found | not found |
| AI products | Deep Funding (AI-PGF) listed as a mechanism and app; "Search or ask anything" box on gitcoin.co | none mentioned |

**Evidence.**

- **Deep Funding** is the one live agent use. AI models assign credit
  weights across Ethereum's dependency graph, which has "over 40,000 edges".
  A human jury spot-checks a sample, and the best-matching models set the
  weights. The first round paid $250K: $170K to projects, $40K to the best AI
  model and $40K to the best open-source model. "Hundreds of models" were
  submitted within two weeks [S, Owocki 2026-03-05]. One independent analysis
  counted 611 pairwise judgments from 51 jurors [S, via search summary,
  2025-08-03]. GG24 ran a Deep Funding model-submission track [S, forum thread
  title].
- **Agents as workers:** no evidence on Gitcoin or Buidlbox. Owocki's March
  2026 essay covers agents that evaluate proposals and manage treasuries, not
  agents doing paid coding [S].
- **Spam:** Gitcoin had a "claim and vanish" problem with human bounty hunters
  before agents arrived [S]. No Gitcoin-specific agent-spam reports were
  found. Across open source, maintainers report AI-generated junk issues and
  bug reports, and some bounty programs closed for that reason [S, Axios
  2026-03-10, not opened].
- **Hackathons:** ETHDenver 2026 judges favoured AI-plus-crypto projects. One
  cited project paid out budgets only after on-chain validators proved the task
  was done [S, crypto.news 2026-03-12].

**Platform response.** Owocki's essay names the risk directly: "AI agents can
generate convincing fake identities, fabricated track records, and synthetic
social proof at scale." It points to ERC-8004, a proposed standard, for agent
reputation [S]. Gitcoin's defence is Sybil resistance: Human Passport, and
"$3M+ Frauds Prevented" on the impact page [S]. The June 2026 "Age of AI" post
treats AI as a source of job displacement to fund against, not as a channel to
build for [S]. No product plan for agents was found.

## What failed and why

1. **Bounties were too transactional.** The founder said so in 2021. One-off
   gig tasks did not build the repeat relationships that open source runs on.
2. **Demand was subsidised.** Early on, one backer (Joe Lubin/ConsenSys)
   funded 95% of bounties. Payers were the scarce side, not developers.
3. **Tickets were small.** About $134 per bounty in 2018. A 10% fee on that
   pays for little moderation or support.
4. **Grants grew faster and took the attention.** Bounties ran in
   maintenance mode from March 2022 and were handed off in 2023.
5. **Grants could not pay for the team either.** About $1M revenue against
   about $4.5M costs. Grants Lab closed in 2025 for lack of runway.
6. **Crypto-cycle exposure.** The treasury and GTC fell with token prices.
   Matching pools fell from $21.4M (2022) to about $1.8M (GG24).
7. **Buidlbox's hackathon-as-devrel model sold to a learning platform.**
   Web3 sponsor budgets shrank: ETHDenver prizes fell 87% from 2025 to 2026.
   The bounty part disappeared quietly.

## Lessons

**For a bounty marketplace.**

- The binding constraint is funders with real budgets, not solvers. Coding
  agents add solvers at near-zero cost, which makes that gap worse.
- Small one-off tickets with a 10% fee do not fund a business. Build for
  larger tasks, or for recurring buyers such as teams with a backlog.
- Verification is the product. Gitcoin had claim-and-vanish humans and manual
  acceptance. With agents, the payout trigger has to be automatic: tests,
  CI, merged PR, or a juried spot-check like Deep Funding.
- Do not depend on one subsidising sponsor or on a token treasury. Both
  failed Gitcoin.
- The live agent opportunity at Gitcoin is agents as **judges and
  allocators** (Deep Funding), not agents as paid workers.

**For the mentorship marketplace.**

- The best-known bounty marketplace peaked far below the mentorship TAM.
  On this evidence, a bounty marketplace is not the better business.
- Gitcoin's founder left bounties because they lacked recurring
  relationships. Recurrence is mentorship's main structural advantage, so
  protect it with subscriptions and ongoing pairings.
- Sponsor money (companies paying to reach developers) kept Gitcoin
  hackathons and Buidlbox going longer than bounties. Vendor-sponsored
  mentorship or learning tracks are worth testing.
- An education platform (HackQuest) bought the hackathon/bounty platform
  (Buidlbox), not the other way round. Learning and mentorship looks like the
  more durable wrapper, with bounties as a feature inside it.

## Sources

Accessed 2026-11-30 unless noted.

- [Gitcoin support: What's happening to the Hackathons and the Bounties program?](https://support.gitcoin.co/gitcoin-knowledge-base/misc/cgrants-bounties-and-hackathons-sunsetting-faq/whats-happening-to-the-hackathons-and-the-bounties-program) — undated
- [Gitcoin support: cGrants/Bounties & Hackathons Sunsetting FAQ](https://support.gitcoin.co/gitcoin-knowledge-base/misc/cgrants-bounties-and-hackathons-sunsetting-faq) — 2023 (data deadline 2023-07-30)
- [Owocki, A brief history of Gitcoin from 2017 - 2022](https://gov.gitcoin.co/t/a-brief-history-of-gitcoin-from-2017-2022/9431) — 2021-12-15
- [Owocki, Grants 2.0 is how we scale our impact](https://gov.gitcoin.co/t/grants-2-0-is-how-we-scale-our-impact/10015) — 2022-03-06
- [Owocki, How might we scale Gitcoin's Impact from $50mm GMV to $500m GMV?](https://gov.gitcoin.co/t/how-might-we-scale-gitcoins-impact-from-50mm-gmv-to-500m-gmv/16697) — 2023-10-07
- [Owocki, It's time for Gitcoin to get profitable](https://gov.gitcoin.co/t/its-time-for-gitcoin-to-get-profitable/19922) — 2025-02-03, replies to 2025-03-24
- [Focusing Gitcoin's Future: Sunsetting Grants Stack (EoL May 2025)](https://gov.gitcoin.co/t/focusing-gitcoins-future-sunsetting-grants-stack-eol-may-2025/20333) — April 2025, via search summary
- [The Block, Gitcoin winding down its software division](https://www.theblock.co/news/markets/2025-04-25-ethereum-public-goods-funding-protocol-gitcoin-winding-down-its-software-division-352055) — 2025-04-25, via search summary
- [Gitcoin, Announcing Gitcoin Grants 24](https://app.gitcoin.co/blog/announcing-gitcoin-grants-24) — 2025, via search summary
- [GG24 OSS QF on Giveth Retrospective](https://gov.gitcoin.co/t/gg24-oss-qf-on-giveth-retrospective/24890) — late 2025, via search summary
- [Gitcoin 3.0 Strategy Sprint (Owocki edition)](https://gov.gitcoin.co/t/gitcoin-3-0-gitcoin-grants-3-0-strategy-sprint-owocki-edition/20408) and [Gitcoin 3.0 Network-First Funding Festival](https://gov.gitcoin.co/t/gitcoin-3-0-network-first-funding-festival-for-ethereum-s-biggest-problems/20355) — 2025; the ~$22M treasury figure came from a search summary of one of these, not opened
- [Gitcoin Governance Forum: Year-by-Year Arc (2021 → 2026)](https://gov.gitcoin.co/t/gitcoin-governance-forum-year-by-year-arc-2021-2026/25252) — 2026-05-10, AI-generated digest
- [gitcoin.co homepage](https://gitcoin.co) — read 2026-11-30
- [gitcoin.co/impact](https://gitcoin.co/impact) — read 2026-11-30
- [Owocki, AI Agents and Public Goods: The Emerging Agentic Economy](https://gitcoin.co/research/ai-agents-and-public-goods-the-emerging-agentic-economy) — 2026-03-05
- [Owocki, Funding What Matters in the Age of AI](https://gov.gitcoin.co/t/funding-what-matters-in-the-age-of-ai/25288) — 2026-06-01
- [Model Submissions GG24 Deep Funding](https://gov.gitcoin.co/t/model-submissions-gg24-deep-funding/25151) — 2025, title only
- [Deep Funding jury analysis](https://kronosapiens.github.io/blog/2025/08/03/deepfunding-jury-analysis) — 2025-08-03, via search summary
- [Gemini Cryptopedia, Gitcoin bounties and GTC](https://www.gemini.com/en-SG/cryptopedia/gtc-crypto-gitcoin-bounties-web3-gtc-token) — updated 2022-03-08
- [CoinDesk, Meet the Dapp Market](https://www.coindesk.com/meet-dapp-market-twist-open-source-winning-developers) — 2018, now 404, via search summary
- [ConsenSys Media, Owocki explains strategy as platform passes $1 million](https://medium.com/consensys-media/gitcoin-founder-kevin-owocki-explains-the-strategy-as-platform-passes-1-million-f5eb89db71c2) — undated (~2018), 403, via search summary
- [Gitcoin, A Gitcoin Bounty Platform Fee](https://medium.com/gitcoin/a-gitcoin-platform-fee-905a0507961f) — ~2019, 403, via search summary
- [Gitcoin, Increasing Action On Your Gitcoin Bounty](https://gitcoin.co/blog/increasing-action-on-your-gitcoin-bounty) — undated, via search summary
- [Decrypt, Gitcoin raises $11.3M, spins out of ConsenSys](https://decrypt.co/66541/ethereum-gitcoin-raises-11-million-spins-out-consensys) — 2021, headline only
- [Choetkiertikul et al., Studying the association between Gitcoin's issues and resolving outcomes](https://arxiv.org/abs/2309.15017v1) — 2023-09-26
- [HackerNoon, HackQuest Acquires BuidlBox](https://hackernoon.com/hackquest-acquires-buidlbox-to-accelerate-web3-developer-ecosystem-growth) — 2025-09-03
- [ChainCatcher on the BuidlBox acquisition](https://www.chaincatcher.com/en/article/2203240) — Sept 2025, via search summary
- [buidlbox.io](https://buidlbox.io) — read 2026-11-30
- [HackerNoon, Interview with Irina Marinescu on buidlbox](https://hackernoon.com/an-interview-with-irina-marinescu-on-web3-ecosystem-building-and-the-mission-of-buidlbox) — 2024-05-29
- [crypto.news, ETHDenver 2026: fewer side events, more AI agents](https://crypto.news/ethdenver-2026-fewer-side-events-more-ai-agents-and-builder-focus/) — 2026-03-12
- [Axios, AI agents spam the volunteers securing open-source software](https://axios.com/2026/03/10/ai-agents-spam-the-volunteers-securing-open-source-software) — 2026-03-10, title only
