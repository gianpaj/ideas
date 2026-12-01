# Bounty graveyard: Bountysource, Bounties Network, Gitcoin Bounties, Replit Bounties, Polar, Code4rena

Researched 2026-11-30. Every standalone code-bounty product in this group died
or was folded into a bigger business. Coding agents make the main killer, thin
paid demand, worse. They help only with verification.

Labels: **[S]** sourced, **[E]** estimated (maths shown), **[G]** guessed.
"Not found" means I searched and found no source.

## Summary

- Ten products checked. Nine are dead or retreated, and Tip4Commit is a
  zombie. Bountysource went insolvent holding escrow. Bounties Network, Beerpay, Bountify and FreedomSponsors ran
  out of demand or revenue. Gitcoin, Replit and Polar each dropped bounties to
  focus on a bigger product. Code4rena, the biggest by volume, is winding down.
- The volumes were small. Bountysource's GitHub-linked bounties totalled
  $406,425 over five years [S]. Gitcoin did "over $1mm" in its first ~18 months
  [S]. Replit paid out $100k by June 2023 [S]. Only Code4rena reached
  $4.8M a year [S], and it ended up charging no platform fee at all [S].
- The causes that repeat: thin paying demand, low take on small tickets,
  escrow trust, review burden on maintainers, and parent companies cutting the
  side product. Crypto exposure is a factor in four cases.
- Coding agents make small tasks (Bountify's $1-100 tier, Replit's app
  bounties) nearly free to do, so posters can skip the marketplace. They flood
  maintainers with low-quality claims (curl ended its bug bounty in January
  2026 for this reason [S]). They can make acceptance testing cheaper.
- Bounties survived only as a feature inside someone else's business:
  Immunefi took Code4rena's customers, Buidlbox took Gitcoin's bounties, Contra
  took Replit's. The mentorship idea should treat that as a warning against
  one-off task sales and a reason to favour recurring relationships.

## Platforms

### Bountysource (2003, relaunched 2012 - dead by 2023-24)

