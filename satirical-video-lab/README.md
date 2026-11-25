# Satirical Video Lab

**Stage:** Creative exploration / first local generation benchmark

**Started:** 2026-11-25

**Possible publishing destination:** [Walnut.tv](https://walnut.tv)

## Idea

Create short, funny, AI-generated satirical videos: recognizable setups,
clear jokes, deliberate performances, and a punchline that survives the video
and audio generation process. Explore publishing selected clips on Walnut.tv.
Walnut.tv is a possible distribution destination, not a decided integration
or a requirement for the experiments.

The creative objective is an entertaining clip worth sharing. Model benchmarking
supports that objective: find a quality, turnaround time, and cost that makes
iterating on jokes practical. This is not only a leaderboard of technical specs.

## Organization

```text
satirical-video-lab/
  README.md                  # Creative direction, workflow, experiment index
  scenarios/
    office-ai-consulting.md   # Reusable scene, exact prompt and evaluation goals
  experiments/
    2026-11-25-office-h3-fl2va-pruned-q4/
      README.md              # Frozen, standalone reproduction guide and results
```

- **Scenarios** describe what we want to make, independently of the model.
  Reuse the same scene when comparing model or quantization changes.
- **Experiments** record one dated model/configuration test, with exact prompt,
  model hashes, runtime, settings, hardware, timings, outputs and limitations.
  Preserve the original prompt inside each experiment even if the scenario
  evolves later; this intentional snapshot keeps past runs reproducible.
- Add `notes/`, `references/`, `assets/`, or production-series folders only when
  there is actual content for them. Avoid empty folder scaffolding.
- Name future experiments `YYYY-MM-DD-<scenario>-<model>-<quant>`, adding a short
  configuration suffix such as `8step-seed42` when needed to avoid collisions.
  Distinguish a preview from a final-quality run.

## Starting workflow

1. Write a short gag and one reusable scene: setup, dialogue, performance,
   soundscape, duration and camera direction.
2. Make a clearly labeled rough preview to check interpretation and timing.
3. Render a higher-quality version only if the idea works.
4. Review humor, prompt adherence, dialogue accuracy, visual stability and lip
   sync. A technically valid MP4 is not automatically a good or funny video.
5. Compare variants, choose a clip and consider sharing it on Walnut.tv.
   Publishing remains a separate explicit action; nothing has been published.

## Scenarios

| Scenario | Purpose |
| --- | --- |
| [Office: AI consulting](scenarios/office-ai-consulting.md) | Seven-second deadpan office satire; tests recognizable framing, dialogue and lip sync |

## Experiments

| Experiment | Result | Evidence |
| --- | --- | --- |
| [2026-11-25: H3 FL2VA Pruned Q4](experiments/2026-11-25-office-h3-fl2va-pruned-q4/README.md) | Successful 7s, 864×480, 24fps audio/video render in 15m08s on RTX4060Ti 16GB; perceptual comparison not yet scored | Standalone download/build/render guide, pinned hashes, timings, memory measurements and comparison protocol |

## Artifacts: keep the repo lightweight

Commit prompts, guides, small configuration/measurement files, result summaries
and selected small screenshots. Do not commit model weights, build outputs,
virtual environments, generated videos or large telemetry dumps.

For the first run, full artifacts live locally at:

```text
/home/gianpaj/.local/share/minimax-h3/runs/2026-11-25-office-q4/
```

The experiment guide records exact files and SHA-256 hashes. Local paths identify
where this machine's files are; they are not a portable artifact download.
For cross-machine comparisons, add a durable asset/object-storage URL and hash
when one exists. No external asset hosting or Walnut.tv upload was done here.
The first MP4 was also sent to the originating Telegram topic as a document.

## Next comparisons

- Compare the existing local result with the user's hosted fal.ai reference,
  preserving the hosted model/endpoint, request settings and original output.
- Change only the denoiser quantization while keeping the parent/pruning,
  text encoder, VAEs, prompt, seed, runtime and generation settings fixed.
- Compare alternative models as separate pipeline experiments; document their
  native settings instead of assuming identical seeds or steps mean parity.
- Record previews separately, then test whether they predict the final result.

Use the detailed scoring and controlled-comparison procedure in the
[first reproduction guide](experiments/2026-11-25-office-h3-fl2va-pruned-q4/README.md#9-compare-future-runs-without-confounding-everything).
