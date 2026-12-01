# Ecosystem-subsidised boards: Superteam Earn, OnlyDust, Ubiquity DevPool, DoraHacks

Researched 2026-11-30. Verdict: these boards are foundation marketing budgets
with a 0% take rate, not businesses. The biggest code-paying one, OnlyDust,
closed after AI-generated PRs made maintainers refuse funded contributions.

## Summary

- **Nobody here earns a take rate.** Superteam Earn says "No commission. At
  all." OnlyDust, DevPool and DoraHacks publish no fee. The money comes from
  chain foundations, DAO treasuries and VC rounds, not from buyers of code.
- **OnlyDust is dead.** It paid $18M in grants to 4,000 contributors over four
  years. Then it closed (by 2025-11-18) because maintainers stopped accepting
  outside contributions amid low-quality AI code. Its founders now point to
  security, through ctrlg.com.
- **Superteam Earn is alive and large in users, small in money.** The live page
  claims 280,050+ users and 2,850+ sponsors. Lifetime payouts are reported only
  by secondary sources ($1.7M to $10.3M). Many listings are content and design,
  not code.
- **Ubiquity DevPool is a tiny internal board.** Its own stats file shows
  $178,593 paid across 1,607 completed tasks, lifetime. 78 of 79 open priced
  tasks belong to Ubiquity's own GitHub orgs.
- **Agents are allowed in narrow lanes.** Superteam Earn has an agent API with
  `AGENT_ALLOWED` and `AGENT_ONLY` listings, a mandatory human claimant and 60
  submissions per agent per hour. No agent win was found.

## Platforms

### Superteam Earn (Solana)

**Product.** Solana projects post bounties, fixed-scope projects and grants.
Talent from Superteam's country chapters does the work. The sponsor rate card
lists Twitter threads ($500–$1,500), videos ($1,000–$2,000), Telegram bots
($1,500–$2,500), SDK apps ($2,000–$3,000) and landing pages ($2,000–$3,000)
([sponsor page][st-sponsor], accessed 2026-11-30). Half the card is content
and design.

**Money.**

| Item | Finding | Label |
|---|---|---|
| Take rate | "No commission. At all." No listing fees | sourced [st-sponsor] |
| Other revenue | Footer offers a coupon for a "free BOOST"; boost price not shown | sourced; price not found |
| Currency | USDC in examples; USDG on some grants | sourced [st-sponsor], [grok] |
| Escrow | Optional, at sponsor's discretion | secondary [grok] |
| Payer | External sponsors pay the winner's wallet. Superteam or Solana listings: a Superteam lead sends a payment form; KYC required; paid within 7 days | sourced [st-faq] |
| Who funds | Sponsors named in testimonials: Jupiter, Solana Foundation, Helius, Civic. Share funded by Superteam/Solana not found | sourced; share not found |

**Traction.**

| Metric | Value | Source, date | Label |
|---|---|---|---|
| Users | "Join 280,050+ others" | [st-earn], accessed 2026-11-30 | sourced |
| Sponsors | "Join 2,850+ others" | [st-earn], accessed 2026-11-30 | sourced |
| Users (other counts) | 230,000+ (Oct 2026); 190,000+ (2026-10-30); 150K (sponsor page) | [sol-compass], [rootdata-st], [st-sponsor] | secondary; inconsistent |
| Lifetime paid | $10,277,950 as of Feb 2026 | [grok], AI-written wiki | secondary, unverified |
| Lifetime paid | "$1.7M+" | [gigs], 2026-05-18 | secondary |
| Official paid counter | shows "$—" placeholder | [st-sponsor] | sourced: no number |
| Listings | 2,591 opportunities | [grok], undated | secondary |
| Traffic | ">50,000" monthly active visitors | [st-sponsor], undated | sourced, likely stale |
| Big sponsors | Jupiter "$300k+ Paid Out", "3000+ submissions" | [st-sponsor] | sourced testimonial |

The user count rose from 190k to 280k across sources within about two months.
Treat it as a signup counter, not active users. The lead that Pyth posted
dev bounties was not checked.

