# Qwen4: 4-bit versus IQ2 on an RTX 4060 Ti 16GB

## Bottom line
Both configurations completed all 10 trials. Q4 passed 2/10 verifiers and finished both passing tasks cleanly. IQ2 passed 3/10 verifiers, but only 1/10 finished cleanly. This tiny, timeout-heavy sample does not establish a quality ranking.
Q4's median coding decode rate was 39.31 tokens/s versus 51.06 for IQ2: 23.0% slower. It also used more host memory and storage I/O. IQ2 is the speed/headroom-first option observed here; Q4 is feasible, but its extra resources did not produce a clear overall win under these short task budgets.

## Measured comparison

| Metric | IQ2_XS | UD-Q4_K_M |
|---|---:|---:|
| Saved-code verifier passes | 3/10 | 2/10 |
| Clean completed passes | 1/10 | 2/10 |
| 180s task timeouts | 4 | 8 |
| Context-limit failures | 1 | 0 |
| Median coding decode tok/s | 51.06 | 39.31 |
| Decode response count (>20tokens) | 91 | 66 |
| Peak sampled GPU GiB | 12.06 | 14.10 |
| Peak server RSS GiB | 12.42 | 21.94 |
| Peak sampled server VmSwap MiB | 0.00 | 205.57 |
| Coding process storage reads GiB | 2.81 | 5.41 |

## What was held fixed
- Same Qwen4 family and checkpoint revision, identical PLE bytes, and llama.cpp b13019 CUDA 12.8 runtime. Model and runtime hashes were verified.
- Same 32,768-token context, high coding reasoning, one slot, text-only input, flash attention, q8_0 K / q4_0 V cache, and no MTP drafting.
- Same Aider Polyglot Python-10 seed-42 subset, Harbor 0.25.0 and mini-SWE-agent 2.4.6. Dataset revision and all 116 source-file hashes are pinned. All 10 final task checksums matched the IQ2 run.
- One attempt per task, sequential execution, 180 seconds, 12 steps, 8,192 generated tokens per reply and a 120-second request timeout; temperature 1, top-p 0.95 and seed 42. No scored failure was rerun or given more time.
- These are local scaffold results, **not official Aider or Terminal-Bench scores**.

## Material configuration differences
Q4 cannot fit its entire backbone on this 16GB GPU. It used 18 CPU-expert layers; IQ2 kept its experts on the GPU. The Q4 loader recorded CPU-expert buffers of 5,056 + 3,168 MiB and a CUDA model buffer of 13,433.78 MiB. A log saying all 42 layers were offloaded does not override those CPU tensor placements. Both runs used lazy SSD-backed PLE.
To reserve host memory for Q4 experts, the prompt-cache cap changed from 8,192 to 1,024 MiB, and context checkpoints from 32 to 8. These choices were frozen **before** scoring. They affect cache/timing behavior, so this is a practical configuration comparison, **not a precision-only controlled experiment**.

## Task-by-task audit

| Task | Q4 verifier | Q4 clean finish | Outcome | Agent seconds |
|---|---|---|---|---:|
| beer-song | False | False | timeout | 180.01 |
| bottle-song | True | True | clean_pass | 176.14 |
| bowling | False | False | timeout | 180.06 |
| dot-dsl | False | False | timeout | 180.04 |
| pig-latin | False | False | timeout | 180.09 |
| react | False | False | timeout | 180.02 |
| robot-name | True | True | clean_pass | 100.06 |
| transpose | False | False | timeout | 180.08 |
| variable-length-quantity | False | False | timeout | 180.05 |
| zipper | False | False | timeout | 180.06 |

Q4 completed bottle-song and robot-name cleanly; the other eight tasks reached the 180-second limit. In the IQ2 run, robot-name finished cleanly, Pig Latin saved code passed despite a later context overflow, and Zipper saved code passed after a timeout. Saved-code verifier passes and clean completed runs must therefore be reported separately.

## Timing methodology
The coding median uses 66 successful API responses with more than 20 generated tokens; the range was 35.17–47.62 tokens/s. It includes hidden reasoning, but excludes prefill, tool execution and container work. It is not end-to-end task speed.
HTTP counts were {200: 66, 502: 1, 503: 1}. One proxy request timed out after 125 seconds (502); one outstanding request returned 'server is shutting down' (503) during final owned-server shutdown. Both remain in the evidence and task outcomes; neither enters the successful-response speed median.

### Thinking-off latency probes

| Probe | Passed | First text (s) | First tool event (s) | Generated tokens | Decode tok/s |
|---|---|---:|---:|---:|---:|
| arithmetic-repeat-0 | True | 2.223 | None | 8 | 26.77 |
| arithmetic-repeat-1 | True | 0.075 | None | 8 | 46.75 |
| arithmetic-repeat-2 | True | 0.074 | None | 8 | 45.98 |
| spanish-instruction | True | 0.505 | None | 5 | 25.11 |
| tool-call | True | None | 1.81 | 26 | 44.49 |
| explanation-throughput | True | 0.635 | None | 138 | 45.74 |

The repeated arithmetic prompt reused 46 cached tokens. Its first-text timing is not general uncached latency or OS-cold startup.
A separate 7,648-input-token probe returned 'READY' in 18.859s; new-token prefill was 405.99 tokens/s. IQ2 took 4.356s on the same probe. This is retrieval/paging instrumentation, not a long-context quality benchmark.

## RAM, storage and paging
During coding, process storage reads rose by 5,806,886,912 bytes (5.41 GiB). Reads cannot be assigned solely to PLE: CPU-expert mmap pages and other mappings may contribute. This run is **not zero-SSD-I/O**.
Peak sampled model VmSwap was 205.57 MiB. Machine-wide paging changed by {'pswpin': 284040, 'pswpout': 20115}; background activity prevents model-only attribution. RSS and global MemAvailable are different measures because file-backed resident pages may be reclaimable.

## Reproduction and cleanup
The step-by-step runbook was written and delivered before Q4 preparation. Q4 reused the identical PLE by symlink and the existing runtime; only its 23.66 GB backbone needed downloading. Preparation used checkpointed CDN ranges, one Hub resolution per file and Retry-After backoff. Whole-file SHA256 verification—not apparent sparse-file size—gated model loading.
Exact model/runtime metadata, agent settings, task/source hashes and server arguments are in configs. Retain the reduced Q4 host caches on reruns: its peak server RSS approached 22 GiB even with these limits. The older forced-resident PLE attempt hit the shared execution memory guard before scoring; that separate infrastructure failure remains retained.
Owned servers were stopped and reaped, ports 18081/18082 closed, GPU memory returned to 2 MiB, and the already-inactive voice service stayed inactive. The runner saw a not-yet-reaped PID in an early cleanup snapshot; final process/port/GPU checks supersede it. Weights and full raw evidence are retained locally. The report, summary, CSVs and reproducibility metadata are exported for GitHub without weights, credentials or private machine paths.
