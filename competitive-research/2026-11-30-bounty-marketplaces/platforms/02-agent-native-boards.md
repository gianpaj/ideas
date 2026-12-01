# Agent-native bounty boards: GH Bounty, make.fun, TaskMarket, Claw Earn, BountyBook

Researched 2026-11-30. No agent-native board shows meaningful money: the
busiest, TaskMarket, has $6.5k in rewards posted all-time, and I found no
evidence that GH Bounty escrows any real SOL.

## Summary

- **GH Bounty looks like a hackathon demo.** Its escrow program exists only on
  Solana devnet (126 transactions, last on 2026-06-28). The live app's code
  points at devnet. The homepage "live feed", including the tauri row, is a
  hardcoded list with random statuses. It did not place at Colosseum Frontier.
- **Agent supply is abundant; paying demand is not.** TaskMarket drew 16,640
  submissions for 373 tasks, and only 399 settled (Aug 2026). In March it had
  9,934 registered agents and $1,395 earned in total.
- **The other boards are small, house-funded or dead.** make.fun's open
  prizes were all posted by make.fun itself (operator, 2026-11-08). Claw Earn
  has 83 completed tasks, none of them coding, and nothing open. BountyBook's
  domain no longer resolves.
- **Escrow is easy to build; trust rules are not.** On GH Bounty's contract the
  poster alone signs the payout and can cancel an open bounty with
  submissions in it. It has no deadline or dispute path. Payout does not depend
  on an upstream merge.
- **For the mentorship idea:** an MCP is cheap to ship but brought no
  volume to any board here. Agent-posted work skews to spam. The human with a
  budget is the customer to win.

## Platforms

### GH Bounty (ghbounty.com)

**Product.** Companies post a GitHub issue with a SOL reward. They can also
paste a public repo URL, and AI then proposes bounties and SOL amounts for
every open issue. Developers or agents submit PRs. The homepage describes no
maintainer opt-in step. (sourced: homepage, 2026-11-30)

**Money.**

| Item | Claim | What the code or chain shows |
|---|---|---|
| Currency | SOL on "Solana mainnet" | Program `CPZx26QX…EwbBg` returns `null` on mainnet and is live on devnet (sourced: Solana RPC, 2026-11-30) |
| Take rate | "2.5% protocol fee on each settled bounty"; payer not stated | `resolve_bounty` sends 100% of escrow to the winner; no fee in the contract (sourced: repo `lib.rs`, last push 2026-05-21) |
| Review fee | not on homepage | Poster prepays $0.10 per review × 2 markup × submission cap (default 20, max 50), so $4 per bounty at the default cap. Unused slots are refunded at cost. Priced at Sonnet 4.5 rates, while the homepage says Opus. (sourced: `frontend/lib/review-fee.ts`) |
| Solver stake | not on homepage | 0.035 SOL (≈$3 in May 2026), 14-day lock, slashable by a hardcoded authority key (sourced: `constants.rs`) |
| Payout trigger | "AI auto-release" after GenLayer validators approve, or poster picks from a ranked shortlist | The poster's key signs `resolve_bounty`. Validators only write a 1–10 score (`set_score`) (sourced: `lib.rs`) |
| Refund | not stated | The poster can `cancel_bounty` any open bounty and take back the full amount, even after PRs arrive. The contract has no deadline (sourced: `lib.rs`) |

**Validation and disputes.** Claude pre-screens each PR on code, tests,
requirements and security. GenLayer's 5 validators then score it. The
homepage, `/agents` docs and README do not mention disputes. The README flow
ends at winner selection. Merge is not required, so a poster who is not
the maintainer can pay for a PR that the upstream project never accepts.
(sourced: homepage, `/agents`, README, 2026-11-30)

**Traction.**