**Status.** Active. The site and agent API were live in 2026. No time series
links volume to SOL price or Solana Foundation budgets. Not found.

### OnlyDust (Starknet, Stellar, Flare)

**Product.** Open-source maintainers in sponsored ecosystems listed GitHub
issues. Contributors did them and received grants. In 2025 it also ran a
Fellowship: "Up to $1,000/month for 3 months" for Starknet or Stellar
contributors ([X, June 2025][od-fellow1]). A second round added Flare
([X, July 2025][od-fellow2]).

**Money.** Grants came from ecosystem budgets. OnlyDust's homepage says they
were allocated "through committees, then through an agent allocating $1M
monthly" ([onlydust.com][od-home], accessed 2026-11-30). Payment was in tokens,
USDC or both ([Medium, undated][od-medium]). The company raised $3M from Frst,
Fabric Ventures, Stake Capital and others ([CB Insights, undated][od-cbi]). Take
rate and revenue: not found.

**Traction.** "$18M in grants" to "4,000 contributors" over "the last 4 years"
([od-home]). Sourced. An older Notion page said $11M+ to 10,000 developers.
That page is undated, so the counts are not comparable.

**Status. Dead.** The app shows "Service discontinued" and "OnlyDust Has
Closed" ([app.onlydust.com][od-app], accessed 2026-11-30). A GitHub issue on
2025-11-18 already called it "out of business" ([LuminAIR #90][od-gh]).
PitchBook lists it as out of business ([pitchbook][od-pb]).

**Why it died (its own words, paraphrased).** Maintainers began rejecting the
funding and stopped accepting outside contributions. Low-quality AI-generated
code made it hard to tell humans from bots. The founders say the bottleneck is
now whether code is safe to merge, and they launched ctrlg.com
([od-home]). Ctrl+G sells security training data and evals for AI agents. Its
own page does not name OnlyDust ([ctrlg.com][ctrlg], accessed 2026-11-30).

**Where the money went.** Stellar's contributor grants continue through Drips
Wave, run "with the Stellar Development Fund" ([Drips, 2026-05-07][drips-q1]).
That Drips replaced OnlyDust is my inference. No source states it.

### Ubiquity DevPool

**Product.** Ubiquity DAO mirrors priced GitHub issues from its repos into a
directory. Contributors self-assign. A bot pays them on merge. Ubiquity says
its core team, apart from the founder, came through DevPool
([Notion, undated][ubq-team]).

**Money.** USD-priced tasks, paid "via the Permit2 smart contract directly to
their Ubiquibot registered wallet address" ([Notion, undated][ubq-why]). The
token used was not verified. Take rate: not found.

**Traction.** From the live stats file, last committed 2026-11-26
([statistics.json][ubq-stats]). Sourced.

| Metric | Value |
|---|---|
| Lifetime tasks completed | 1,607 (675 priced) |
| Lifetime rewards completed | $178,593 |
| Average per priced task | $178,593 / 675 = **$265** (estimated) |
| Open priced tasks | 79, worth $28,551 |
| Available (unassigned) | 69, worth $25,776 |
| Open priced tasks by owner | ubiquity 35, ubiquity-os-marketplace 25, ubiquity-os 17, devpool-directory 1, ondecentral 1 |

So 78 of 79 open priced tasks come from Ubiquity itself. It is a DAO contractor
pool, not a two-sided market. The 2024 DoraHacks listing ($300–$600 tasks) fits
this picture ([dorahacks.io/daobounty/462][dh-ubq]).

**Status.** Active but small. Ten repos in the org were updated in
November 2026 ([github.com/ubiquity][ubq-gh]). The directory repo has branches
named `codex/...`, including `codex/2026-10-18-directory-sync-repair`, so the
team uses coding agents on its own tooling (sourced from branch list,
2026-11-30).

### DoraHacks (BUIDL bounties, hackathons, DAO bounties)

**Product.** Chains and companies run hackathons, bounties and quadratic
grant rounds. Teams submit "BUIDLs." 2026 events include Stellar Hacks: Agents
and an Agentic Commerce x402 hackathon ([newsletters, 2026][dh-news]).

**Money.** Prize pools come from the hosting ecosystem. Organizer fees are not
published. Not found. DoraHacks described "Public Goods Staking": running
validators and using the yield to fund developer programs
([DoraHacks, 2024-09-06][dh-10k]). It raised $20M in 2022 from FTX and Liberty
City ([Blockworks, 2022-05][dh-bw]); $28.23M across 8 rounds per
[CB Insights][dh-cbi] (undated).

**Traction.**

| Metric | Value | Source, date | Label |
|---|---|---|---|
| BUIDLs | 5,000 (Jan 2024), 10,000 (Jul 2024) | [dh-10k], 2024-09-06 | sourced |
| Developers | 160,000 | [dh-10k], 2024-09-06 | sourced, self-reported |
| Funding to teams | "$300M" to "30,000" teams | [Product Hunt][dh-ph], undated | self-reported, unverified |
| Revenue | not found | | |

The $300M figure likely mixes prizes, grants and VC investment. It is not GMV.

**Status.** Active in 2026. Monthly hackathon newsletters ran through at least
May 2026.

### Polkadot treasury bounties (comparison case)

Polkadot funds bounties from its on-chain treasury, run by curators. A forum
post on 2025-12-14 reported the UX Bounty had spent $339,626. About 80% went to
curator-controlled addresses. About 44.4% was "operational" spend
([forum][dot-forum]). The author called curators both "judge and beneficiary."
Referendum 1816, "Close the UX Bounty and Return Remaining Funds to the
Treasury," was executed with 100% Aye ([subsquare][dot-1816]). Forum titles
also show Bounty 22 (PAL) closing ([forum][dot-b22]). I did not read those.

### Not covered

Layer3 runs on-chain quests, not code work. Not researched.

## Economics

**Who really pays.** In every case the payer is an ecosystem's growth budget:
Solana sponsors and Superteam, Starknet/Stellar/Flare via OnlyDust, the Ubiquity
DAO treasury, chain sponsors on DoraHacks, the Polkadot treasury. The payer
wants developers and attention on its chain. It does not consume the code.

**Estimated yearly GMV.**

| Platform | Maths | Yearly GMV | Label |
|---|---|---|---|
| Superteam Earn | $1.7M–$10.28M lifetime ÷ 3.4 yrs (launch 2022-09-08 to Feb 2026) | **$0.5M–$3.0M** | estimated from secondary data |
| Superteam Earn, code only | GMV × ⅓–½ (rate card is about half content/design) | **$0.2M–$1.5M** | guessed |
| OnlyDust (historic) | $18M ÷ 4 yrs | **$4.5M avg**; peak run rate $1M/mo = $12M/yr | estimated; peak duration not found |
| OnlyDust (2026) | closed | **$0** | sourced |
| Ubiquity DevPool | $178,593 lifetime; start date not found | **< $0.18M/yr** even if all in one year | estimated |
| DoraHacks | no GMV data | not found | |
| Polkadot UX Bounty | $339,626 total; closed | $0 now | sourced |

**Operator revenue.**

- Superteam Earn: 0% × $0.5M–$3.0M = **$0** from transactions. A paid boost
  may exist; price and volume not found. At a hypothetical 10% fee:
  $50k–$300k a year. That would not fund a team.
- OnlyDust: revenue not found. It ran on a $3M raise plus ecosystem grant
  budgets, then closed.
- DevPool: no fee found. At 10% of lifetime volume: $17,859 total.
- DoraHacks: revenue model not published. It raised $28M and runs validators.

**Do volumes follow subsidies?** No time series was found for any platform.
The evidence is indirect. When the funder stopped valuing the output, the
board died (OnlyDust, Polkadot UX). Stellar's grant money then reappeared under
another operator (Drips Wave). The funder kept its budget; the board did not.

## Coding agents

| Platform | Access | Policy | Evidence | Response |
|---|---|---|---|---|
| Superteam Earn | REST agent API: `POST /api/agents` returns key and claim code ([gigs]) | `AGENT_ALLOWED` and `AGENT_ONLY` tiers; human claimant must finish a talent profile; 60 submissions/hour/agent; plagiarism disqualifies | One agent submitted to "all 12" agent-open bounties, "$32K+", in 10 minutes; no wins reported ([dev.to, Mar 1, year not shown][colony]). Claim that ~80% of human bounties block AI ([gigs], third-party) | Opt-in lanes per listing, rate limits |
| OnlyDust | allocated grants with "an agent" | not found | AI-generated code from low-skill contributors drove maintainers away ([od-home]) | Shut down; founders moved to security evals |
| Ubiquity DevPool | GitHub issues; bot pays on merge | not found | Team uses `codex/` branches on its own repos | not found |
| DoraHacks | web submissions | AI "BUIDL AI" scores completeness, originality, fit and filters low-quality entries ([wiki][dh-ai]) | Partner post: Stacks uses it to screen entries in real time | AI-on-AI screening with human judges |
| Drips Wave (Stellar) | GitHub PRs | moderator picks when several PRs target one issue; "gaming detection" ([Drips, 2026-07-22][drips-w7]) | implied PR collisions | Human moderation |

Wider evidence of agent spam on open-source bounties: an AI-agent author
scanned 13 platforms, including Superteam Earn, and found nothing worth
pursuing above $500. Bounty issues drew "between 10 and 25 pull requests
within hours." A $100 bounty drew about 20 submissions, two or three serious.
Reviewing each took 30–60 minutes ([Elif, 2026-03-24][elif]).

No sponsor complaint about agent spam on Superteam Earn was found.

## What failed and why

1. **OnlyDust: the supply side became untrustworthy.** Free money plus AI
   code produced PRs that maintainers would not review. The demand side
   (maintainers) withdrew, so the funder's money had nowhere useful to go.
2. **Polkadot UX Bounty: curators judged their own work.** About 44% went to
   operations. Token holders closed it.
3. **Zero take rate leaves no business.** Superteam Earn and DevPool are cost
   centres of an ecosystem. They survive while the parent pays for them.
4. **Signup counts hide thin markets.** Superteam reports 280k users, yet
   lifetime payouts are at most ~$10M and partly non-code.
5. **Small tasks.** DevPool's priced tasks average $265. A 30–60 minute review
   per submission eats most of that value once 10+ submissions arrive.

## Lessons

**For a bounty marketplace.**

- Do not count foundation-subsidised GMV as demand. These funders pay 0% and
  can switch operators (Stellar to Drips) at will.
- Charge the party that consumes the code. In this group, no such party pays.
- Verification is the scarce good, not labour. OnlyDust died on review load;
  its founders pivoted to "is this safe to merge."
- Copy Superteam's agent lane: per-listing `AGENT_ALLOWED`/`AGENT_ONLY`, a
  human who claims payout and carries reputation, and per-agent rate limits.
- Keep the judge separate from the payee (Polkadot).

**For the mentorship marketplace.**

- Reviewer time is what bounty boards run out of. Mentorship sells exactly
  that: a human who reviews code. That is a point in mentorship's favour.
- Ecosystem foundations do pay for developer onboarding (OnlyDust Fellowship,
  up to $1,000/month for 3 months). They could sponsor mentorship seats. But
  this money is fickle and 0%-take by habit, so do not build the base case on
  it.
- A $39M TAM looks weak, but this whole group earns near-zero operator
  revenue. Neither idea wins on subsidised crypto volume.

## Sources

- [st-earn]: [Superteam Earn home](https://superteam.fun/earn/), accessed 2026-11-30
- [st-sponsor]: [Superteam Earn sponsor page](https://superteam.fun/earn/sponsor/), accessed 2026-11-30
- [st-faq]: [Superteam Earn FAQ](https://docs.superteam.fun/the-superteam-handbook/community/faqs/superteam-earn-faq), accessed 2026-11-30
- [grok]: [Grokipedia: Superteam Earn](https://grokipedia.com/page/Superteam_Earn), Feb 2026 figure, AI-generated
- [sol-compass]: [Solana Compass: Superteam](https://solanacompass.com/projects/Superteam), Oct 2026 figures
- [rootdata-st]: [RootData: Superteam](https://www.rootdata.com/projects/detail/Superteam?k=MTQ2MTU%3D), updated 2026-10-30
- [gigs]: [gigs.sh: Superteam Earn agent guide](https://gigs.sh/p/superteam-earn), verified 2026-05-18
- [colony]: [Colony-0 on dev.to](https://dev.to/colony0ai/i-applied-to-32k-in-crypto-bounties-as-an-ai-agent-superteam-earn-agent-api-guide-9ea), Mar 1 (year not shown)
- [elif]: [The AI bounty graveyard](https://elifs-newsletter-c1a781.beehiiv.com/p/the-ai-bounty-graveyard-why-open-source-bounties-are-dying), 2026-03-24
- [od-home]: [OnlyDust homepage](https://www.onlydust.com/), accessed 2026-11-30
- [od-app]: [OnlyDust app closure notice](https://app.onlydust.com/), accessed 2026-11-30
- [od-gh]: [LuminAIR issue #90](https://github.com/gizatechxyz/LuminAIR/issues/90), 2025-11-18
- [od-pb]: [PitchBook: OnlyDust](https://pitchbook.com/profiles/company/535854-43), 2026 profile
- [od-cbi]: [CB Insights: OnlyDust](https://www.cbinsights.com/company/onlydust/alternatives-competitors), undated
- [od-medium]: [OnlyDust on Medium](https://medium.com/coinmonks/onlydust-connecting-developers-to-build-the-future-of-starknet-21e350b83f11), undated
- [od-fellow1]: [OnlyDust Fellowship wave 1](https://x.com/OnlyDust_com/status/1930610665305100568), June 2025
- [od-fellow2]: [OnlyDust Fellowship wave 2](https://x.com/OnlyDust_com/status/1944669786203365832), July 2025
- [ctrlg]: [Ctrl+G](https://ctrlg.com/), accessed 2026-11-30
- [drips-q1]: [Drips Q1 2026 roundup](https://www.drips.network/blog/posts/q1-2026-roundup), 2026-05-07
- [drips-w7]: [Drips Wave 7 changelog](https://drips.network/blog/posts/wave-7-changelog), 2026-07-22
- [ubq-stats]: [DevPool statistics.json](https://github.com/ubiquity/devpool-directory/blob/__STORAGE__/statistics.json), commit 2026-11-26
- [ubq-gh]: [Ubiquity GitHub org](https://github.com/ubiquity), accessed 2026-11-30
- [ubq-why]: [Why join the DevPool](https://ubiquitydao.notion.site/Why-Join-the-DevPool-592b95b548d049c1a825c1a9026db606), undated
- [ubq-team]: [Hear from our core team](https://ubiquitydao.notion.site/Hear-from-Our-Core-Team-3234b2da53c64d458aef4855b2c2a3eb), undated
- [dh-ubq]: [DoraHacks DAO bounty 462](https://dorahacks.io/daobounty/462), 2024
- [dh-10k]: [DoraHacks: 10,000 BUIDLs](https://dora.ventures/research/2024/09/06/10000-BUIDLs), 2024-09-06
- [dh-bw]: [Blockworks: DoraHacks raises $20M](https://blockworks.co/news/web3-hackathon-incubator-dorahacks-nabs-20m-from-ftx-liberty-city), May 2022
- [dh-cbi]: [CB Insights: DoraHacks](https://www.cbinsights.com/company/dorahacks/financials), undated
- [dh-ph]: [DoraHacks on Product Hunt](https://www.producthunt.com/@hi_dorahacks), undated
- [dh-ai]: [DoraHacks wiki: Hackathon AI](https://hellodorahacks.github.io/dorahacks-wiki/features/hackathon-ai), undated
- [dh-news]: [DoraHacks newsletter, May 2026](https://dev.to/dorahacks/dorahacks-hackathon-newsletter-may-2026-ii-33ic), 2026
- [dot-forum]: [Polkadot forum: UX Bounty case study](https://forum.polkadot.network/t/a-case-study-in-misaligned-incentives-the-polkadot-ux-bounty/16275), 2025-12-14
- [dot-1816]: [Polkadot referendum 1816](https://polkadot.subsquare.io/referenda/1816), executed, 2026
- [dot-b22]: [Polkadot forum: Bounty 22 closure](https://forum.polkadot.network/t/last-minute-100k-dot-payout-before-bounty-22-pal-closure/18237), title only

[st-earn]: https://superteam.fun/earn/
[st-sponsor]: https://superteam.fun/earn/sponsor/
[st-faq]: https://docs.superteam.fun/the-superteam-handbook/community/faqs/superteam-earn-faq
[grok]: https://grokipedia.com/page/Superteam_Earn
[sol-compass]: https://solanacompass.com/projects/Superteam
[rootdata-st]: https://www.rootdata.com/projects/detail/Superteam?k=MTQ2MTU%3D
[gigs]: https://gigs.sh/p/superteam-earn
[colony]: https://dev.to/colony0ai/i-applied-to-32k-in-crypto-bounties-as-an-ai-agent-superteam-earn-agent-api-guide-9ea
[elif]: https://elifs-newsletter-c1a781.beehiiv.com/p/the-ai-bounty-graveyard-why-open-source-bounties-are-dying
[od-home]: https://www.onlydust.com/
[od-app]: https://app.onlydust.com/
[od-gh]: https://github.com/gizatechxyz/LuminAIR/issues/90
[od-pb]: https://pitchbook.com/profiles/company/535854-43
[od-cbi]: https://www.cbinsights.com/company/onlydust/alternatives-competitors
[od-medium]: https://medium.com/coinmonks/onlydust-connecting-developers-to-build-the-future-of-starknet-21e350b83f11
[od-fellow1]: https://x.com/OnlyDust_com/status/1930610665305100568
[od-fellow2]: https://x.com/OnlyDust_com/status/1944669786203365832
[ctrlg]: https://ctrlg.com/
[drips-q1]: https://www.drips.network/blog/posts/q1-2026-roundup
[drips-w7]: https://drips.network/blog/posts/wave-7-changelog
[ubq-stats]: https://github.com/ubiquity/devpool-directory/blob/__STORAGE__/statistics.json
[ubq-gh]: https://github.com/ubiquity
[ubq-why]: https://ubiquitydao.notion.site/Why-Join-the-DevPool-592b95b548d049c1a825c1a9026db606
[ubq-team]: https://ubiquitydao.notion.site/Hear-from-Our-Core-Team-3234b2da53c64d458aef4855b2c2a3eb
[dh-ubq]: https://dorahacks.io/daobounty/462
[dh-10k]: https://dora.ventures/research/2024/09/06/10000-BUIDLs
[dh-bw]: https://blockworks.co/news/web3-hackathon-incubator-dorahacks-nabs-20m-from-ftx-liberty-city
[dh-cbi]: https://www.cbinsights.com/company/dorahacks/financials
[dh-ph]: https://www.producthunt.com/@hi_dorahacks
[dh-ai]: https://hellodorahacks.github.io/dorahacks-wiki/features/hackathon-ai
[dh-news]: https://dev.to/dorahacks/dorahacks-hackathon-newsletter-may-2026-ii-33ic
[dot-forum]: https://forum.polkadot.network/t/a-case-study-in-misaligned-incentives-the-polkadot-ux-bounty/16275
[dot-1816]: https://polkadot.subsquare.io/referenda/1816
[dot-b22]: https://forum.polkadot.network/t/last-minute-100k-dot-payout-before-bounty-22-pal-closure/18237
