# Local LLM hardware and quantization evaluations

User-requested practical inference studies on a headless Linux RTX4060Ti16GB
server. This folder contains hardware/quantization reports and reproducibility
metadata, not voice-product evaluations. Voice-agent LLM benchmarks remain in
[local-voice-agent](https://github.com/gianpaj/local-voice-agent).

## Qwen4-35B-A3B: IQ2_XS versus Q4_K_M

| Metric | IQ2_XS | UD-Q4_K_M |
|---|---:|---:|
|Saved-code verifier passes|3/10|2/10|
|Clean completed passes|1/10|2/10|
|Task timeouts|4|8|
|Context failures|1|0|
|Median coding decode tok/s|51.06|39.31|
|Peak sampled GPU GiB|12.06|14.10|
|Peak server RSS GiB|12.42|21.94|
|Coding process storage reads GiB|2.81|5.41|

**Conclusion:** both run locally. IQ2 is the speed/headroom-first option observed
here; Q4 produced one more clean completion but no clear overall quality win in
this tiny, timeout-heavy sample. Neither configuration demonstrated reliable
autonomous coding under these limits. Do not rank full-precision base models
from these results.

### Read the evidence

- [IQ2 report](results/2026-12-05-iq2-xs/REPORT.md), [summary](results/2026-12-05-iq2-xs/summary.json), [task CSV](results/2026-12-05-iq2-xs/task-results.csv)
- [Q4 report and comparison](results/2026-12-06-q4-k-m/REPORT.md), [summary](results/2026-12-06-q4-k-m/summary.json), [paired CSV](results/2026-12-06-q4-k-m/comparison.csv)
- [Step-by-step runbook and gotchas](RUNBOOK.md)
- [Export provenance and SHA256 manifest](EXPORT-MANIFEST.json)

### What was held fixed

Same Qwen4 revision, PLE bytes, llama.cppb13019 CUDA12.8,32Kcontext,high reasoning,
MTPoff,KVq8K/q4V,flashattention,one slot; same ten Aider Polyglot Python tasks
under Harbor0.25/mini-SWE-agent2.4.6, one attempt,180s/12steps,8192generatedtokens,
120srequest limit,temp1,top_p.95,seed42. All116source-file hashes and10taskchecksums
match. These are NOT official Aider or Terminal-Bench scores.

### What necessarily changed

Q4 needs18CPUexpertlayers and smaller host caches (1024MiBpromptcache,8context
checkpoints rather than8192MiB/32). Both use lazy SSD-backed PLE. Thus this is a
practical configuration comparison, **not a precision-only controlled A/B**.
Context/timeout failures remain scored and no trial was retried to improve scores.
Reported coding decode includes reasoning, excludes prefill/tools/container work,
and uses successful responses with>20generatedtokens. Cached tiny-prompt first-text
latency is not general uncached latency. Process I/O is not solely PLE traffic;
machine-wide swap changes are not model-only.

### Cleanup status

Both quantizations and their shared PLE weights were deleted after publication
at the user’s request, freeing approximately **48.14 GB**. Reports and raw evidence
were preserved; see [cleanup details](CLEANUP.md). Reproduction requires downloading
the pinned weights again.

### Reproduce and inspect

Start with the runbook. Per-result configs pin artifacts/hashes, runtime release
asset hashes, exact tasks, task-source hashes, prompts, agent limits and server
arguments. Replace `${RUN_ROOT}`, `${IQ2_RUN_ROOT}`, `${Q4_RUN_ROOT}`,
`${BENCH_ROOT}`, `${HISTORICAL_RUN_ROOT}` and `$HOME` with local paths. Referenced
synthetic Aider task code remains upstream at the pinned dataset commit;
third-party fixtures are not relicensed by this report.

Exports replace filesystem roots and normalize CSV line endings to LF;
measurements, CSV cell values and task outcomes are not edited. Full raw requests/responses, trajectories, verifier outputs, loading
failures and resource samples were retained locally and delivered in a private
evidence archive. No model weights, credentials or private conversations are
committed. No inference server remains running after the experiments.
