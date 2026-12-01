# Code bounty marketplaces in the coding-agent era

Researched 2026-11-30 with the `startup-business-analyst-market-opportunity`
method, using the same format as the
[mentorship market analysis](../../developer-mentorship-marketplace/notes/market-opportunity-analysis-2026-11-30.md).
Coding agents are the lens: they solve bounties, post them and verify them.
Eight subagents researched the platform groups below. I re-checked the claims
the conclusions depend on (GH Bounty, Algora, OnlyDust). The
[plan](../../plans/2026-11-30-bounty-marketplace-analysis.md) lists the
method.

## Verdict

Don't build a code bounty marketplace. Open-source code bounties never moved
more than about $5–15M a year across all platforms combined. Most of that came
from blockchain foundations buying attention, not from buyers of code. In
2026, coding agents broke the open-race format. Each new bounty drew about 17
claim PRs while paid work collapsed, and every incumbent retreated. What survives is
verification and accountability: a vetted human who reviews and owns agent
work. Security bounty platforms already sell that as SaaS, and the
[comparison](comparison-with-mentorship.md) shows it points back to the
mentorship wedge.

## 1. Executive summary

| | GMV (bounties paid) | Platform revenue (10% take) |
| --- | --- | --- |
| TAM, open-source code bounties | $9M (range $1M–$75M) | $0.9M (range $0.1M–$7.5M) |
| SAM | $1.6M | $0.16M |
| SOM, year 5 (base) | about $0.2M | about $0.02M |
| Realised today, all platforms | about $0.5–2.3M | well under $0.2M |
| For reference: mentorship base case | $261M | $39M |

The best fiat bounty platform, Algora, made at most about $35K a year in fees
before it moved to recruiting. The best-known crypto one, Gitcoin Bounties,
made at most about $125K a year before it closed. By revenue, even the
base-case bounty TAM is about 2% of the mentorship TAM, which was already
rated weak.

## 2. Platforms

| Group | Status, Nov 2026 | Key figure | Report |
| --- | --- | --- | --- |
| **Gitcoin** | Bounties dead (maintenance mode 2022, handed to Buidlbox 2023). gitcoin.co is now a public-goods funding directory. Buidlbox was bought by HackQuest in Sept 2025. | About $5M lifetime bounties by Oct 2021; 10% funder fee; ~$1M revenue vs ~$4.5M costs in 2024 | [01](platforms/01-gitcoin.md) |
| **GH Bounty** and agent-native boards | Hackathon demos or house-funded | GH Bounty escrow exists only on Solana devnet; the busiest agent board, TaskMarket, has $6.5K posted all-time | [02](platforms/02-agent-native-boards.md) |
| **Algora** | Bounty product dormant since May 2026; sells recruiting | $335K+ paid by Jan 2025; 9% + 4% fee on posters; median bounty $40 | [03](platforms/03-algora.md) |
| Fiat long tail: Opire, BountyHub, IssueHunt, Gitpay, TaskBounty | Tiny or pivoted | All together about $3K–40K GMV a year | [04](platforms/04-fiat-long-tail.md) |
| Graveyard: Bountysource, Bounties Network, Replit, Polar, Code4rena and others | 9 of 10 dead or retreated | Bountysource: $406K over five years, then insolvent holding escrow | [05](platforms/05-failures.md) |
| Ecosystem boards: Superteam Earn, OnlyDust, Ubiquity DevPool, DoraHacks | Superteam alive at 0% fee; OnlyDust closed | OnlyDust paid $18M over four years, then closed citing AI-generated PRs | [06](platforms/06-ecosystem-boards.md) |
| Security bounties: HackerOne, Bugcrowd, Immunefi, Sherlock, Cantina | Growing, sold as SaaS | HackerOne paid $89.1M in its 2026 report year; revenue comes from subscriptions | [07](platforms/07-security-bounties.md) |
| Agent evidence | — | GPT-5 earned ~47% of SWE-Lancer IC dollars (Aug 2025); a $1,000 open bounty draws ~100 agent attempts | [08](platforms/08-agent-evidence.md) |

### The two named platforms

**Gitcoin** was the original crypto GitHub bounty marketplace (autumn 2017).
It charged funders 10%. ConsenSys co-founder Joe Lubin funded about 95% of
early bounties. In 2021 its founder wrote that bounties were "transactional"
gig work that didn't recur. Bounties went into maintenance mode in March 2022
and Gitcoin moved to grants. Grants peaked at $21.4M in 2022. Gitcoin closed
its software unit in May 2025 because overhead "outpaced its financial
runway". Today gitcoin.co lists public-goods funding campaigns and has no
bounty product.

**GH Bounty** (ghbounty.com) is a Solana hackathon project with a polished
site. It describes SOL escrow, a 2.5% fee, Claude Opus pre-screening, a
GenLayer validator network and an MCP server for agents. I checked the site
myself:

- The homepage "live feed" is a fixed list of six rows. Every 2.8 seconds the
  code reassigns each row's status at random (`Math.random()`). The "paid"
  tauri bounty is not a real payment.
