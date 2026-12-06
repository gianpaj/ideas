# Repeating the local Qwen4 evaluation efficiently

Written before starting the Q4 repeat, at Gian's request, 2026-12-06.
This records the actual IQ2_XS procedure and how to avoid its observed gotchas.

## 1. Recover and freeze the comparison before downloading

Read `REPORT.md`, `summary.json`, `configs/`, `evaluate.py`, `preflight.py`,
`runner.py`, `prepare.py` and `audit.py` in this directory. Keep a separate run
root and phase name for every quantization/placement configuration. Never overwrite
old scores, failed loads or scored trials. Preserve the same prompts/tasks.

Baseline suite: Aider Polyglot Python-10 seed42 under Harbor0.25.0 and
mini-SWE-agent2.4.6, dataset f30b14415dd733c83627204bad0af69a89ceb46f.
Not official Aider or Terminal-Bench. Tasks: beer-song, bottle-song, bowling,
dot-dsl, pig-latin, react, robot-name, transpose, variable-length-quantity, zipper.
One attempt/task, sequential,180s and12steps,8192generatedtokens/reply,120s
request timeout,temp1,top_p.95,seed42. Qwen4 run uses32768context and high
reasoning; older128K/medium runs are historical context, not identical controls.
Freeze all116task-file SHA256 values and compare final task checksums too.

## 2. Admit the workload against both VRAM and host execution limits

```sh
nvidia-smi
free -h
df -h $HOME
ss -ltn | grep -E ':18081|:18082' || true
systemctl --user is-active local-voice-agent.service || true
```

Leave unrelated services alone. Record GPU/process/system memory separately.
Keep model files on NVMe, not the USB backup drive. Check disk requirements for
both shards but reuse an identical PLE by verified SHA instead of downloading it
again. The 16GB GPU is not the only constraint: the shared execution memory guard
killed a forced-resident PLE attempt at23281/22832MiB during32K startup. Do not
raise/bypass that guard. Reduce residency or caches and record a new configuration.

## 3. Pin exact artifacts and reuse the tested runtime

Use `configs/models.json` and `configs/runtime.json`, not mutable `latest`.
The tested runtime is llama.cppb13019 CUDA12.8 with release asset SHA256 checks.
Model release is Unsloth Qwen4-35B-A3B-GGUF revision
85a51187d937d87d799be9a10fa30732ee31432c. Verify exact bytes and LFS SHA256
for BOTH model shards before inference. A complete-looking sparse `.partial`
file can still have holes: never trust apparent size alone.

Run the resumable `prepare.py` in the NEW run directory using one wake-armed
Gateway exec owner; native turn-scoped shells did not reliably survive yielding.
Retain its process identity, completion path, logs, status and chunk ledger.

The first downloader hit Hub429 after roughly3000per-chunk resolve requests.
The working fix resolves a signed CDN URL once per file with HEAD, caches it
briefly, and performs ranges on the CDN; honor Retry-After with backoff.
Do not print/store signed URLs or retry the same Hub resolve for every1MiB.
The ledger records only successfully written ranges. Hash the whole file finally.

## 4. Prove loading and placement before scoring

Inspect this runtime's `--help`; do not assume old flags work. The tested IQ2_XS
command is retained in `start-model.sh` and `runs/.../server-command.json`.
Key settings: loopback18081,one slot,32K,flash on,KVq8_0K/q4_0V,MTPoff,
`--fit off --load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU`.
This is SSD-backed PLE, not forced-resident RAM and not zero disk I/O.

For Q4, the backbone alone exceeds16GB; choose explicit expert/layer CPU offload
from actual tensor sizes. Leave GPU runtime/cache headroom. Verify placement from
loader buffers plus nvidia-smi, not merely `--gpu-layers`. If host cache limits
must change for memory safety, record them as an explicit comparison difference.
Do not silently enable CPU fallback or lower the quant while claiming Q4 results.

Use a controller with startup deadline, low-memory guard, exact child ownership
and finally cleanup. Confirm `/health`, `/props`, `/v1/models`. Capture argv,
version, process maps/smaps/status/io and sampled GPU/RAM during loading too.