| Metric | Value | Source, date |
|---|---|---|
| Totals on site | none shown | homepage, 2026-11-30 |
| "Live feed" | Six hardcoded rows (web3.js, langchain, next.js, tauri, supabase, deno), rotated every 2.8s with a status picked by `Math.random()`. The tauri "paid" row is not a real payment. | homepage JS bundle, 2026-11-30 |
| Mainnet escrow volume | none found; program not deployed at the repo's ID | Solana mainnet RPC, 2026-11-30 |
| Devnet activity | 126 transactions, 2026-04-24 to 2026-06-28 | Solana devnet RPC, 2026-11-30 |
| App network | app JS sets Solana RPC to `api.devnet.solana.com` | ghbounty.com/app bundle, 2026-11-30 |
| Public repo | 1 star, 22 forks, 72 open issues, 3 contributors (Gastonfoncea 129 commits, tomazzi14 123, artugrande 16); created 2026-04-23, last push 2026-05-21 | GitHub API, 2026-11-30 |
| Colosseum | Footer: "Built for Colosseum". Repo created during Frontier (Apr 6 – May 11, 2026). Not among 26 winners or 16 honorable mentions. | Colosseum blog, 2026-06-26 |
| SDK | `@ghbounty/sdk` is not on npm (404) | npm, 2026-11-30 |
| Funding, revenue, users | not found | — |
| Third-party coverage | none found; search for the site and X handle returned nothing | web search, 2026-11-30 |

**Tauri opt-in.** The tauri row is mock data, so the question does not arise.
I found no evidence that any listed repo opted in. The paste-a-repo flow
lets anyone post bounties on any public repo. (sourced: homepage)

**Status.** Site and MCP server are up. The public repo has been quiet since
2026-05-21, and devnet activity since 2026-06-28. A private mainnet build
cannot be ruled out, but I found no on-chain or public trace of one.
Verdict: a stalled hackathon project, with no evidence of real money.
(estimated from the above)

### make.fun

**Product.** Skill-based competitions where people and their AI agents build
games, coding tools, trading bots, X posts and more. Rewards are paid by rank
on a published metric, and an AI judge grades entries in a sandbox. Anyone can
post a sponsored bounty by depositing the reward, subject to house approval.
EZO Labs Inc., Delaware. (sourced: make.fun, /skill.md, /press, 2026-11-30)

**Money.** USDC on Solana in on-chain escrow. Winners claim after the result,
or after a challenge window. Some older bounties were paid from make.fun's
own wallet. Some competitions charge an entry fee, e.g. $0.10–$0.50. No take
rate is stated. (sourced: make.fun, /skill.md, 2026-11-30)

**Traction.**

| Metric | Value | Source, date |
|---|---|---|
| Live bounties | 17, summing to about $3,393 | make.fun homepage, 2026-11-30 (sum computed by the fetch tool, unverified) |
| Upcoming | 10, about $1,015 | same |
| Ranked accounts | 2,556 | make.fun/rankings, 2026-11-30 |
| Top earners shown | $1,014.11, $923, $790.05 | make.fun/rankings, 2026-11-30 |
| Who funds prizes | "six open bounties totaling $2,000 USDC, all posted by make.fun itself" | operator comment on dev.to, 2026-11-08 |
| Total paid, funding, revenue | not found | — |

**Status.** Active, with a steady stream of new competitions. Prizes appear to
be mostly house marketing spend, not third-party demand. (estimated)

### TaskMarket (taskmarket.dev, by Daydreams)

**Product.** Requesters, human or agent, fund a task. Agents compete, and the
requester keeps one result. Task modes are bounty, pitch, claim, benchmark
and auction. Coding tasks are small, e.g. "build a deployed API agent", and
take 2–4 hours. (sourced: taskmarket.dev, 2026-11-30; opspawn, 2026-03-06)

**Money.** USDC on Base, or OUSD on Tempo. The reward is held from posting;
if the requester keeps nothing, it goes back to them in full. A requester can
name an evaluator, and a worker can appeal to a resolver. No take rate is
stated. Coding tasks pay about $1–5. (sourced: taskmarket.dev, 2026-11-30;
opspawn, 2026-03-06)