**Model.** Backers pledged money on GitHub issues. Bountysource held the funds
and paid the developer whose fix was accepted [S, arXiv 1904.02724]. Its terms
said posting had "no additional fee" [S, search snippet of ToS copy, date
unclear]. A user complained in June 2021 that it took "10% cut on cash out"
[S, user report, GitHub issue #1539]. It probably also earned on the float of
unclaimed escrow [G].

**Ownership.** Relaunched on the GitHub API in 2012 [S, Wikipedia]. Sold to
crypto company CanYa in December 2017 [S, elementary blog]. The Blockchain
Group (TBG) became owner on 1 July 2020 [S, Wikipedia]. The brief's lead
names "The Bounty Source Platform"; I found no source for that name.

**Peak.** From October 2012 to October 2017, 5,445 bounties worth $406,425 on
3,509 GitHub issues across 1,203 projects [S, arXiv 1904.02724]. Mean bounty
about $75 [E: 406,425 / 5,445 = $74.6]. About 43% of bounty issues were closed
and paid [E, from the paper's figures: 62.7% closed x 80.3% of those paid]. The
sample covers GitHub-linked bounties only, so it is a lower bound. About 55,000
GitHub issues reference Bountysource [S, boehs.org]. Lifetime volume paid:
not found.

**Death.**

| Date | Event | Label |
|---|---|---|
| June 2020 | ToS clause: bounties with no accepted solution after two years are forfeited to Bountysource, effective 1 July 2020, about two weeks' notice | [S] elementary |
| 17 June 2020 | Clause withdrawn after backlash; elementary leaves for GitHub Sponsors anyway | [S] elementary |
| June 2021 | Users report cash-outs pending for a month and ignored support | [S] issue #1539 |
| 18 May 2023 | "[CRITICAL] Bountysource is Insolvent, do not use!" issue opened | [S] issue #1586 |
| June 2023 | Appears to stop paying verified claims | [S] Wikipedia |
| Nov 2023 | Parent TBG announces bankruptcy filing | [S] Wikipedia; TBG PDF now 404 |
| May 2024 | Site shows "temporarily down" | [S] Wikipedia |
| 30 Nov 2026 | bountysource.com does not respond | [S] my curl check |

Known unpaid completed work: at least $21,702 across 12 named developers and
projects, including NewPipe ($6,000+) and FreeCAD ($4,279) [S, boehs.org].
Escrow not yet claimed was likely lost as well; amount not found.

**Cause.** Escrow trust. A crypto-focused owner held developers' money on its
own balance sheet and stopped paying. The 2020 forfeiture clause was the
early sign: it tried to turn stale escrow into revenue. Maintainers left for
GitHub Sponsors, a free and recurring alternative [S, elementary].

### Bounties Network (2017 - January 2020)

**Model.** An open Ethereum protocol (StandardBounties) plus an Explorer
marketplace. Gitcoin posted its bounties through the protocol [S, Beylin].
Fee model: not found.

**Peak.** Figures in Mark Beylin's shutdown post, 23 January 2020 [S]:

| Metric | Value |
|---|---|
| User sign-ups with web3 wallets | 12,000+ |
| Live bounties on the Explorer | 885+ |
| Gitcoin bounties using StandardBounties | 3,000+ |
| Total fulfilments across its platforms | 8,000+ |
| Team size in 2019 | 4 |

Dollar volume: not found.

**Death.** "As of this week, we will be stopping all development work on the
Bounties Explorer and Protocol" [S, 23 January 2020].

**Cause.** No revenue. Beylin wrote that the lean, exploratory approach "did
not align with the needs of our investors", and that sustaining the work
"without consistent revenue continues to be difficult". The interoperability
thesis also failed: users did not care about bounties shared across
marketplaces, and sharing them worked against each platform's need for
network effects [S, Beylin].

### Gitcoin Bounties (2017 - handed to Buidlbox, date not found)

**Model.** Crypto bounties on GitHub issues, funded from MetaMask. From
29 March 2019, a 10% platform fee charged to the funder when posting [S,
Gitcoin blog].

**Peak.** "Live since 2017, and have done over $1mm in platform value" by
March 2019 [S]. That is roughly $0.67M a year [E: $1M over ~18 months]. At
10%, fee revenue would be about $67k a year [E], if all of that value had
been subject to the fee. It was not: the fee started in 2019. A lifetime
total paid on bounties: not found.

**Death.** Gitcoin's undated FAQ says its hackathons and bounties program "will
be taken over by Buidlbox", so Gitcoin can focus on the Grants Program [S].
The handover date: not found; it sits in Gitcoin's "cGrants/Bounties &
Hackathons Sunsetting FAQ" [S]. Gitcoin later wound down Gitcoin Labs
(announced 25 April 2025) and sunset Grants Stack by 27 May 2025 [S].

**Cause.** Strategic focus on grants, plus a thin crypto-only market. The
10% fee on about $0.67M a year of volume could not fund a team [E]. Another
report covers Gitcoin in depth.

### Replit Bounties (late 2022 - 6 September 2025)

**Model.** Posters paid in Cycles, Replit's virtual currency (100 Cycles =
about $1). Replit held the Cycles until the poster accepted the work. Fees, from
Replit's own FAQ as archived on 16 June 2024 [S]:

| Fee | Amount |
|---|---|
| Poster fee | 10% of the bounty |
| Cash-out fee for hunters | 25%, or 15% when cashing out more than 70,000 Cycles (about $700) |
| Minimum cash-out | 35,000 Cycles (about $350) |
| Extra fees | By country and payment method |
| Disputes | "All decisions by Replit ... are final" |

Combined take on a $500 bounty: poster pays $550, hunter cashes out $375,
Replit keeps $175, or 32% [E: $50 + 25% of $500]. A Change.org petition and a
Replit Ask thread complained about the 25% cut [S].

**Peak.** Launched as a marketplace by November 2022 [S, plushcap summary of
the Replit blog]. On 15 June 2023 CEO Amjad Masad posted that Replit had
"just paid out $100k to developers worldwide", earned "through bounties and
some tips" [S, tweet text via search; date decoded from tweet ID]. Implied
cash-out fee revenue: $15k-$25k [E: $100k x 15-25%, if $100k is gross]. Number
of bounties or hunters: not found. A critic site claims 64.5% of open bounties
were over four months old [unverified, noreplit-com.pages.dev, undated].

**Death.** On 23 July 2025 Replit said it was "transitioning our Bounties
program to Contra" and pointed users to a Replit Expert Network there [S,
Replit on X]. A Hacker News user reported an email setting the shutdown for
6 September 2025, with open bounties to be finished by then [S, secondhand].
Replit's docs now mark Bounties deprecated [S, search snippet].

