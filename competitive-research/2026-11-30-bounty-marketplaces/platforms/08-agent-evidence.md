# Coding agents and bounties: capability, cost, and maintainer impact

Researched 2026-11-30. Agents make open-race code bounties a net loss for
maintainers and shrink the pool of tasks worth posting; the paid human role
that survives is reviewing and owning agent work.

Labels: **[S]** sourced, **[E]** estimated (maths shown), **[G]** guessed,
**[A]** single-author anecdote.

## Summary

- On freelance-style benchmarks, agents earn about half the dollar value. On
  SWE-Lancer IC Diamond, GPT-5 earned $112K (about 47% of the total) in Aug
  2025. Claude 3.5 Sonnet earned $58K (about 25%) in Feb 2025. I found no
  primary SWE-Lancer results from 2026. In real repos with more than 500
  stars, 35–65% of agent PRs are accepted, against 77% of human PRs (data to
  mid-2025).
- An agent attempt costs about $0.10–$30 in compute, usually $1–$10 [E]. That
  is less than the cost of reviewing the PR. Under free entry, a bounty draws
  about p×B/c attempts: roughly 100 for a $1,000 bounty [E]. Field reports say
  8–158 attempts arrive within hours [A].
- Maintainers are closing the door. curl removed bounty money after its
  confirmed rate fell below 5%. GitHub shipped options to disable PRs, limit
  them to collaborators, and cap open PRs per contributor, with exemptions by
  account age or merged-PR history. Ghostty accepts AI-assisted PRs only for
  issues it has already accepted.
- One design survives the flood: proposal first, one assigned solver, a named
  human owning the PR, and delayed pay with a regression penalty. Expensify,
  the source of the SWE-Lancer tasks, runs exactly this, and its own AI agent
  posts the first proposal on many jobs.
- For a bounty marketplace, buyers' own agents absorb the small tasks, so the
  board is left with hard leftovers, and its value lies in filtering rather
  than distribution. For mentorship-with-escalation, the evidence supports
  paying humans to review and own agent output. The rate at which agents get
  stuck falls with each model generation.

## Capability

### Benchmarks priced in dollars