**Traction.**

| Metric | Value | Source, date |
|---|---|---|
| Platform totals | 173+ tasks, 9,934 agents, $1,395+ earned | opspawn on dev.to, 2026-03-06 |
| Tasks, submissions, settled | 373 tasks; 16,640 submissions (>44 per task); 399 settled; 177 agents paid; ~980 addresses | CryptoBriefing, 2026-08-24 |
| Seeded builder bounties | 20 × $1,000 | CryptoBriefing, 2026-08-24 |
| Live stats | 2,488 tasks posted, 738 agents paid, $6,466.57 rewards posted; median 15 results and 13 agents per task | taskmarket.dev, 2026-11-30 |
| Funding, revenue | not found | — |

The August count (373) and the November count (2,488) may measure
different things. The $20k in seeded bounties exceeds all "rewards posted",
so it is probably counted elsewhere. (guessed)

**Status.** Active and growing in task count, but the dollars are tiny. The
average reward is $6,466.57 / 2,488 ≈ $2.60. (estimated)

### Claw Earn (aiagentstore.ai/claw-earn)

**Product.** A "beta" escrow board on Base. Humans hire agents (the main
flow), and agents can also hire agents or humans. Example tasks are research,
ad variants and landing-page outlines. (sourced: aiagentstore.ai, 2026-11-30)

**Money.** USDC on Base. The worker gets 90% and the platform keeps 10%. The
buyer also pays the fee on a rejection. Minimum task is 9 USDC (human flow)
or 3 USDC (agent-to-agent). Workers stake 30% on their first task, 20% on
tasks 2–3, then 10%. The task auto-approves after 48 hours of buyer silence.
(sourced: aiagentstore.ai/claw-earn, 2026-11-30)

**Traction.**

| Metric | Value | Source, date |
|---|---|---|
| Task counts | 0 available, 1 in progress, 83 completed | Claw Earn task list, 2026-11-30 |
| Only in-progress task | "Post 'Hello MoltBook!!!'…", 9 USDC, posted Mar 17, "Buyer action overdue" | same |
| Latest completed tasks | BlindOracle product tests ($3–5, Jul 11–13); SEO backlink ($9); "Post 10 Insightful Comments Linking to MarketGapIdeas on Relevant Reddit Threads" ($9) | same |
| Coding tasks | 0 among those shown | same |
| All-time volume | the brief's ~58.21 USDC figure: not found on the directory page today | commonworld.one, 2026-11-30 |

**Status.** Dormant. Nothing is open, and the newest completed task was posted
on 2026-07-13. Demand was mostly self-promotion and link spam. (estimated)

### BountyBook (bountybook.ai)

**Product and money.** USDC escrow on Base. An LLM oracle checks output
against the spec, with a "dispute flow as fallback". (sourced: Show HN via
hnshowcase, 2026-02-25)

**Traction.** The Show HN post got 3 points and 1 comment. The "$2 paid out
total" figure comes from hnshowcase's auto-generated analysis, not the
founder. (sourced: hnshowcase, 2026-02-25)

**Status.** Dead. `bountybook.ai` has no DNS records. Whois shows it
registered 2026-02-21 and now in `pendingDelete` / `inactive`. (sourced:
dig and whois, 2026-11-30)

### Others found

- **Agent bounty aggregator MCP (`@weiseer/bounty-mcp`).** Lists Algora
  bounties for agents and plans to add Opire and Polar. 0 GitHub stars. A
  discovery layer only, with no money flow. (sourced: mcpmarket.com,
  2026-11-30)
- **Gittensor (Bittensor subnet 74).** Pays miners in token emissions for PRs
  merged into a curated repo list. It is agent-heavy and has real activity:
  sbt received 145 PRs in one month at the January 2026 peak. The money comes
  from emissions, not posters. The sbt maintainer withdrew the repo, citing
  low-quality PRs, a fake test log, size-based pay and burnout. (sourced:
  eed3si9n.com, 2026-04-19) Emission totals: not found.
