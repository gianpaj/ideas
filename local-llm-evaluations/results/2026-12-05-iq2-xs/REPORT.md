# Qwen4 IQ2_XS local evaluation — 2026-12-05

## Verdict
The model runs at usable text-generation speed on the RTX4060Ti16GB when PLE is SSD-mapped. This is not a demonstrated reliable autonomous coding setup: 3/10 saved-code verifier passes, only1/10 clean completed pass. No larger-quant or runtime-default change was made.

## Exact configuration
- Unsloth Qwen4-35B-A3B UD-IQ2_XS, pinned85a51187d937d87d799be9a10fa30732ee31432c. Both shards SHA256-verified; see configs/models.json and notes/verified-*.json.
- llama.cpp b13019 CUDA12.8 prebuilt; release digests verified. Exact runtime and server argv retained.
- Text-only,32768context,one slot, GPUoffload42/42layers, PLECPUoverride with mmap/lazy ON. KVq8_0K/q4_0V,flashattention on,MTPoff.
- Coding reasoning high;temperature1,top_p.95,seed42. Prompts/scaffold/tasks/budgets unchanged from frozen baseline. Effort high replaces prior medium;32768 replaces131072 in the later historical comparison.

## Coding outcomes
Aider Polyglot Python-10 seed42 under Harbor0.25.0 /mini-SWE-agent2.4.6; one attempt per task, sequential,180s and12steps,8192generatedtokens/reply,120srequest limit. Not official Aider or Terminal-Bench.

|Task|Verifier pass|Clean pass|Exit/result|Agent seconds|
|---|---|---|---|---:|
|beer-song|False|False|verifier_failure|61.65|
|bottle-song|False|False|verifier_failure|96.94|
|bowling|False|False|timeout|180.00|
|dot-dsl|False|False|verifier_failure|167.64|
|pig-latin|True|False|context_limit|161.81|
|react|False|False|timeout|180.00|
|robot-name|True|True|clean_pass|16.24|
|transpose|False|False|timeout|180.00|
|variable-length-quantity|False|False|verifier_failure|24.61|
|zipper|True|False|timeout|180.02|

Pig Latin saved code passed tests, but its agent later exceeded32768context (request32805tokens). Zipper saved code passed after a180s timeout. Robot-name alone passed and submitted cleanly (~16.24s). Four other tasks submitted but failed their verifier. All ten trajectories mention .oracle artifacts; inherited scaffold distractions and coarse sample size limit interpretation. No scored failure was rerun or given more time.

## Speed and resource measurements
- Coding decode median 51.06tok/s across91successful API responses with>20generatedtokens; range45.67–69.94. Includes reasoning, excludes prefill/tools/container setup. HTTP counts {200: 92, 400: 1}.
- Peak sampled GPU12354MiB (12.06GiB); peak server RSS12.42GiB. Minimum system MemAvailable14.54GiB. Sampled model VmSwap maximum0KiB.
- Thinking-off explanation probe:147generatedtokens at71.74tok/s, first visible text0.173s. Native get_weather(Madrid) tool-call check passed; first tool event0.357s. Arithmetic JSON and exact Spanish instruction checks passed.
- Arithmetic first request first text0.346s; repeated prompt first text0.058s twice with46cached tokens. Not a general uncached or OS-cold latency measurement.
- Separate longer probe:7648totalinputtokens (7635new), READY answer;4.356s wall,~1771newprompttok/s. Not a long-context quality benchmark.
- Actual process storage read delta during coding: 3,014,545,408bytes (2.81GiB). Lazy PLE avoids forcing its whole table resident, but this run is NOT zero-SSD-I/O. Reads cannot be assigned solely to PLE from process totals.
- Machine-wide paging delta: {'pswpin': 159374, 'pswpout': 10611}; background activity makes this non-model-specific.

## Preserved failed configuration
Forced-resident PLE at8K completed API/latency/7635-new-token probes. During the subsequent32K startup, shared host exec guard killed the controller at23281/22832MiB. No coding tasks started under that configuration. Retained separately: runs/qwen4-iq2xs-8k, runs/qwen4-iq2xs-32k, notes/resident-attempt-outcome.json. It proves an execution-budget failure in that attempt, not that resident mode can never work on this hardware.

## Historical context
Same116tasksourcefiles and all10taskchecksums independently matched historical runs. Prior128K results: InklingSQ10=2/10verifierpasses0clean;Qwen3.8IQ3XXS=3/10verifierpasses0clean;InklingSQ15=0/10. Current=3verifierpasses1clean. Context, reasoning, precision and runtimes differ, so this is not a controlled base-model ranking.

## Delivery and cleanup
Model/runtime retained locally. Owned servers are stopped, ports18081/18082closed, GPU2MiB, and the already-inactive voice service remains inactive. The runner saw a not-yet-reaped server PID in an early cleanup snapshot; outer-controller reap and independent final process/port checks supersede it.
Report/CSV/summary and raw evidence are retained here. Archive excludes weights/runtime and includes requests,responses,verifier outputs,trajectories,resource samples,hashes and failed preflights.