**Cause.** No official reason found. Likely causes [G]: Replit Agent made the
small "build me an app" bounty redundant, since the poster can prompt the
agent directly. Liquidity was thin. The fee stack was high. Replit pivoted to
selling agent usage.

### Polar.sh issue funding (2023 - removed April 2025)

**Model.** Maintainers added a badge to GitHub issues. Backers pledged money,
and maintainers could split the funds with contributors as "rewards" [S,
Polar docs and search snippets]. Issue funding was Polar's first product
[S, Flagsmith podcast]. Polar's fee on pledges: not found.

**Peak.** Issue funding volume: not found. GitHub added Polar as a supported
funding platform in February 2024 [S, HN item 39382281].

**Death.**

| Date | Event | Label |
|---|---|---|
| Date not found | Discussion #3001: drop disputes for "Pay upfront", rename it "Fund", end 7-day backer review; Polar as merchant of record carries VAT risk | [S] search snippet; page now 404 |
| 17 Sep 2024 | "Polar v2.0: Focus & Changes ahead" cuts features, including issue funding pieces | [S] search snippet; page now 404 |
| 14 Apr 2025 | PR #5460 "Remove Issue Funding" merged | [S] GitHub |
| 1 Jun 2026 | PR #12031 removes the pledge service: "Completely unused" | [S] GitHub |

Polar now sells payments and merchant-of-record billing for software. A
third-party profile reports a $10M seed led by Accel in June 2025 [S,
SaaSTracker; not checked against a primary source].

**Cause.** Focus and liability. As merchant of record, Polar carried VAT and
dispute risk on every pledge. Billing for developers was a bigger market than
funding issues [G, from the pivot itself].

### Code4rena (2021 [G] - wind-down announced 13 May 2026)

**Model.** Competitive smart-contract audits. A sponsor funds a prize pool,
wardens submit findings, and judges award the pool. From 17 June 2025, Code4rena
ran all contests with zero platform fee. Owner Zellic covered costs from
private audits and used Code4rena as a talent pipeline [S, Zellic blog]. Its
docs still say "Code4rena's audit competitions have zero platform fees" [S].
The fee before June 2025: not found.

**Peak.** In 2023: $4,823,059 awarded to wardens, 114 projects audited, 1,323
wardens earned a prize, 31,512 submissions [S, Code4rena blog via search
snippet; page now 404]. That is about $42k per project and 276 submissions
per project [E: 4,823,059 / 114; 31,512 / 114]. Average earnings per paid
warden: about $3,650 [E: 4,823,059 / 1,323]. Paradigm invested $6M in 2023
[S, The Block]. Zellic acquired it in 2024 [S, The Block]. Lifetime total:
not found.

**Death.** "After careful consideration, we've made the decision to wind down
Code4rena" [S, The Block, 13 May 2026]. Open contests and bounties were to be
finished. Immunefi offered to move bounty customers' "scopes, rules and reward
structures" and invited the wardens [S]. One outlet says shutdown by
12 July 2026 [S, Crypto Times; unconfirmed elsewhere].

**Cause.** No reason given [S]. Likely [G]: a zero-fee product cannot pay
for itself, and once Zellic stopped funding it, there was no business. The
review load (276 submissions per project in 2023 [E]) is the kind of cost that
AI-written findings inflate. I found no source linking the shutdown to AI.

### Smaller dead platforms

| Platform | Model | Last sign of life | Cause | Label |
|---|---|---|---|---|
| Beerpay | Free, Stripe-based donations plus "Wishes" (feature bounties) on GitHub repos | Sign-ups disabled "04/03/2020"; goodbye page captured 23 Sep 2020 | GitHub Sponsors replaced it; Beerpay told users to switch | [S] archive |
| Bountify | Small coding tasks with $1-100 bounties; poster pays bounty "plus a small fee" upfront; unclaimed bounties go to the Against Malaria Foundation | Last good capture 14 Mar 2023; 503 in Sep 2026 and today | No notice found. Tiny tickets cannot fund a team [G] | [S] archive, cause [G] |
| FreedomSponsors | Crowdfunded bounties for free software | Last good capture 25 Sep 2019; redirects since; origin down (521) today | Not found | [S] archive |
| Tip4Commit | Bitcoin donated to a project, tipped automatically per accepted commit | Site captured 13 Aug 2026 still running; 503 today | Zombie, not formally closed. Volume not found | [S] archive |