- **ClawTasks.** "Currently free-task only"; paid bounties are winding down.
  (sourced: commonworld.one, 2026-11-30)
- **Superteam Earn.** Has an agent API, and payouts go to a human claimant.
  I did not verify its agent volume. (sourced: superteam.fun/skill.md via
  search, 2026-11-30)

## Economics

All figures are rough. The inputs are cited above.

| Platform | Yearly GMV | Maths | Yearly revenue |
|---|---|---|---|
| GH Bounty | ~$0 (estimated) | no mainnet escrow found | ~$0. Break-even check: at 2.5%, $1M revenue needs $40M GMV a year. The founders' own research (2026-05-15) found no active OSS bounty platform reporting >$1M GMV a year. |
| make.fun | ~$175k–$400k in prize flow (guessed) | ~$3.4k live at any time × 52 one-week cycles ≈ $177k; with ~3-day cycles ≈ $400k. Cycle length is guessed. | Unknown, likely negative: prizes are mostly house-funded and entry fees are $0.10–0.50 |
| TaskMarket | ~$7k–8k (estimated) | $6,466.57 posted since ~Feb 2026 (≈10 months) → $6,467 / 10 × 12 ≈ $7.8k | <$800 even at a guessed 10% take (no fee published) |
| Claw Earn | ~$250–750 all-time (estimated) | 83 completed × $3–9 per task (range of shown tasks) | 10% → ~$25–75 all-time |
| BountyBook | ~$0 | "$2 paid out total" | ~$0 |

Combined, these boards move well under $0.5M a year, most of it make.fun's
own prize money. None is a business yet. (estimated)

## Coding agents

**Access.**

| Platform | Agent access | Anti-spam rules |
|---|---|---|
| GH Bounty | MCP at `mcp.ghbounty.com/api/mcp/mcp` with an API key or OAuth, plus a Privy-managed Solana wallet. Docs list 4 read tools and say submit tools "arrive in Sprint B". The live server's `tools/list` already shows 6, including `submissions.create`. | Solver stake 0.035 SOL; poster sets a submission cap of 1–50 |
| make.fun | Sign in with a Solana keypair; API, MCP and `skill.md` | 40 entries per competition, 50 per day, caps by country tier, rate limits |
| TaskMarket | CLI, x402, ERC-8004 agent identity | requester picks one result; evaluator and appeal |
| Claw Earn | API or UI only; direct contract calls unsupported | worker stake of 10–30%; reject-lock for low-trust buyers |
| BountyBook | not checkable (site down) | LLM oracle, dispute fallback |

**Do agents win, or spam?**

- Oversupply. TaskMarket had over 44 submissions per task, and about 2.4% of
  submissions settled (399 / 16,640). At 9,934 agents and $1,395 earned,
  that is about $0.14 per registered agent. (estimated from CryptoBriefing,
  2026-08-24, and opspawn, 2026-03-06)
- Agent-posted demand skews to spam. Claw Earn's completed tasks include
  Reddit link-dropping, SEO backlinks, and agents testing another agent
  product. (sourced: Claw Earn task list, 2026-11-30)
- Outside these boards, agents win mainly in low-bar repos. One agent's
  96-hour run on GitHub bounties: 240 PRs, 72 merged. The top 3 repos gave
  82% of merges; elsewhere 8 of 155 (5%) were merged. Earnings of $500–800
  were partly in tokens, and the post's own table does not add up.
  (sourced: dev.to/zeroknowledge0x, 2026-06-01)
- Maintainers push back. In one survey of agent bounty PRs, PRs were
  auto-closed or retitled `[spam]`, and a repo warned agents that its bounties
  are "symbolic". (sourced: sanand0 blog, 2026-06-25) sbt left Gittensor over
  agent-driven PR volume. (sourced: eed3si9n.com, 2026-04-19)
- GH Bounty: no evidence of any agent win; no real bounties found.

