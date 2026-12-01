# Plan: code bounty marketplaces in the coding-agent era

## Goal

Decide whether a code bounty marketplace is a better business than the
developer mentorship marketplace analysed in
[market-opportunity-analysis-2026-11-30.md](../developer-mentorship-marketplace/notes/market-opportunity-analysis-2026-11-30.md).
Coding agents are the lens: they solve bounties, post them, and verify
the work.

## Platforms found

| Group | Platforms | Why it matters |
| --- | --- | --- |
| Crypto public-goods origin | Gitcoin, Buidlbox (took over Gitcoin bounties) | The original GitHub bounty marketplace; bounties sunset, grants continue |
| Agent-native boards | GH Bounty, make.fun, TaskMarket, Claw Earn, BountyBook | Built for agents: MCP, AI verification, USDC/SOL escrow |
| Fiat OSS leader | Algora | Largest fiat GitHub bounty platform; target of agent PR races |
| Fiat long tail | Opire, BountyHub, IssueHunt, Gitpay, TaskBounty | Same model, smaller; shows how thin the market is |
| Failures | Bountysource, Gitcoin Bounties, Bounties Network, Replit Bounties, Polar issue funding, Code4rena | What killed each one |
| Ecosystem-subsidised boards | Superteam Earn, OnlyDust, Ubiquity DevPool, DoraHacks | Blockchain foundations pay contributors; volume without real buyers |
| Security bounties | HackerOne, Immunefi, Sherlock, Cantina | The mature bounty model, already hit by AI agents (XBOW, curl) |
| Agent evidence | SWE-Lancer, agent bounty-hunter ledgers, maintainer backlash | How well agents earn bounties, and what happens to maintainers |

## Questions for every platform

1. **Product:** who posts work, who does it, and what a typical task is.
2. **Money:** currency, escrow, take rate and who pays it, payout trigger.
3. **Traction:** volume paid, bounty count, users, traffic, funding,
   revenue. Each figure needs a source and a date.
4. **Economics:** estimated yearly GMV and revenue, with the maths shown.
5. **Coding agents:** API or MCP access, agent policy, evidence that agents
   win or spam, and how the platform responds.
6. **Status:** active, shrinking, pivoted or dead, and why.
7. **Lessons:** what this platform teaches about building (a) a bounty
   marketplace and (b) the mentorship marketplace.

## Evidence rules

- Cite every number with a URL and its date. Prefer primary sources: the
  platform's own stats pages, docs, filings, founder posts and on-chain
  data.
- Label each claim as sourced, estimated (show the maths) or guessed.
- Write "not found" rather than fill a gap.
- Search as hard for evidence against the platform as for it.

## Execution

1. One research subagent per group (8 total, run in parallel). Each writes
   `competitive-research/2026-11-30-bounty-marketplaces/platforms/<group>.md`
   using the template below and returns a five-line summary.
2. I check each report for unsourced numbers and contradictions, and
   re-check the figures the conclusions depend on.
3. Landscape report: `competitive-research/2026-11-30-bounty-marketplaces/README.md`,
   with TAM/SAM/SOM in the same format as the mentorship analysis.
4. Comparison report:
   `competitive-research/2026-11-30-bounty-marketplaces/comparison-with-mentorship.md`.
   It compares market size, take rates, liquidity, agent exposure, failure
   modes and kill criteria, and ends with a recommendation.

## Per-platform report template

```markdown
# <Group>: <platforms>

Researched 2026-11-30. Verdict in one line.

## Summary            (five bullets at most)
## Platforms          (one subsection per platform: product, money, traction, status)
## Economics          (GMV and revenue estimates with maths)
## Coding agents      (access, evidence, platform response)
## What failed and why
## Lessons            (for a bounty marketplace; for the mentorship marketplace)
## Sources
```