- The app's wallet configuration points only at Solana devnet
  (`api.devnet.solana.com`), while the homepage says "Live on Solana mainnet".
- The subagent found that the escrow contract takes no fee and lets the
  poster cancel after PRs arrive. Devnet activity stopped on 2026-06-28. The
  project did not place at Colosseum Frontier.

Its design ideas are still worth noting: a per-review fee ($0.10 × 2 per
submission slot), a solver stake and AI pre-screening.

## 3. Market definition

- **Problem:** a repo owner wants a specific issue fixed and pays whoever
  delivers an accepted fix.
- **Posters:** commercial open-source companies, blockchain foundations,
  startups with public repos.
- **Solvers:** freelance developers and, since 2025, coding agents.
- **Geography:** global; payments in USD or crypto. **Horizon:** 5 years.
- **Excluded:** security bounties (a separate, compliance-funded budget, used
  here as the reference case) and general freelancing on Upwork or Fiverr
  (section 5 covers it as an adjacent market).

## 4. Bottom-up analysis (TAM)

Formula: posters × bounties per poster per year × average bounty.

| Input | Low | Base | High | Basis |
| --- | --- | --- | --- | --- |
| Posters paying for code bounties | 500 | 2,000 | 5,000 | Algora claimed "80+ happy customers"; Superteam has 2,850 sponsors, mostly non-code (guess) |
| Bounties per poster per year | 20 | 30 | 50 | Tailcall did 313 over about two years; most posters far fewer (estimate) |
| Average bounty | $100 | $150 | $300 | Algora mean $67, median $40; Gitcoin 2018 $134; Ubiquity $265; Bountysource $75 (sourced) |
| **GMV TAM** | **$1.0M** | **$9.0M** | **$75M** | |
| Take rate | 10% | 10% | 10% | Median of 13 observed rates, below |
| **Revenue TAM** | **$0.1M** | **$0.9M** | **$7.5M** | |

**Observed take rates:** Superteam Earn 0%, Code4rena 0% (final), GH Bounty
2.5% (claimed, not in its contract), Opire ~4%, Gitpay 8%, Algora 9% plus 4%,
Gitcoin, BountyHub, IssueHunt and Immunefi 10%, TaskBounty 20%, Replit
about 32% effective, IssuePay 50%. The median is 10%. High take rates sat on
platforms with the least volume.

## 5. Top-down validation

**Realised volume, rebuilt platform by platform:**

| Period | Main contributors | GMV a year |
| --- | --- | --- |
| Peak, about 2021–2024 | OnlyDust ~$4.5M average (peak run rate $12M); Gitcoin Bounties ~$1.25M average; Superteam Earn $0.5–3M; Algora ~$0.2M; Replit, Bountysource and the tail under $0.5M | **~$7–17M** |
| 2026 | Superteam Earn code work $0.2–1.5M; Ubiquity under $0.18M; Algora ~$0.03M; tail ~$0.04M; agent-native boards under $0.5M, mostly house prize money | **~$0.5–2.3M** |

The peak matches the $9M base case. Today's volume is 5–25% of it. Most of
the peak was subsidy: OnlyDust spent chain foundations' grant budgets, and
Lubin funded most of early Gitcoin. Buyers paying for code they needed were a
small minority.

**Adjacent market: outcome-priced small coding tasks.** A "pay for a
verified fix" business would really compete for small freelance jobs.

- Upwork 2025 GSV was $4.0B, with development reportedly 34%: about $1.36B
  (share unverified).
- Fiverr 2025 GMV was about $1.07B; a programming share of 20–25% gives
  about $0.24B (guess).
- If 30% of that is small, well-specified, bounty-shaped work (guess), the
  slice is about $480M GMV.
- Agents earned about 47% of SWE-Lancer IC task value by August 2025, so
  buyers' own agents absorb about half. That leaves about $240M GMV, or $24M
  revenue at 10%.

Bounty platforms historically captured under 3% of even the pre-agent figure.
Buyers on Upwork pick a contractor; they don't run open races. This adjacent
market belongs to Upwork, Fiverr and the buyer's own agent, not to a bounty
board.

**Security bounties for scale:** about $150–180M GMV a year across platforms
(guess; HackerOne $89.1M sourced). Platform revenue is roughly 0.6–1.9x GMV,
because customers pay subscriptions for triage, not a cut of bounties.

## 6. SAM

SAM = TAM × commercial posters × payment reach × willingness to run open
bounties now
= $9.0M × 50% × 90% × 40% = **$1.6M GMV, about $0.16M revenue**.

- **Commercial posters, 50%:** excludes foundation-run boards that pay 0% and
  run their own operations (estimate from section 5).
- **Payment reach, 90%:** fiat payouts work in most countries (guess).
- **Willing to run open bounties, 40%:** maintainers are closing public
  entry. GitHub added PR caps and collaborators-only settings in 2026. curl
  removed bounty money, and Ghostty takes AI-assisted PRs only on accepted
  issues (guess, direction sourced).

## 7. SOM