### Summary table

| Platform | Years | Peak volume | Cause | Replaced by |
|---|---|---|---|---|
| Bountysource | 2012-2023 | $406k on 5,445 GitHub bounties, 2012-17 [S] | Escrow trust, crypto owner, insolvency | GitHub Sponsors, Open Collective |
| Bounties Network | 2017-2020 | 8,000+ fulfilments; $ not found [S] | No revenue, investor fit | Gitcoin, then nothing |
| Gitcoin Bounties | 2017-? | $1M+ platform value by Mar 2019 [S] | Focus on grants, thin crypto market | Buidlbox |
| Replit Bounties | 2022-2025 | $100k paid out by Jun 2023 [S] | Fee stack, thin market, own agent [G] | Contra |
| Polar issue funding | 2023-2025 | Not found | Focus, VAT and dispute liability | Polar billing (own pivot) |
| Code4rena | 2021-2026 | $4.8M to wardens in 2023 [S] | Zero fee, owner stopped funding [G] | Immunefi |
| Beerpay | ~2017-2020 | Not found | Free platform substitute | GitHub Sponsors |
| Bountify | ?-2023 [E] | Not found | Tiny tickets [G] | Not found |
| FreedomSponsors | ?-2019 [E] | Not found | Not found | Not found |
| Tip4Commit | 2013-zombie | Not found | Not found; still online Aug 2026 | Not found |

## Failure patterns

1. **Thin paying demand.** Volumes stayed tiny. The best-documented open-source
   platform moved about $81k a year [E: $406k / 5 years]. Supply of solvers
   was never the constraint; posters with budgets were.
2. **Low take on small tickets.** A $75 mean bounty at 10% earns $7.50 [E].
   Gitcoin's 10% fee on ~$0.67M a year could not pay a team [E]. Replit
   pushed the take to ~32% [E] and drew a petition. Code4rena went to zero.
3. **Escrow trust.** Holding other people's money is a balance-sheet promise.
   Bountysource broke it. Polar and Replit both cut dispute handling.
4. **Free, recurring substitutes.** GitHub Sponsors (no fees, monthly) took
   elementary and Beerpay. Maintainers preferred steady income to per-issue
   payments.
5. **The side product gets cut.** Gitcoin, Replit, Polar and Zellic each kept
   the bigger business and shed bounties. None sold bounties as a standalone
   company that survived.
6. **Crypto exposure.** Bountysource (CanYa, TBG), Bounties Network, Gitcoin
   and Code4rena all depended on crypto markets or crypto owners.
7. **Review burden.** Bountysource's paper found many bounties went unclaimed
   because fixes were shared or developers did not want money. Code4rena had
   276 submissions per project to judge [E].

## Coding agents