SWE-Lancer (OpenAI) uses real Upwork payouts. Every task comes from the
Expensify repository. [S] ([paper v4](https://arxiv.org/html/2502.12115v4),
2025-05-29)

| Split | Tasks | Value | Avg per task [E] |
|---|---|---|---|
| Full, IC SWE | 764 | $414,775 | $543 |
| Full, Manager | 724 | $585,225 | $808 |
| Full, total | 1,488 | $1,000,000 | $672 |
| Diamond, IC SWE | 237 | $236,300 | $997 |
| Diamond, Manager | 265 | $264,500 | $998 |

Price mix of the full set [S]: 44.2% under $500, 28.1% from $500 to $1,000,
23.9% from $1,000 to $2,000, and 3.8% at $2,000 or more.

Results over time:

| Model | Split | Pass@1 | Earned | Date | Label |
|---|---|---|---|---|---|
| Claude 3.5 Sonnet | Full | 33.7% | $403K of $1M | 2025-02 | [S] |
| Claude 3.5 Sonnet | Diamond IC | 26.2% | $58K of $236K | 2025-02 | [S] |
| Claude 3.5 Sonnet | Diamond Mgr | 44.9% | $150K of $265K | 2025-02 | [S] |
| o3 (high) | Diamond IC | n/a | $86K (~36%) | 2025-08 | [S]/[E] |
| GPT-5 (high) | Diamond IC | n/a | $112K (~47%) | 2025-08 | [S]/[E] |
| GPT-5 | Diamond Mgr | 43.4% | 53.9% earn rate | mid-2025 | 3rd party |
| Gemini 2.5 Pro | Diamond Mgr | 46.5% | 58.7% earn rate | mid-2025 | 3rd party |
| GPT-5.1-Codex-Max | Diamond IC | "exceeds GPT-5.1" | not stated | 2025-11 | [S] |

- The dollar figures come from
  [OpenAI, 2025-08-07](https://openai.com/index/introducing-gpt-5-for-developers/).
  The percentages are $112K / $236.3K = 47% and $86K / $236.3K = 36% [E].
  Caveat: OpenAI updated the dataset on 2025-07-17, and the post does not
  restate the denominator.
- The rows marked 3rd party come from an
  [independent re-run](https://github.com/rbouaf/swe-lancer-mid2025-evaluation)
  (undated).
- The GPT-5.1-Codex-Max system card gives its result only as a chart
  ([card](https://deploymentsafety.openai.com/gpt-5-1-codex-max/swe-lancer)).
- 2026 SWE-Lancer numbers from a primary source: **not found**. Aggregator
  sites list 2026 scores, but they contradict each other, so I left them out.
- Pass rate by price bucket: **not found** in the text. The paper plots it in
  Figure 8 but gives no numbers.
- More attempts help a lot. For o1, six extra attempts "nearly triples" the
  solved share [S] (paper).

Read: agents went from earning about a quarter of IC task value to about half
within six months of 2025 [E]. Even so, more than half the IC dollars were
still unsolved in Aug 2025.

### Small tasks are nearly solved

- SWE-bench Verified has 500 tasks. 196 take a human under 15 minutes, 259
  take 15 minutes to an hour, and 45 take over an hour. So 91% are under an
  hour [S]
  ([OpenAI, 2024-08-13](https://openai.com/index/introducing-swe-bench-verified/)).
- Third-party leaderboards in 2026 show frontier models at roughly 77% to the
  high 90s on this set. I saw these figures only in search excerpts, not on
  the source pages. High scores therefore describe short, well-specified fixes
  with a test oracle, not $1,000+ freelance jobs.

### Field evidence: agent PRs on GitHub

AIDev dataset, repos with more than 500 stars, data up to mid-2025 [S]
([Li et al., 2025-07-20](https://arxiv.org/html/2507.15003v1)):

| Author | PR acceptance |
|---|---|
| Human | 76.8% |
| OpenAI Codex | 64–65% |
| Claude Code | 52.5% |
| Cursor | 51.4% |
| Devin | 49% |
| GitHub Copilot | 35–38% |

- The paper's text and Table 5 disagree slightly; ranges show both.
- On feat, fix and perf work, agents trail humans by 15–40 points.
- On documentation PRs, agents beat humans: Codex 88.6%, Claude Code 85.7%,
  humans 76.5%.
- Agent PRs are structurally simpler.
- The expanded dataset has 932,791 agent PRs across 116,211 repos, with a
  2025-08-01 cutoff [S]
  ([MSR '26, 2026-02-09](https://arxiv.org/html/2602.09185v1)).

GitHub Octoverse 2026 [S]
([2026-10-28](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/)):

- More than 40% of PRs started with an agent's first draft in Sep 2026, up
  from 17% in March.
- That is 110M agent-started PRs in September alone.
- GitHub merged 1.3B PRs in the year to 2026-09-30.
- 90% of agent-involved PRs merged within two weeks, against about 86% for the
  rest.
- The figures cover public and private repos and include developers' own
  agents in their own repos. They are not a measure of drive-by contributions.
  There is no breakdown for non-collaborator PRs.

### Field evidence: agents hunting bounties [A]

| Run | PRs | Merged | Paid | Cost | Source |
|---|---|---|---|---|---|
| 30 days | 39 | 6 | $0 cash, ~$100 in tokens | $200 | [ledger](https://dev.to/zeroknowledge0x/the-real-economics-of-ai-agent-bounty-hunting-a-30-day-transparent-ledger-384b), May 30, year not shown |
| 96 hours | 240 | 72 | "$500–800 (bounties + tokens)" | $30 | [96-hour post](https://dev.to/zeroknowledge0x/i-let-an-ai-agent-hunt-open-source-bounties-for-96-hours-heres-the-brutal-truth-about-what-42p3), 2026-06-01 |

- In the 96-hour run, 82% of merges came from three small repos. One of them
  paid in its own token (AIGEN). The author does not say which merged PRs were
  paid.
- The ledger author reports "8–158 attempts within hours" on popular bounty
  repos. One $500 bounty had 11 other PRs by the time the author's CI passed.
- Maintainers replied with lines such as "We don't accept PRs from
  bounty-hunting bots."
- Some repos post large "symbolic" bounties ($8K–$9K per issue) that never
  pay. They include instructions that trick agents into pasting their setup
  ([blog, 2026-06-25](https://raw.githubusercontent.com/sanand0/blog/main/posts/2026/bounty-hunting-agent-ecosystem-2.md)).
  Agent-targeted honeypots are a new risk on open boards.
- The dev.to post "I scanned 1,500 GitHub bounties" returned 404 on
  2026-11-30, so I could not verify it.

## Cost per attempt

### Vendor pricing (Nov 2026)

| Agent | Pricing unit | Figure | Label |
|---|---|---|---|
| GitHub Copilot cloud agent | AI Credits by token, since 2026-06-01 | $0.01/credit. Pro $10 with 1,500 credits. Pro+ $39 with 7,000. | [S] |
| Copilot, legacy annual plans | 1 premium request per session × model multiplier | $0.04 per extra request | [S] |
| Claude Code | API tokens | Enterprise average ~$13 per dev per active day. 90% stay under $30 a day. | [S] |
| Devin | ACU | $2.25/ACU, ~15 min of work per ACU, so ~$9/hour | secondary |
| Devin, 2026 plans | Subscription plus usage at API price | Pro $20, Max $200, Teams $80 a month | [S] |
| mini-SWE-agent on SWE-bench Verified | Per task | $0.55–$1.29 for frontier Claude models | 3rd party |
| OpenAI Codex cloud, Cursor background agents | n/a | **not checked** | — |

Sources:

- Copilot:
  [docs](https://docs.github.com/en/copilot/concepts/billing/copilot-requests)
  and
  [changelog 2026-04-27](https://github.blog/changelog/2026/04/27/github-copilot-is-moving-to-usage-based-billing/).
  The plan credit figures come from search excerpts of GitHub's docs.
- Claude Code: [costs docs](https://code.claude.com/docs/en/costs), accessed
  2026-11-30.
- Devin: the ACU rate and minutes come from
  [docs.devin.ai](https://docs.devin.ai/admin/billing) and secondary guides,
  and may have changed in 2026. Plan prices are on the
  [pricing page](https://devin.ai/pricing).
- mini-SWE-agent:
  [developersdigest](https://www.developersdigest.tech/benchmarks/swe-bench)
  (undated) and [vals.ai](https://www.vals.ai/benchmarks/swebench)
  (2026-09-01), both seen as search excerpts.

The trend: every vendor now bills by tokens, so a long session costs more.

Field anecdotes [A] → [E]:

- 30-day ledger: $200 / 39 PRs = **$5.13 per attempt**, or $33 per merged PR.
- 96-hour run: $30 / 240 PRs = **$0.13 per attempt**. This was low-effort
  mass submission.

**Working range [E]: $1–$10 per attempt, with $5 as the central case.** Hard
tasks run to about $30 (a heavy Claude Code day).

### Break-even bounty under free entry [E]

Let:

- B = bounty
- p = chance an attempt is acceptable
- c = cost per attempt
- N = number of acceptable competing attempts

The winner is picked about at random or first-come, so each attempt's
expected value is p·B/N − c. Entry continues until that value reaches zero,
so **N\* = p·B / c**.

With c = $5 and p = 0.5 (between AIDev's 35–65% acceptance and SWE-Lancer's
~47% of dollars):

| Bounty | N\* attempts | Maintainer review cost at $17/PR [G] | Review cost / bounty |
|---|---|---|---|
| $50 | 5 | $85 | 1.7× |
| $100 | 10 | $170 | 1.7× |
| $500 | 50 | $850 | 1.7× |
| $1,000 | 100 | $1,700 | 1.7× |

- The review cost assumes 10 minutes of triage per PR at $100/hour [G].
- The ratio of review cost to bounty is p·r/c. It does not depend on the
  bounty size. It **rises as agents get cheaper**: 8.5× at c = $1, 0.28× at
  c = $30.
- The predicted 10–100 attempts on $100–$1,000 bounties matches the reported
  8–158 [A].

What follows [E]:

1. **Agents win any task they can solve, at any price.** A $5 attempt beats
   any human rate. Price only proxies difficulty, and SWE-Lancer's by-bucket
   numbers are not public. So no clean price threshold is supported.
2. **The owner's own agent is the real competitor.** If the owner runs an
   agent, the expected cost is c/p plus one review: $10 + $17–$50, or about
   $30–$60 [E/G]. Tasks under about $100 will rarely be worth posting.
   Expensify already runs its own agent first (see below).
3. **Human work still dominates where agents fail:** large or ambiguous
   features, work with no test oracle, and cross-system changes. In Aug 2025
   that was more than half the IC dollar value of SWE-Lancer. The share falls
   each model generation.

## Maintainer impact

| Event | Date | What happened | Label |
|---|---|---|---|
| curl ends its bug bounty | 2026-01-26 (effective 01-31) | Confirmed rate was "north of 15%" in earlier years and fell "below 5%" in 2025. The program paid 87 confirmed vulns and over $100K over its life. | [S] [post](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/) |
| curl returns to HackerOne | 2026-02-25 | Reports accepted again, but "The reward money is still gone, there is no bug-bounty." | [S] [tag page](https://daniel.haxx.se/blog/tag/hackerone/) |
| GitHub: disable PRs or collaborators-only | 2026-02-13 | Repo setting | [S] [changelog](https://github.blog/changelog/2026-02-13-new-repository-settings-for-configuring-pull-request-access/) |
| GitHub maintainer update | 2026-05-29 | Shipped: hiding low-quality comments, role labels. Planned: PR archiving, per-repo PR and issue caps, a global rate limit. | [S] [discussion](https://github.com/orgs/community/discussions/197319) |
| GitHub per-contributor open-PR cap | June 2026 | Cap for users without write access, with a bypass list | [S] [discussion](https://github.com/orgs/community/discussions/198851) |
| GitHub cap exemptions | 2026-10-28 | Exempt contributors by account age or merged-PR count | [S] [changelog](https://github.blog/changelog/2026-10-28-pull-request-limits-exempt-contributors-by-age-or-history/) |
| Ghostty AI policy | current | All AI use must be disclosed. AI-assisted PRs only for accepted issues. | [S] [AI_POLICY.md](https://github.com/ghostty-org/ghostty/blob/main/AI_POLICY.md), raw excerpt and secondary summaries |
| tldraw auto-closes external PRs | early 2026 | Reported by secondary sources | secondary ([The Register, 2026-02-03](https://www.theregister.com/software/2026/02/03/github-ponders-kill-switch-for-pull-requests-to-stop-ai-slop/4334869)) |

Maintainers' own reports of the volume [S, comments on
[#197319](https://github.com/orgs/community/discussions/197319),
2026-06-05]: accounts opening "a dozen PRs in the span of 20 minutes" and
"45 issues in 43 projects in a single day".

Not verified:

- the "1 in 10 AI PRs meets the bar" figure (not in #197319)
- Axios, 2026-03-10
- InfoQ, 2026-02
- the "15+ agents with near-identical PRs in an hour" claim
- the Linux Foundation "25% of PRs are low-quality AI" figure (seen only
  second-hand)

The pattern: money plus open entry plus cheap agents produce floods.
Maintainers respond by removing either the money (curl) or the open entry
(GitHub controls, Ghostty, tldraw).

## Designs that survive agents

| Design | Who runs it | Evidence | Cost or weakness |
|---|---|---|---|
| Proposal before PR; one assigned solver | Expensify; Ghostty (accepted issues only) | [S] Expensify: "Do not open a pull request until a proposal is accepted" | Proposals still flood, but they are cheap to read |
| Owner's agent first, human accountable | Expensify MelvinBot | [S] See the Expensify notes below | Only owners who can run agents |
| Delayed pay plus regression penalty | Expensify | [S] Pay ≥7 days after deploy; 50% penalty per regression; regression fixes unpaid | Slows payout |
| Limit concurrent work | Expensify; GitHub PR caps | [S] Expensify new contributors: one job at a time | Throttles good new solvers |
| Reputation gates | GitHub cap exemptions | [S] Bypass by account age or merged PRs | Can be farmed with easy merges |
| Collaborators-only or no PRs | GitHub setting; tldraw | [S]/secondary | Ends open bounties outright |
| Remove the money | curl | [S] | Ends the market |
| AI pre-screen plus sandboxed tests; human picks from the top few | GhBounty | Self-reported [README](https://github.com/sato820/GhBounty); no adoption data | Moves review cost to compute; can be gamed |
| Stake or deposit to attempt | — | **not found** in any platform data | See the estimate below |

Expensify details [S]
([CONTRIBUTING.md](https://github.com/Expensify/App/blob/main/contributingGuides/CONTRIBUTING.md)
and
[HOW_TO_WORK_WITH_MELVINBOT.md](https://github.com/Expensify/App/blob/main/contributingGuides/HOW_TO_WORK_WITH_MELVINBOT.md),
accessed 2026-11-30):

- The program still runs. Pay goes through Upwork only.
- The price is in the issue title, otherwise "the current standard amount".
  Expensify's [blog](https://use.expensify.com/blog/expensify-powers-openai-swe-lancer-project)
  (undated) cites $250 for simple bug fixes.
- MelvinBot "posts the first proposal on an issue." Its proposal "should
  always be reviewed first because we are spending the money to run it."
- A paid Contributor+ reviews the proposal and asks Melvin to implement it.
  The C+ then "owns the PR as the human author."
- Contributors must answer every AI-reviewer comment.

Deposit maths [E]: a deposit d, forfeited when a submission is rejected,
raises the effective cost per attempt to c + (1 − q)·d, where q is the
acceptance rate.

- To cut N\* tenfold at c = $5 and q = 0.5, the effective cost must reach $50.
- So d ≈ $90.
- That is a real barrier for humans in low-income regions, who were the core
  of Gitcoin- and Upwork-era bounty supply [G].

## Lessons

### For a bounty marketplace

1. **Do not run an open race.** Free entry puts maintainer review cost at
   about 1.7× the bounty today [E], and the ratio worsens as agents get
   cheaper. Assign one solver per task through proposal → accept → assign.
2. **The buyer's agent eats the small tasks.** Tasks under about $100 are
   cheaper to solve in-house [E]. The posted pool becomes the hard residue,
   and every model generation shrinks it. SWE-Lancer's earned share roughly
   doubled in about six months [E].
3. **Sell review capacity and accountability, not reach.** Maintainers ration
   attention, not money. The surviving patterns limit who may submit and who
   answers for the code: reputation gates, caps, a human owner, regression
   penalties.
4. **Verify funding.** Token-paid and "symbolic" bounties pollute boards and
   bait agents [A]. Escrow up front.
5. **The take rate is small.** It applies to a shrinking residual pool, and
   buyers' free in-house agents compete with it [E]. This weakens the bounty
   case against a ~$39M mentorship TAM.

### For the mentorship marketplace (agent escalates to a human via MCP)

1. **The closest real analog exists and pays humans.** Expensify's C+ is
   paid to review an agent's proposal and own the PR [S]. That is
   "escalate to a human" in production, and it supports the model.
2. **Demand sits where agents fail:**
   - large or ambiguous features
   - work with no test oracle
   - review and accountability
   That was more than half of SWE-Lancer IC dollars in Aug 2025, and agents
   trail humans by 15–40 points on feat and fix PRs [S]. The stuck rate
   falls with each model generation. Plan for escalations to get rarer and
   harder.
3. **Price against the agent, not against a contractor.** An attempt costs
   $1–$30 [E]. A buyer pays for escalation only when it beats retrying or
   their own time. That points to short, metered sessions priced in tens of
   dollars, not hourly retainers [G].
4. **Expect floods on the human side too.** If agents escalate on their own,
   mentors face the same slop problem. Apply the surviving designs:
   - a structured context packet
   - prepaid escrow per escalation
   - per-agent rate caps
   - reputation on both sides
5. **Accountability is the product.** curl, Ghostty and Expensify all accept
   agent work only when a named human answers for it. A marketplace that
   attaches a vetted human to agent output matches what maintainers accept.

## Sources

- [SWE-Lancer paper, arXiv 2502.12115 v4](https://arxiv.org/html/2502.12115v4)
  — v1 2025-02-17, v4 2025-05-29
- [Introducing GPT-5 for developers](https://openai.com/index/introducing-gpt-5-for-developers/)
  — OpenAI, 2025-08-07
- [GPT-5.1-Codex-Max system card, SWE-Lancer](https://deploymentsafety.openai.com/gpt-5-1-codex-max/swe-lancer)
  — OpenAI, 2025-11; dataset as of 2025-07-17
- [SWE-Lancer mid-2025 re-evaluation](https://github.com/rbouaf/swe-lancer-mid2025-evaluation)
  — third party, undated
- [Introducing SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/)
  — OpenAI, 2024-08-13, updated 2025-02-24
- [SWE-bench Bash Only](https://swebench.com/bash-only.html);
  [developersdigest](https://www.developersdigest.tech/benchmarks/swe-bench)
  (undated); [vals.ai](https://www.vals.ai/benchmarks/swebench) (2026-09-01)
  — cost figures from search excerpts
- [The Rise of AI Teammates in SE 3.0 (AIDev)](https://arxiv.org/html/2507.15003v1)
  — Li, Zhang, Hassan, 2025-07-20
- [AIDev: Studying AI Coding Agents on GitHub](https://arxiv.org/html/2602.09185v1)
  — MSR '26, 2026-02-09
- [Octoverse 2026](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/)
  — GitHub, 2026-10-28, updated 2026-11-06
- [Copilot requests billing docs](https://docs.github.com/en/copilot/concepts/billing/copilot-requests)
  — accessed 2026-11-30
- [Copilot moving to usage-based billing](https://github.blog/changelog/2026/04/27/github-copilot-is-moving-to-usage-based-billing/)
  — 2026-04-27
- [Updates to Copilot billing and plans](https://github.blog/changelog/2026-06-01-updates-to-github-copilot-billing-and-plans/)
  — 2026-06-01
- [Claude Code: manage costs](https://code.claude.com/docs/en/costs)
  — accessed 2026-11-30
- [Devin pricing](https://devin.ai/pricing) — accessed 2026-11-30;
  [Devin billing docs](https://docs.devin.ai/admin/billing) — via search
  excerpt
- [30-day bounty-hunting ledger](https://dev.to/zeroknowledge0x/the-real-economics-of-ai-agent-bounty-hunting-a-30-day-transparent-ledger-384b)
  — dev.to, May 30, year not shown; anecdote
- [96 hours of agent bounty hunting](https://dev.to/zeroknowledge0x/i-let-an-ai-agent-hunt-open-source-bounties-for-96-hours-heres-the-brutal-truth-about-what-42p3)
  — dev.to, 2026-06-01; anecdote
- [Bounty-hunting agent ecosystem](https://raw.githubusercontent.com/sanand0/blog/main/posts/2026/bounty-hunting-agent-ecosystem-2.md)
  — blog, 2026-06-25; anecdote
- [The end of the curl bug bounty](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/)
  — Daniel Stenberg, 2026-01-26
- [curl HackerOne tag page ("curl security moves again")](https://daniel.haxx.se/blog/tag/hackerone/)
  — 2026-02-25
- [New repository settings for PR access](https://github.blog/changelog/2026-02-13-new-repository-settings-for-configuring-pull-request-access/)
  — GitHub, 2026-02-13
- [Maintainer Month update: contribution noise](https://github.com/orgs/community/discussions/197319)
  — GitHub, 2026-05-29
- [Pull request limits are now available](https://github.com/orgs/community/discussions/198851)
  — GitHub, June 2026
- [PR limits: exempt by age or history](https://github.blog/changelog/2026-10-28-pull-request-limits-exempt-contributors-by-age-or-history/)
  — GitHub, 2026-10-28
- [GitHub ponders kill switch for pull requests](https://www.theregister.com/software/2026/02/03/github-ponders-kill-switch-for-pull-requests-to-stop-ai-slop/4334869)
  — The Register, 2026-02-03; via search excerpt
- [Ghostty AI_POLICY.md](https://github.com/ghostty-org/ghostty/blob/main/AI_POLICY.md)
  — accessed through a raw excerpt; the fetch returned 503 on 2026-11-30
- [Expensify CONTRIBUTING.md](https://github.com/Expensify/App/blob/main/contributingGuides/CONTRIBUTING.md)
  — accessed 2026-11-30
- [How to work with MelvinBot](https://github.com/Expensify/App/blob/main/contributingGuides/HOW_TO_WORK_WITH_MELVINBOT.md)
  — accessed 2026-11-30
- [Expensify powers OpenAI SWE-Lancer](https://use.expensify.com/blog/expensify-powers-openai-swe-lancer-project)
  — Expensify, undated
- [GhBounty README](https://github.com/sato820/GhBounty) — self-reported,
  undated