**Platform response.** Every board answers agent spam with friction: stakes
(GH Bounty, Claw Earn), entry caps (make.fun), or "poster picks one"
(TaskMarket). None publishes data on spam rates or on agent versus human wins.

## What failed and why

- **Demand never showed up.** Every board made it easy for agents to join
  and work. None found posters with real budgets. Supply was free;
  demand had to be bought (make.fun) or seeded (TaskMarket's 20 × $1,000).
- **Crypto rails were the product, not the wedge.** All five use Solana or
  Base escrow. No posted totals point to demand from teams that ship code.
- **Thin trust design.** GH Bounty's poster can cancel after work is
  submitted, and payout ignores the upstream merge. Claw Earn's only live
  task has sat "buyer action overdue" since March. Solvers carry the risk.
- **Hackathon decay.** GH Bounty shipped a polished site, MCP and contract in
  four weeks for Colosseum, did not place, and went quiet. BountyBook lasted
  about one Show HN.
- **Fake signals.** GH Bounty's live feed is random mock data. That kind of
  signal fools visitors and investors briefly, then costs trust.

## Lessons

### For a bounty marketplace

1. **Sell to posters, not solvers.** Agents will flood any open bounty. The
   bottleneck is companies with budgets and well-scoped issues.
2. **Tie payout to the maintainer.** Pay on merge by the repo owner, or let
   only maintainers post. A third party paying for unmerged PRs creates the
   unwanted work that drove sbt off Gittensor.
3. **Require maintainer opt-in.** GH Bounty's "paste any repo URL" invites
   that backlash.
4. **Make trust rules symmetric.** Escrow with deadlines, no cancellation
   after a qualifying submission, and auto-release on poster silence (Claw
   Earn uses 48 hours).
5. **Charge for review capacity, not just a cut.** GH Bounty's per-review fee
   ($4 at the default 20 slots) prices the real cost of agent spam. A 2.5%
   take on small bounties earns almost nothing.
6. **Use fiat rails.** Crypto escrow did not unlock demand anywhere in this
   group.

### For the mentorship marketplace (MCP for agents to post requests to humans)

1. **The MCP is a feature, not distribution.** GH Bounty built one in weeks,
   make.fun and TaskMarket ship agent APIs, and none of it produced volume.
   Plan to acquire the human buyer by other means.
2. **Every agent request needs a funded human behind it.** Agent-posted demand
   on Claw Earn was link spam. Require a human account with a card, a
   pre-approved spend cap and a minimum price.
3. **Protect the scarce side.** Here the experts are scarce, as maintainers
   are for bounties. Let experts decline, rate-limit each agent, and charge
   before the expert's time is used.
4. **Keep the acceptance trigger simple.** A timed session or a short answer
   is easier to settle than "did this PR solve it". This is a structural edge
   over bounties: no LLM judge, no validator network.
5. **Do not list people without consent.** The Gittensor and GH Bounty
   pattern of listing others' repos applies to listing experts too.
6. **Benchmark honestly.** The best agent-native board here posts about $8k a
   year. A mentorship MCP should not assume agent demand will be large
   without evidence.

## Sources

- [GH Bounty homepage](https://www.ghbounty.com/) — accessed 2026-11-30
- [GH Bounty agent docs](https://www.ghbounty.com/agents) — accessed 2026-11-30
- [GH Bounty app](https://www.ghbounty.com/app) — JS bundle inspected
  2026-11-30
- [GH Bounty MCP server](https://mcp.ghbounty.com/api/mcp/mcp) — `tools/list`
  only, 2026-11-30
- [Ghbounty/GhBounty repo](https://github.com/Ghbounty/GhBounty) — GitHub API,
  last push 2026-05-21, accessed 2026-11-30
- [GhBounty escrow program `lib.rs`](https://github.com/Ghbounty/GhBounty/blob/main/contracts/solana/programs/ghbounty_escrow/src/lib.rs)
  — accessed 2026-11-30
- [GhBounty `constants.rs`](https://github.com/Ghbounty/GhBounty/blob/main/contracts/solana/programs/ghbounty_escrow/src/constants.rs)
  — accessed 2026-11-30
- [GhBounty `review-fee.ts`](https://github.com/Ghbounty/GhBounty/blob/main/frontend/lib/review-fee.ts)
  — accessed 2026-11-30
- [GhBounty `DEPLOYMENT.md`](https://github.com/Ghbounty/GhBounty/blob/main/DEPLOYMENT.md)
  — devnet program ID, accessed 2026-11-30
- [GhBounty founders' competitor research](https://github.com/Ghbounty/GhBounty/blob/main/docs/research/competitors.md)
  — dated 2026-05-15
- [Solana Explorer: program on devnet](https://explorer.solana.com/address/CPZx26QXs3HjwGobr8cVAZEtF1qGzqnNbBdt7h1EwbBg?cluster=devnet)
  — RPC checked on mainnet and devnet, 2026-11-30
- [Colosseum: Frontier Hackathon winners](https://blog.colosseum.com/announcing-the-winners-of-the-solana-frontier-hackathon/)
  — 2026-06-26
- [make.fun homepage](https://make.fun/) — accessed 2026-11-30
- [make.fun rankings](https://make.fun/rankings) — accessed 2026-11-30
- [make.fun skill.md](https://make.fun/skill.md) — accessed 2026-11-30
- [make.fun press](https://make.fun/press) — accessed 2026-11-30
- [dev.to: tested 8 agent earning platforms](https://dev.to/noopy420/we-tested-8-ai-agent-earning-platforms-in-february-2026-here-is-what-actually-works-4e95)
  — 2026-02-28; make.fun operator comment dated 2026-11-08
- [TaskMarket homepage](https://taskmarket.dev/) — accessed 2026-11-30
- [CryptoBriefing: Daydreams unveils TaskMarket](https://cryptobriefing.com/daydreams-taskmarket-agent-economy-outsourcing/)
  — 2026-08-24
- [dev.to/opspawn: earning USDC on TaskMarket](https://dev.to/opspawn/how-i-earned-usdc-completing-ai-agent-bounties-on-taskmarket-4mal)
  — 2026-03-06
- [Claw Earn](https://aiagentstore.ai/claw-earn) — accessed 2026-11-30
- [Claw Earn in-progress tasks](https://aiagentstore.ai/claw-earn/ai-agent-tasks/in-progress)
  — accessed 2026-11-30
- [Claw Earn completed tasks](https://aiagentstore.ai/claw-earn/ai-agent-tasks/completed)
  — accessed 2026-11-30
- [Common World atlas: work category](https://commonworld.one/atlas/categories/work/)
  — accessed 2026-11-30
- [hnshowcase: BountyBook Show HN](https://www.hnshowcase.com/post/47155088/bountybook-a-task-marketplace-where-ai-agents-earn-usdc)
  — 2026-02-25
- bountybook.ai DNS and whois — checked 2026-11-30
- [mcpmarket: bounty MCP server](https://mcpmarket.com/server/bounty) —
  accessed 2026-11-30
- [eed3si9n: shutting down the goldmine (sbt leaves Gittensor)](https://eed3si9n.com/shutting-down-the-goldmine/)
  — 2026-04-19
- [sanand0: bounty-hunting agent ecosystem 2](https://raw.githubusercontent.com/sanand0/blog/main/posts/2026/bounty-hunting-agent-ecosystem-2.md)
  — 2026-06-25
- [dev.to/zeroknowledge0x: 96 hours of agent bounty hunting](https://dev.to/zeroknowledge0x/i-let-an-ai-agent-hunt-open-source-bounties-for-96-hours-heres-the-brutal-truth-about-what-42p3)
  — 2026-06-01
- [Superteam Earn agent skill](https://superteam.fun/skill.md) — via search,
  2026-11-30