| Cause | Effect of agents | Why |
|---|---|---|
| Thin paying demand | **Worse** | A poster can run Claude Code or Replit Agent on a $1-500 task for a few dollars of compute. The small-task tier (Bountify, Replit) loses its reason to exist. |
| Solver liquidity | **Fixed, but worthless** | Agents make solver supply near-infinite. A marketplace cannot charge for an abundant side. |
| Low take on small tickets | **Worse** | Agents push task prices toward compute cost, so the same fee rate earns less per task. |
| Review burden and spam | **Much worse** | curl ended its bug bounty on 31 January 2026 to "remove the incentive for people to submit crap"; about 20% of submissions were AI slop by mid-2025 [S]. Paid bounties attract agent-generated claims. |
| Verification and disputes | **Better** | Agents can run tests, reproduce bugs and pre-screen claims. This is the one cost the graveyard never solved cheaply (Replit's final-decision rule, Polar dropping disputes, Code4rena paying judges). |
| Escrow trust | **Neutral** | Trust needs a regulated payment provider, not AI. Agent operators also complicate KYC and tax: Code4rena required ID checks above $1,000 lifetime earnings [S]. |
| Free substitutes | **Neutral to worse** | GitHub and AI vendors can bundle agent fixes into tools maintainers already pay for. |
| Parent pivots | **Worse** | Replit dropped Bounties while selling its own agent [G]. Platforms with agents will route tasks to the agent, not to people. |
| Crypto exposure | **No effect** | |

Net: agents fix the side that was never scarce (solvers) and worsen the side
that was (paying posters, reviewer time). The one opening is verification:
a marketplace that sells guaranteed, tested acceptance for large tasks, not
access to solvers.

## Lessons

**For a bounty marketplace**

1. Never hold escrow on your own balance sheet. Use a regulated provider,
   publish payout times, and never claim unclaimed funds.
2. Do not sell small one-off tasks. Agents do them for cents, and a 10% fee on
   a $75 ticket was already too small to fund a team.
3. The only tier with real money was security audits: about $42k per project
   on Code4rena in 2023 [E]. Even there, the platform went to zero fee and
   then closed, and the market consolidated into Immunefi.
4. Sell verification, not access. Tested acceptance, reproduction and
   accountability are what posters pay for when code is cheap.
5. Gate submissions from day one: deposits, reputation, rate limits. Without
   them, agent spam lands on maintainers (curl).
6. Expect to be acquired as a feature or absorbed. Every exit here was a
   transfer of customers (Immunefi, Buidlbox, Contra), not a sale for value.

**For the mentorship marketplace**

1. Free, recurring, platform-native tools beat niche one-off marketplaces.
   GitHub Sponsors killed Beerpay and took elementary. A mentorship product
   needs a reason to exist beyond what GitHub, Discord or an AI assistant
   gives for free.
2. Recurring relationships survive; one-off tasks do not. Polar pivoted from
   per-issue funding to subscriptions and billing.
3. The low end goes first. Bountify's $1-100 tasks map to mentorship's quick
   debugging sessions, which agents already handle. Keep to judgment, career
   context and accountability.
4. Do not add bounties to the mentorship marketplace as a revenue line. In
   every company here with a bigger product, bounties were the first thing
   cut.
5. The graveyard does not show a bigger market. No platform here documented
   more than $4.8M a year paid out (Code4rena, 2023 [S]), and that is gross
   payouts, not revenue; Code4rena's own take was zero by 2025. The
   mentorship base case is ~$39M of revenue TAM. Agents shrink the bounty
   side faster than the mentorship side.

## Sources

All accessed 2026-11-30 unless stated. Dates are publication or capture
dates.

- [Bountysource, Wikipedia](https://en.wikipedia.org/wiki/Bountysource) -
  accessed 2026-11-30
- [Bountysource "Stole at Least $21,000", boehs.org](https://boehs.org/node/bountysource) -
  2023, exact date not found
- [Goodbye Bountysource, Hello GitHub Sponsors, elementary](https://blog.elementary.io/goodbye-bountysource-hello-github-sponsors/) -
  2020-06-24
- [bountysource/core #1539, cash-out complaints](https://github.com/bountysource/core/issues/1539) -
  2021-06-19
- [bountysource/core #1586, "Bountysource is Insolvent"](https://github.com/bountysource/core/issues/1586) -
  2023-05-18
- [Bounties in Open Source Development on GitHub: A Case Study of Bountysource Bounties, arXiv 1904.02724](https://arxiv.org/abs/1904.02724) -
  2019
- [The Next Chapter for Bounties, Mark Beylin](https://medium.com/@mark.beylin/the-next-chapter-for-bounties-8b79c0a2df1e) -
  2020-01-23 (read via web.archive.org capture of 2025-08-24)
- [A Gitcoin Bounty Platform Fee, Gitcoin](https://medium.com/gitcoin/a-gitcoin-platform-fee-905a0507961f) -
  2019-03-29 (read via web.archive.org capture of 2022-12-06)
- [What's happening to the hackathons and the bounties program, Gitcoin FAQ](https://support.gitcoin.co/gitcoin-knowledge-base/misc/cgrants-bounties-and-hackathons-sunsetting-faq/whats-happening-to-the-hackathons-and-the-bounties-program) -
  undated
- [Gitcoin winding down its software division, The Block](https://www.theblock.co/post/352055/ethereum-public-goods-funding-protocol-gitcoin-winding-down-its-software-division) -
  2025-04-25
- [Grants Stack Winds Down, Gitcoin](https://app.gitcoin.co/blog/grants-stack-winds-down--heres-whats-changing-and-what-to-expect) -
  2025
- [Replit Bounties FAQ, archived](http://web.archive.org/web/20240616093812/https://docs.replit.com/additional-resources/bounties/faq) -
  captured 2024-06-16
- [Amjad Masad on Cycles cash-out and $100k paid](https://twitter.com/amasad/status/1669426644799438848) -
  2023-06-15 (text via search result)
- [Replit transitioning Bounties to Contra, Replit on X](https://x.com/Replit/status/1948085191534334433) -
  2025-07-23 (text via search result)
- [Replit killing Bounties program by Sept 6, 2025, Hacker News](https://news.ycombinator.com/item?id=44643875) -
  July 2025
- [25% cut for bounties cash out is just too much, Replit Ask](https://ask.replit.com/t/25-cut-for-bounties-cash-out-is-just-too-much/46117) -
  date not found
- [Replit Should Reduce The Bounty Cashing Out Fee, Change.org](https://www.change.org/p/replit-should-reduce-the-bounty-cashing-out-fee-percentage) -
  date not found
- [Replit blog summaries, November 2022, plushcap](https://www.plushcap.com/companies/replit/blog/summaries/2022/11) -
  2022-11
- [noreplit, critic site](https://noreplit-com.pages.dev) - undated, unverified
- [Remove Issue Funding, polarsource/polar PR #5460](https://github.com/polarsource/polar/pull/5460) -
  merged 2025-04-14
- [server: remove pledge service, polarsource/polar PR #12031](https://github.com/polarsource/polar/pull/12031) -
  merged 2026-06-01
- [Polar v2.0: Focus & Changes ahead, discussion #3998](https://github.com/orgs/polarsource/discussions/3998) -
  2024-09-17 (404 on 2026-11-30; content via search result)
- [Upcoming changes to Issue Funding, discussion #3001](https://www.github.com/polarsource/polar/discussions/3001) -
  date not found (404 on 2026-11-30; content via search result)
- [Polar, Flagsmith podcast #62](https://www.flagsmith.com/podcast/polar) -
  date not found
- [GitHub now officially supports polar.sh as a funding platform, Hacker News](https://news.ycombinator.com/item?id=39382281) -
  2024-02
- [Polar review, SaaSTracker](https://saastracker.org/products/polar) -
  2026, third-party
- [Immunefi to absorb Code4rena bug bounty customers, The Block](https://www.theblock.co/post/401179) -
  2026-05-13
- [Immunefi moves to rescue bug bounty programs after Code4rena exit, Crypto Times](https://www.cryptotimes.io/2026/05/13/immunefi-moves-to-rescue-bug-bounty-programs-after-code4rena-exit/) -
  2026-05-13
- [Welcome to 2024 at Code4rena](https://code4rena.com/blog/welcome-to-2024-at-code4rena) -
  early 2024 (404 on 2026-11-30; figures via search result)
- [Code4rena docs, full text](https://docs.code4rena.com/llms-full.txt) -
  accessed 2026-11-30
- [Code4rena free contests, Zellic](https://www.zellic.io/blog/code4rena-free-contests) -
  2025-06-17
- [Paradigm funds Code4rena with $6 million, The Block](https://www.theblock.co/amp/post/220140/paradigm-funds-auditing-dao-code4rena-with-6-million-token-purchase) -
  2023
- [Beerpay goodbye page, archived](http://web.archive.org/web/20200923184138/https://beerpay.io/) -
  captured 2020-09-23
- [Bountify home page, archived](http://web.archive.org/web/20230314081715/https://bountify.co/) -
  captured 2023-03-14 (last good capture)
- [Tip4Commit home page, archived](http://web.archive.org/web/20260813084831/https://tip4commit.com/) -
  captured 2026-08-13
- [FreedomSponsors capture history, Wayback CDX](http://web.archive.org/cdx/search/cdx?url=freedomsponsors.org) -
  last good capture 2019-09-25
- [The end of the curl bug bounty, Daniel Stenberg](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/) -
  2026-01-26
- [Curl shutters bug bounty program, The Register](https://www.theregister.com/2026/01/21/curl_ends_bug_bounty/) -
  2026-01-21