## 5. Separate preflight and latency from coding quality

`preflight.py` uses four frozen prompts from the earlier Strata tests: arithmetic
JSON, exact Spanish, native get_weather(Madrid), and a100-word VRAM explanation.
It repeats arithmetic3times and runs a separate~7.6Kinput-token READY probe.
Requests use reasoning off, temp0 and original output limits. Code benchmark
requests instead use high reasoning and original sampling/budgets.

Retain raw SSE events and requests, timing first visible text, reasoning and tool
events separately. Tools are validated, not executed on the host. Require valid
text/native-tool preflight before coding. Repeated arithmetic reuses46cached
tokens: its~58ms first text is not general uncached or OS-cold latency. The
147-token explanation is more useful for short decode than an8-token answer.

## 6. Measure actual host storage and memory behavior

Capture `/proc/PID/{status,smaps_rollup,smaps,io,stat}` before and after probes
and coding; sample GPU and MemAvailable while tasks run. Record process VmSwap
and machine-wide pswpin/pswpout separately. Global paging is not model-only.
The completed IQ2_XS SSD run had2.81GiB process storage reads during coding,
so do not claim warm zero-SSD-I/O or attribute every byte specifically to PLE.
A mapped weight file is not proof of constant disk streaming either.

## 7. Run the fixed scored suite once

Reuse `runner.py` with the new alias and server PID. It puts a proxy ONLY on
Docker's private bridge172.17.0.1:18082, upstream127.0.0.1:18081, and retains
API calls/responses, resource CSV, Harbor configs, trajectories and verifier logs.
Existing dependency locks and dataset checkout are reused, not independently
cloned or reinstalled. Inspect `harbor ... --print-config` output before scoring.

Do not change180s/12steps/8192tokens or retry model failures to improve scores.
If a task exceeds32K, retain it as context failure; resizing context is a new
experiment. Count saved-code verifier passes separately from clean completed
runs. A zero harness exit code means trials finished, not that tasks passed.

## 8. Audit, clean up and deliver

`audit.py` independently checks all10results, reward files, trajectories,
116source hashes and prior task checksums, then generates REPORT.md, summary.json,
task-results.csv and an evidence ZIP excluding weights/runtime/credentials.
Adapt audit paths/identities and numbers for the NEW run; do not copy old report
statistics as if measured again. Compute coding decode from successful API
responses with>20generatedtokens; report its count and inclusion of reasoning.

Stop only owned servers, reap them, then independently verify no18081/18082
listeners, no owned model process, GPU freed and previous service state intact.
A runner's early 'owner still exists' can be a zombie awaiting outer-controller
reap; final process/port/GPU checks supersede it. Verify ZIP with `testzip()`.
Deliver the report, evidence, limitations and whether weights are retained.

## IQ2_XS reference outcome

3/10saved-code verifier passes;1clean pass(robot-name);4timeouts;1context failure;
51.06codingtok/s median across91responses;71.74tok/s for short explanation;
12354MiBpeak GPU;12.42GiBpeak serverRSS;2.81GiBcoding storage reads.
These are reference results, NOT predicted Q4 performance.

## Q4 repeat: additional measured gotchas

UD-Q4_K_M required18CPUexpertlayers and the same lazy PLE, with the exact same
32K/high task budgets. Host prompt cache was reduced8192->1024MiB and context
checkpoints32->8 BEFORE scoring to reserve RAM for CPU experts. These affect
latency/caching: call this a practical configuration comparison, not precision-only.
Loader's '42/42 layers offloaded' did not put all weights onGPU: explicit CPU
expert buffers still totalled8224MiB. Inspect actual buffers, not that one line.
Q4 finished2cleanpasses/10,8timeouts;~39.31codingtok/s median,14.10GiBpeakGPU,
21.94GiBpeakRSS,~205.6MiBVmSwap sampled,5.41GiBactualcodingstorage reads.
No claim of zeroSSDtraffic or swap-free execution is supported. Preserve125s
proxy request timeout and shutdown503 alongside the task timeouts. Do not retry
these scored tasks to improve the result. See the separate Q4 REPORT.md.