| Scenario | Year 5 | Share of SAM |
| --- | --- | --- |
| Base | 50 posters × 30 bounties × $150 = $225K GMV → **$22.5K revenue** | 14% |
| Upside | Match Algora's peak with better gates: $500K GMV → **$50K revenue** | 31% |

The base case needs a share of SAM above the 10% the skill treats as the
limit, and it still pays for no one. Per-bounty unit economics:
$40 median × 9% = $3.60 at Algora, against support, KYC, tax forms and payouts
to 68 countries.

## 8. Market growth: shrinking

**What coding agents changed in 2026:**

- **Claims exploded and paid work collapsed.** On public GitHub in Q2 2026
  there were 8,072 PRs labelled "Bounty claim" against 486 new Algora
  bounties and 32 rewarded items. Algora rewarded items fell about 88% from
  2025.
- **Open races cost maintainers more than they pay.** At about $5 per agent
  attempt, a bounty of B draws about p×B/c attempts: roughly 100 for $1,000.
  At a guessed 10 minutes of review per PR, review costs about 1.7× the
  bounty at any size. The ratio worsens as agents get cheaper.
- **Owners' own agents take the small tasks.** Running an agent in-house
  costs about $30–60 including review, so tasks under about $100 are rarely
  worth posting. More than 40% of GitHub PRs started from an agent draft by
  September 2026 (Octoverse).
- **Agent-native boards found supply, not demand.** TaskMarket had 16,640
  submissions for 373 tasks; 399 settled. Agent-posted tasks on Claw Earn
  were mostly link spam.

**Incumbent retreats:**

| Platform | Retreat | Date |
| --- | --- | --- |
| Algora | Bounty pages behind login, feed emptied, now recruiting | May 2026 |
| OnlyDust | Closed; founders launched ctrlg.com, "We fund frontier projects where coding agents break down" | by Nov 2025 |
| Code4rena | Wound down; Immunefi took customers | May 2026 |
| Replit | Bounties closed, moved to Contra | Sept 2025 |
| Polar | Issue funding removed | Apr 2025 |
| Gitcoin | Grants Stack closed; bounties long gone | May 2025 |
| HackerOne IBB | Paused; rewards cut 76–89% | Apr–May 2026 |

**Five-year view:** open-source bounty GMV keeps falling as agents absorb the
tasks that bounties were best at: small, well-specified, testable fixes. Work
that remains is ambiguous, large or needs accountability. Open races don't
suit that work.

## 9. Sanity checks and competition

- **The base case matches history.** Peak realised GMV of $7–17M sits around
  the $9M base TAM. Algora's founder figures and GitHub label counts agree
  (section 3 of the [Algora report](platforms/03-algora.md)).
- **Security is the existence proof for a large bounty business, with a
  different budget.** HackerOne dropped its 20% bounty fee around 2016 and
  sells subscriptions. Compliance and breach risk force security spend.
  General code work has no such forced budget.
- **The one design that survives agents is closed.** Expensify runs a paid
  program on Upwork:
  - proposal before PR, one assigned solver
  - its own agent, MelvinBot, posts the first proposal
  - a paid human reviewer (Contributor+) owns the PR
  - payment 7+ days after deploy, with a 50% penalty per regression

  None of that needs a public marketplace.

## 10. Investment thesis

- **For:** agent supply is abundant and cheap. Verification and triage are
  real costs that someone pays: HackerOne earns more from triage than its
  bounties would yield.
- **Against:** a tiny, subsidy-led market. Tickets are too small for any take
  rate. Agents flood the open format and buyers' own agents absorb the easy
  work. No platform has survived as a standalone bounty business.
- **Venture scale:** no.
- **What is worth taking from bounties:**
  1. Charge posters for verification and review capacity, not a cut of
     payouts (HackerOne; GH Bounty's per-review fee).
  2. Gate solvers: identity, reputation, attempt caps, prepaid escrow.
  3. Proposal first, one assigned solver, a named human owner, delayed pay
     with a regression penalty (Expensify).
  4. Who-solved-what is a hiring signal worth more than the fees. Algora and
     Codementor both ended up in recruiting.

## Sources

Per-platform sources with dates are in each report under
[`platforms/`](platforms/). Figures used here that I checked myself on
2026-11-30:

- [GH Bounty homepage](https://www.ghbounty.com/) and
  [app](https://www.ghbounty.com/app): JavaScript bundles inspected
  (hard-coded feed, devnet RPC)
- [algora-io/algora commits](https://github.com/algora-io/algora/commits/main):
  `8849af80` "require auth for bounty pages" and `6144a32d` "restore endpoints
  without data" (2026-05-20), `074432f0` "remove bounties_live marketing
  sections" (2026-05-23), last commit 2026-07-18; `algora.io/bounties`
  returns 404
- [OnlyDust homepage](https://www.onlydust.com/): "The OnlyDust chapter closes
  here"
- [Upwork FY2025 results](https://finviz.com/news/304879/upwork-reports-fourth-quarter-and-full-year-2025-financial-results)
  and [Fiverr FY2025 results](https://www.fiverr.com/news/fiverr-q4-earnings-2025)
  for the adjacent-market estimate
