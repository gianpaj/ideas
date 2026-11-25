# MiniMax H3 FL2VA Pruned Q4: reproducible local video benchmark

Date: 2026-11-25. Status: **one successful end-to-end measured render**.

This document is self-contained: another agent can download the exact weights,
build the pinned runtime, reproduce the original prompt and configuration, and
record comparable results without this conversation. The shell commands target
Linux/Bash. They are instructions, not a request to start another render now.

## 1. Goal, scope and baseline result

Generate a seven-second 480p clip locally, including native generated audio, on
an RTX 4060 Ti 16GB, then compare it with hosted MiniMax H3 and future local
models/quantizations. No paid API or cloud inference was used for this render.

| Item | Observed baseline |
| --- | --- |
| Denoiser | `minimax_h3_fl2va_pruned-Q4_K.gguf` |
| Text encoder | `qwen3vl_32b_minimax_h3-Q4_K_M.gguf` |
| Output | H.264/AAC MP4; 864×480, 24fps, stereo 32kHz audio |
| Duration | Exactly 7.000s / 168 delivered video frames |
| Generated frames | 175 (~7.292s); trimmed to 7s on export |
| Sampling | Euler, discrete scheduler; 20 steps; CFG 1.0; CPU RNG; seed 42 |
| Total measured render + export | **908.03s = 15m08.03s** |
| Sampling alone | **800.75s = 13m20.75s** |
| Text-conditioning graph | 21.810s; excludes initial weight loading |
| Video VAE graph executions | 10 tiled graph executions, summed **74.36s**; not a full stage wall-clock measurement |
| Audio VAE decode | 3.05s from runtime log |
| Other time | ~8.06s residual; loading, orchestration, export, etc.; not independently timed |
| Peak sampled GPU memory | **15,366 MiB ≈ 15.01 GiB**, sampled every 2s; instantaneous spikes may be missed |
| Maximum process RSS | **16,596,712 KiB ≈ 15.83 GiB**, GNU time; not whole-system RAM or a simultaneous aggregate of all processes |
| Final file size | 1,194,050 bytes |
| Validation | Exit 0; ffprobe dimensions/FPS/duration/audio checked; full ffmpeg decode-to-null passed; a frame inspected; audio present/non-silent |

Important: this proves operation on **16GB GPU VRAM plus ~29GiB system RAM**,
not a comfortable 16GB total-system-RAM configuration. Process RSS alone was
~15.8GiB; OS and other applications need additional memory. Parameters were
streamed from NVMe; this is not an entirely GPU-resident model.

The result has NOT been scored against the user's fal.ai reference video. We
have not verified exact dialogue transcription, lip sync or perceptual parity.
A technical decode pass is not a quality evaluation.

## 2. Hardware/software actually used

| Component | Baseline |
| --- | --- |
| GPU | NVIDIA GeForce RTX 4060 Ti; nvidia-smi total 16,380 MiB; runtime initially reported ~15,946 MiB free |
| Architecture | Ada, compute capability 8.9; build target SM89 |
| NVIDIA driver | 595.91.07 |
| CPU | AMD Ryzen 5 7600X, 6 cores / 12 threads |
| System RAM | ~29GiB reported by `free -h` |
| Swap | 8GiB configured; pre-existing usage ~4.1GiB, later ~6GiB; do not interpret this as zero paging merely because GNU time says `Swaps: 0` |
| Disk | KIOXIA EXCERIA PLUS G3 NVMe SSD; filesystem had ~179GiB available before installation |
| OS/kernel | Ubuntu 26.04 LTS; Linux 7.0.0-38-generic; x86_64 |
| CUDA toolkit | 12.4.131, `/usr/bin/nvcc`; CUDA host compiler GNU 13.4.0 |
| C/C++ compiler | GCC/G++ 15.2.0 |
| CMake | 4.2.3 |
| Git | 2.53.0 |
| Python | 3.14.4; downloader/measurement use standard library only |
| curl | 8.18.0 |
| ffmpeg | 8.0.1-3ubuntu2, with libx264/AAC |
| Runtime | `leejet/stable-diffusion.cpp`, commit `79dc7ca9074d79419a46380cdb95a4524db9b74c` |
| Runtime version string | `master-1127-79dc7ca` |

These versions are the observed environment, not a claim that every exact
version is universally required. For timing comparisons, record any difference.
Do not replace the machine's driver or system compiler just to match this guide
without checking the intended machine's existing toolchain.

Original working directory: `/home/gianpaj/.local/share/minimax-h3` (~35GiB after
build and downloads). The four weight files total ~33.02GiB. Reserve at least
45–50GiB free for this selected stack, build intermediates and outputs; do NOT
snapshot-download the complete upstream model repositories.

### One-time setup timings (approximate artifact windows)

- Model manifest written 07:14:48.788 UTC; download log last updated 07:20:36.527:
  **~5m48s** for four sequential downloads and SHA-256 checks. Large downloads
  generally reported ~100–110MiB/s. This is an approximate filesystem window,
  not separately instrumented download-only time.
- Build log created 07:15:17.563; last updated 07:28:25.212: **~13m08s** elapsed
  build/retry window, including the final-link failure and fix below.
- Setup request 07:13:30 to ready report 07:29:18: **~15m48s overall**;
  downloads and compilation overlapped. Do not add their times together.
- Actual measured render: 07:34:11.359 to 07:49:19.611 UTC. GNU time measured
  908.03s; the outer Python timestamps also include a small monitoring overhead.

## 3. Existing installation and artifacts

On the original machine, reuse the installation; do not redownload/rebuild by
accident. Commands below create new files and should never overwrite baseline
outputs or an existing checkout with unrelated changes.

```bash
export H3_ROOT=/home/gianpaj/.local/share/minimax-h3
export H3_BASELINE="$H3_ROOT/runs/2026-11-25-office-q4"
```

- `models/manifest.json`: exact file revisions, sizes and SHA-256.
- `runtime-revision.txt`: full runtime commit.
- `run-480p.sh`: existing convenience launcher; accepts prompt file and optional
  output filename; `H3_STEPS`/`H3_SEED` overrides. Baseline used 20/42.
- `startup-check.dgl`: load-only check; contains absolute paths on this machine.
- `logs/{download,configure,build,startup-check}.log`: installation evidence.
- Baseline directory: `prompt.txt`, `settings.json`, `gpu.csv`, `time.txt`,
  `office-q4-480p.log`, `office-q4-480p.source.avi`, `office-q4-480p.mp4`,
  `frame-2s.png`.
- Telegram-delivered copy:
  `/home/gianpaj/.openclaw/workspace/media/outbound/minimax-h3/office-h3-q4-7s-480p.mp4`.

The commands in sections 4–8 also work on a fresh installation. Use your own
`H3_ROOT` if needed; only reuse files whose hashes match.

## 4. Obtain the pinned runtime

Prerequisites already existed here: Git, curl, Python3, CMake, Make, C/C++,
CUDA toolkit + working NVIDIA driver, GNU time (`/usr/bin/time`), ffmpeg/ffprobe.
No new OS packages, driver changes, Python environments or OpenClaw configuration
changes were needed. All generation ran from a CLI, with no HTTP service or port.

For a fresh directory (skip the Git initialization if the checkout already exists):

```bash
export H3_ROOT="${H3_ROOT:-$HOME/.local/share/minimax-h3}"
mkdir -p "$H3_ROOT"/{models,logs,runs,outputs}
cd "$H3_ROOT"
git init stable-diffusion.cpp
git -C stable-diffusion.cpp remote add origin https://github.com/leejet/stable-diffusion.cpp.git
git -C stable-diffusion.cpp fetch --depth 1 origin 79dc7ca9074d79419a46380cdb95a4524db9b74c
git -C stable-diffusion.cpp checkout --detach FETCH_HEAD
git -C stable-diffusion.cpp submodule update --init --recursive --depth 1
git -C stable-diffusion.cpp rev-parse HEAD > runtime-revision.txt
git -C stable-diffusion.cpp submodule status
```

The original initial clone used `--depth 1 --recurse-submodules
--shallow-submodules`; the fetch-by-SHA above prevents a later `master` from
silently changing the experiment. Expected submodules:

```text
d9fd4e6a938b74ad97c7e464a8e689474b70c533 examples/server/frontend (heads/master)
 eeda9ec48fc84a3df0bb9dcc19ae9053075a2539 ggml (eeda9ec)
 ad7b2f5e84fcfa124cb02b91d5bd26d238c0459e thirdparty/cutlass (ad7b2f5)
 5bf12267eea773a32fcf4949de52b0add158a8d5 thirdparty/libwebm (5bf1226)
 0c9546f7efc61eac7f79ae115c3f99c91c21c443 thirdparty/libwebp (0c9546f)
```

## 5. Download only the four exact model files

The downloadable filename is **`...-Q4_K.gguf`**, not an invented
`...-Q4_K_M.gguf` denoiser name. The text encoder filename does use Q4_K_M.
The source paths and SHA-256 below were fetched from Hugging Face LFS metadata
and verified against every downloaded file.

Save this complete manifest as `$H3_ROOT/models/manifest.json`:

```json
[
  {
    "repo": "unsloth/MiniMax-H3-GGUF",
    "revision": "babc040eff0084465460ead58fdb8ec44296f8dd",
    "source": "minimax_h3_fl2va_pruned-Q4_K.gguf",
    "file": "minimax_h3_fl2va_pruned-Q4_K.gguf",
    "size": 11420663904,
    "sha256": "dd948e08ad0ba3c71bd42f368e283dd82e790f5122a63b276e22a3e0283d0c10"
  },
  {
    "repo": "unsloth/MiniMax-H3-GGUF",
    "revision": "babc040eff0084465460ead58fdb8ec44296f8dd",
    "source": "qwen3vl_32b_minimax_h3-Q4_K_M.gguf",
    "file": "qwen3vl_32b_minimax_h3-Q4_K_M.gguf",
    "size": 18218065024,
    "sha256": "11e6efe70a57ce7f4838c47bdbd1a1c4b8ce10e2b7747f1b065990b70f4b05fc"
  },
  {
    "repo": "Comfy-Org/MiniMax-H3",
    "revision": "4b53a35191437de05370da548e59aeabe2a5a09a",
    "source": "vae/minimax_h3_video_vae_fp16.safetensors",
    "file": "minimax_h3_video_vae_fp16.safetensors",
    "size": 5207808496,
    "sha256": "7c1f131492e7eddacaac9069a61b81bdd39de5cc96561e677c5eab1cdce5e522"
  },
  {
    "repo": "Comfy-Org/MiniMax-H3",
    "revision": "4b53a35191437de05370da548e59aeabe2a5a09a",
    "source": "vae/minimax_h3_audio_vae_fp32.safetensors",
    "file": "minimax_h3_audio_vae_fp32.safetensors",
    "size": 605254808,
    "sha256": "8e505d95dd1561d47abd43d4238fd40d9bb1ae9e147ed0a4cba778d76ae4db48"
  }
]
```

Then run this from `$H3_ROOT`. It uses pinned revisions, resume files, size checks
and SHA-256 checks, without Python packages or credentials. It intentionally
DOES NOT refresh the manifest from `main`. The original ad-hoc `download.py`
resolved current revisions on first use; this frozen manifest is preferable for
future reproducibility.

```bash
cd "$H3_ROOT"
python3 -u - <<'PY_DOWNLOAD'
import hashlib, json, subprocess
from pathlib import Path
root = Path.cwd()
manifest = json.loads((root / 'models/manifest.json').read_text())
for item in manifest:
    dest = root / 'models' / item['file']
    partial = dest.with_suffix(dest.suffix + '.partial')
    if not dest.exists():
        url = ('https://huggingface.co/' + item['repo'] + '/resolve/' +
               item['revision'] + '/' + item['source'])
        subprocess.run(['curl', '-fL', '--retry', '5', '--retry-delay', '3',
                        '-C', '-', '-o', str(partial), url], check=True)
    candidate = dest if dest.exists() else partial
    digest = hashlib.sha256()
    with candidate.open('rb') as f:
        for chunk in iter(lambda: f.read(8 * 1024 * 1024), b''):
            digest.update(chunk)
    if candidate.stat().st_size != item['size'] or digest.hexdigest() != item['sha256']:
        raise RuntimeError('Size/SHA-256 mismatch: ' + item['file'])
    if candidate == partial:
        partial.rename(dest)
    print('Verified', item['file'], flush=True)
PY_DOWNLOAD
```

Also retain the derivative's `LICENSE`/`NOTICE`; do not infer that open weights
mean unrestricted commercial use:

```bash
curl -fL -o "$H3_ROOT/models/LICENSE" https://huggingface.co/unsloth/MiniMax-H3-GGUF/resolve/babc040eff0084465460ead58fdb8ec44296f8dd/LICENSE
curl -fL -o "$H3_ROOT/models/NOTICE" https://huggingface.co/unsloth/MiniMax-H3-GGUF/resolve/babc040eff0084465460ead58fdb8ec44296f8dd/NOTICE
```

## 6. Build with CUDA and handle the observed linker mismatch

Original successful effective configuration:

```bash
cd "$H3_ROOT"
cmake -S stable-diffusion.cpp -B stable-diffusion.cpp/build \
  -DSD_CUDA=ON \
  -DCMAKE_CUDA_ARCHITECTURES=89 \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_EXE_LINKER_FLAGS=-L/usr/lib/gcc/x86_64-linux-gnu/15 \
  > logs/configure.log 2>&1
cmake --build stable-diffusion.cpp/build --target sd-cli -j 3 \
  > logs/build.log 2>&1
```

`89` is specific to this Ada GPU. Use the intended GPU's architecture on another
machine and record the change. Building only target `sd-cli` avoids building a
server. An attempted `-DSD_BUILD_SERVER=OFF` was unused by this revision and is
not needed; it was not a working way to disable the server target.

**Actual failure and fix:** source compilation succeeded, but final link failed
with undefined `__cxa_call_terminate`. C++ objects were compiled by GCC15 while
CUDA12.4 added `/usr/lib/gcc/x86_64-linux-gnu/13` early in the link search path.
Adding GCC15's library directory FIRST via `CMAKE_EXE_LINKER_FLAGS` fixed it;
reconfiguring/relinking reused compiled objects. No source patch or system-wide
compiler/library setting was changed.

On another machine, inspect `g++ --version`, `g++ -print-file-name=libstdc++.so`,
CMake's configured C++ compiler and `build/examples/cli/CMakeFiles/sd-cli.dir/link.txt`
before using that machine-specific `-L` path. A toolchain with consistent
compiler/library versions may not need this workaround.

## 7. Verify startup without generating a video

```bash
export H3_BIN="$H3_ROOT/stable-diffusion.cpp/build/bin/sd-cli"
"$H3_BIN" --version
"$H3_BIN" --list-devices
python3 - <<'PY_STARTUP'
import os
from pathlib import Path
root = Path(os.environ['H3_ROOT'])
components = [
 ('dit', 'load_dit', 'minimax_h3_fl2va_pruned-Q4_K.gguf', 'cuda0'),
 ('text', 'load_text_encoder', 'qwen3vl_32b_minimax_h3-Q4_K_M.gguf', 'cpu'),
 ('vae', 'load_vae', 'minimax_h3_video_vae_fp16.safetensors', 'cuda0'),
 ('audio', 'load_audio_vae', 'minimax_h3_audio_vae_fp32.safetensors', 'cuda0')]
lines = ['fn main() {']
for variable, loader, name, backend in components:
    path = (root / 'models' / name).as_posix()
    lines.append(f'    {variable} = {loader}("{path}", family = "minimax_h3", backend = "{backend}", params_backend = "disk")')
lines.extend(['    return {ready = true}', '}'])
(root / 'startup-check.dgl').write_text('\n'.join(lines) + '\n')
PY_STARTUP
"$H3_BIN" -M dgl --script "$H3_ROOT/startup-check.dgl" --check
"$H3_BIN" -M dgl --script "$H3_ROOT/startup-check.dgl" \
  > "$H3_ROOT/logs/startup-check.log" 2>&1
```

Expected: GPU discovery lists RTX4060Ti / SM8.9; DGL syntax check passes; actual
load-only execution initializes all four resource families and exits0. Loading
is lazy/disk-backed: this is NOT an inference or peak-VRAM test. The completed
render below is the end-to-end evidence.

## 8. Reproduce the measured baseline

### 8.1 Preserve the exact prompt

Use a NEW run directory. The original is immutable baseline evidence; do not
replace its video, settings or telemetry when testing a variant.

```bash
export H3_RUN="$H3_ROOT/runs/$(date -u +%Y%m%dT%H%M%SZ)-office-q4-repro"
mkdir -p "$H3_RUN"
cat > "$H3_RUN/prompt.txt" <<'PROMPT'
integrated_multimodal_description: [Shot 1] Live-action, cinematic, handheld medium close-up documentary shot of Michael Scott from the US TV show The Office, played by Steve Carell as seen in the show, sitting in the Dunder Mifflin Scranton conference room under harsh fluorescent ceiling lights. Vertical blinds, a leftover paper stack, and the familiar cheap conference table sit behind him. The documentary camera holds on his face with a small amplitude, slow handheld drift. Looking into the lens, Michael Scott, a mid-40s regional manager with receding hair, a slightly too-formal white dress shirt and loosened dark tie, speaking in a deadpan, overconfident mid-American tenor (S1) says <d>[English] We've pivoted Dunder Mifflin to AI consulting.</d> After a short pause he flicks a knowing glance straight into the camera, then (S1) <d>[English] I trained the AI. On me.</d>
overall_soundscape: A low fluorescent hum and distant open-plan office murmur fill the Dunder Mifflin conference room. His dry close-miked speaking voice is accompanied by a faint chair creak and a soft rustle of paper on the table.
non_diegetic_music: N/A
PROMPT
```

The original UTF-8 prompt file, including its final newline, has SHA-256:
`c21e4358bb65a3a77cd652cb3936c06898ad1ffeb5b7a98fd50dabf2b6f2cd1a`.
No prompt expansion, rewrite, truncation or external image/audio reference was
used. The CLI receives the file contents with a normal final-newline strip from
shell command substitution; interior text/newlines remain unchanged.

### 8.2 Generate and measure

This is the expanded equivalent of the original launcher, with the same model,
memory policy and generation options. `--diffusion-fa` is deprecated at the pinned
revision but still works; keep it for this exact baseline. A migration to
`--flash-attn off,diffusion=on` should be recorded as a runtime/config change.

```bash
export H3_BIN="$H3_ROOT/stable-diffusion.cpp/build/bin/sd-cli"
cat > "$H3_RUN/generate.sh" <<'GENERATION'
#!/usr/bin/env bash
set -euo pipefail
: "${H3_ROOT:?}" "${H3_RUN:?}" "${H3_BIN:?}"
if [[ -e "$H3_RUN/output.mp4" || -e "$H3_RUN/output.source.avi" ]]; then
  echo 'Refusing to overwrite a previous output; choose a new run directory.' >&2
  exit 2
fi
PROMPT_TEXT=$(cat -- "$H3_RUN/prompt.txt")
"$H3_BIN" \
  --mode vid_gen \
  --diffusion-model "$H3_ROOT/models/minimax_h3_fl2va_pruned-Q4_K.gguf" \
  --llm "$H3_ROOT/models/qwen3vl_32b_minimax_h3-Q4_K_M.gguf" \
  --vae "$H3_ROOT/models/minimax_h3_video_vae_fp16.safetensors" \
  --audio-vae "$H3_ROOT/models/minimax_h3_audio_vae_fp32.safetensors" \
  --backend te=cpu --params-backend disk --max-vram 14 \
  --diffusion-fa --vae-tiling --temporal-tiling \
  --width 864 --height 480 --fps 24 --video-frames 175 \
  --steps 20 --cfg-scale 1.0 --rng cpu --seed 42 \
  --prompt "$PROMPT_TEXT" --output "$H3_RUN/output.source.avi" \
  2>&1 | tee "$H3_RUN/generation.log"
ffmpeg -hide_banner -nostdin -n -i "$H3_RUN/output.source.avi" \
  -t 7 -map 0:v:0 -map '0:a:0?' \
  -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p \
  -c:a aac -b:a 160k -movflags +faststart "$H3_RUN/output.mp4"
ffprobe -v error \
  -show_entries format=duration:stream=codec_name,width,height,r_frame_rate \
  -of json "$H3_RUN/output.mp4" > "$H3_RUN/ffprobe.json"
GENERATION
chmod +x "$H3_RUN/generate.sh"

python3 -u - <<'PY_MEASURE'
import csv, datetime, json, os, re, shutil, subprocess
from pathlib import Path
root, run = Path(os.environ['H3_ROOT']), Path(os.environ['H3_RUN'])
shutil.copy2(root/'models/manifest.json', run/'model-manifest.json')
shutil.copy2(root/'runtime-revision.txt', run/'runtime-revision.txt')
settings = {
    'start_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'runtime_commit': (root/'runtime-revision.txt').read_text().strip(),
    'model': 'minimax_h3_fl2va_pruned-Q4_K.gguf',
    'text_encoder': 'qwen3vl_32b_minimax_h3-Q4_K_M.gguf',
    'width': 864, 'height': 480, 'fps': 24, 'generated_frames': 175,
    'delivered_seconds': 7, 'steps': 20, 'cfg': 1.0, 'seed': 42,
    'sampler': 'euler', 'scheduler': 'discrete', 'rng': 'cpu',
    'params_backend': 'disk', 'backend': 'te=cpu; others=CUDA',
    'max_managed_vram_gib': 14, 'vae_tiling': True, 'temporal_tiling': True,
}
(run/'settings.json').write_text(json.dumps(settings, indent=2)+'\n')
with (run/'gpu.csv').open('w') as gpu:
    monitor = subprocess.Popen([
        'nvidia-smi', '--query-gpu=timestamp,memory.used,utilization.gpu,power.draw',
        '--format=csv', '-l', '2'], stdout=gpu, stderr=subprocess.STDOUT)
    try:
        result = subprocess.run(['/usr/bin/time', '-v', '-o', str(run/'time.txt'),
                                 'bash', str(run/'generate.sh')])
        settings['exit_code'] = result.returncode
    finally:
        monitor.terminate()
        monitor.wait()
        settings['end_utc'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
        (run/'settings.json').write_text(json.dumps(settings, indent=2)+'\n')
rows = list(csv.DictReader((run/'gpu.csv').open()))
if rows:
    settings['peak_sampled_gpu_mib'] = max(
        float(row[' memory.used [MiB]'].split()[0]) for row in rows)
time_text = (run/'time.txt').read_text()
match = re.search(r'Maximum resident set size \(kbytes\): (\d+)', time_text)
if match:
    settings['maximum_rss_kib'] = int(match.group(1))
(run/'settings.json').write_text(json.dumps(settings, indent=2)+'\n')
raise SystemExit(result.returncode)
PY_MEASURE
```

`--params-backend disk` streams source weights instead of keeping them all
resident in RAM. `--backend te=cpu` keeps the 17GiB text encoder computation off
the 16GB GPU. The denoiser/video/audio decoders use CUDA. `--max-vram 14` is a
managed allocation budget, NOT an absolute cap on nvidia-smi's total memory;
driver/context allocations and other overhead are outside it. Actual measured
usage reached ~15.0GiB. Do not add `--eager-load` or silently change memory policy.

Spatial/temporal VAE tiling reduces peak memory but may affect boundary detail.
The default tile sizes/overlap and sampler defaults are tied to the PINNED
runtime. For reproducibility, pin the runtime instead of assuming another
version's defaults match.

**Why175frames?** At this revision H3's alignment is `5 + 17*n`. Requesting168
frames rounds upward to175 anyway. Generate175, then trim to168 frames /7s at
24fps. Preserve the ~7.292s source AVI: the final seven-second export discards
about0.292s of generated content and audio.

### 8.3 Validate and archive

```bash
ffprobe -v error -count_frames \
  -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate,nb_read_frames,sample_rate,channels \
  -of json "$H3_RUN/output.mp4"
ffmpeg -hide_banner -v error -i "$H3_RUN/output.mp4" -f null -
ffmpeg -hide_banner -v error -ss 2 -i "$H3_RUN/output.mp4" \
  -frames:v 1 "$H3_RUN/frame-2s.png"
sha256sum "$H3_RUN/prompt.txt" "$H3_RUN/output.source.avi" "$H3_RUN/output.mp4" \
  > "$H3_RUN/artifact-sha256.txt"
```

Original artifact hashes (reference identifiers, NOT a promise of bit-identical
re-generation across hardware/builds/codec versions):

| Artifact | SHA-256 |
| --- | --- |
| Prompt | `c21e4358bb65a3a77cd652cb3936c06898ad1ffeb5b7a98fd50dabf2b6f2cd1a` |
| Source AVI | `c555676d9eed6000d54f004ea078e8bba9e363bf787a83b9b3d3edc31d757476` |
| Export MP4 | `ffefbd0898e142989f29ceb1731326c3ae3c8f582619e46766223b83b8665191` |

The original observed settings record:

```json
{
  "start_utc": "2026-11-25T07:34:11.358803+00:00",
  "model": "minimax_h3_fl2va_pruned-Q4_K.gguf",
  "text_encoder": "qwen3vl_32b_minimax_h3-Q4_K_M.gguf",
  "width": 864,
  "height": 480,
  "fps": 24,
  "generated_frames": 175,
  "delivered_seconds": 7,
  "steps": 20,
  "seed": 42,
  "cfg": 1.0,
  "runtime_commit": "79dc7ca9074d79419a46380cdb95a4524db9b74c",
  "backend": "te=cpu; diffusion/VAE=CUDA",
  "params_backend": "disk",
  "max_managed_vram_gib": 14,
  "vae_tiling": true,
  "temporal_tiling": true,
  "prompt_unchanged": true,
  "exit_code": 0,
  "end_utc": "2026-11-25T07:49:19.611453+00:00",
  "peak_sampled_gpu_mib": 15366.0,
  "maximum_rss_kib": 16596712,
  "file_bytes": 1194050
}
```

## 9. Compare future runs without confounding everything

### A. Quantization-only comparison

Hold constant: same parent checkpoint/pruning, same runtime commit/submodules,
text encoder and its quantization, VAEs, prompt bytes, seed/RNG, steps, sampler,
scheduler, CFG, frame count/FPS, resolution, tiling, export settings and reference
inputs. Change ONLY the denoiser quant file; record its exact repo/revision/hash.
Changing from pruned to full architecture is NOT a quantization-only experiment.
If another quant cannot fit without a new memory/tiling policy, record that as a
separate configuration change. Quantization may change the numerical trajectory
and composition even with the same seed.

### B. Model/pipeline comparison

For a different model or hosted API, use the same requested prompt, duration,
resolution/aspect and scenario, but use that model's supported/recommended
settings. Record unavoidable differences instead of forcing H3-specific tags,
CFG or step counts onto another architecture. Keep both the original scenario
prompt and any model-specific translated prompt. A seed42 on unrelated models
is NOT the same initial latent noise or a matched shot.

For fal.ai, obtain the exact endpoint/model version, request JSON, seed if
exposed, requested and actual duration/resolution/FPS, prompt enhancement,
references, output and request ID. Do not make another paid API request without
an authorized budget. The hosted result may differ in checkpoint, pruning,
precision, sampling, text encoder, resolution, upscaling and decoding. Do not
attribute every visible difference to Q4.

### C. Score visual AND audio quality

Keep the original files; send comparison videos as documents/files where
possible, so chat-platform recompression does not become a hidden variable.
Use source/native frames for model-quality inspection and the same MP4 export
for playback comparisons. Upscaling cannot restore missing native detail.

For this Office scenario, score each 0–5 with notes and timestamps:

- Prompt adherence: single documentary shot, conference-room setting, white
  shirt/dark tie, fluorescent lighting, direct address and requested camera drift.
- Face/anatomy stability: eyes, mouth, teeth, hands where visible; no sudden morphs.
- Motion/coherence: no flicker, unwanted cuts, frozen movement or inconsistent objects.
- Detail/texture: skin, shirt, blinds and edges; distinguish 480p softness from artifacts.
- Speech accuracy: transcribe and compare BOTH requested lines, including omissions.
- Audio intelligibility/prosody: deadpan delivery, pauses, no unwanted music or noise.
- Lip sync: timing of mouth motion against the speech, especially the last line.
- Duration/ending: whether trimming cuts words or movement; inspect source AVI too.

Initial scoring rubric: 0=failed/unusable, 1=major failures, 2=usable only with
substantial repair, 3=acceptable with visible issues, 4=good/minor issues,
5=excellent for this scenario. Preserve category scores rather than hiding
speech failure inside a single average. Blind/shuffle A/B labels where practical.

Start with seed42 to reproduce the baseline; for stronger conclusions use a
small fixed set such as42,123,2026 for EACH local variant. Report all outputs,
failures and any cherry-picking. Multiple seeds reduce dependence on one lucky
sample; this is not a statistically powered benchmark or a universal ranking.

Record setup/download time separately from per-render time. Report fresh-process
runs and warm/cache behavior separately; the baseline is a fresh CLI process,
but OS file caches were NOT explicitly cleared. Never clear global OS caches on
a shared server just to benchmark without authorization. Keep competing GPU
workloads off the benchmark when possible and record any interference.

Suggested per-run summary columns:

```csv
run_id,model,parent_checkpoint,quant,runtime_commit,seed,steps,sampler,scheduler,cfg,width,height,generated_frames,delivered_seconds,total_s,sampling_s,peak_gpu_mib,max_process_rss_kib,prompt_sha256,output_sha256,exit_code,prompt_score,visual_score,motion_score,speech_score,lipsync_score,notes
baseline-office-q4,MiniMax-H3-FL2VA-pruned,MiniMax-H3-FL2VA-pruned,Q4_K,79dc7ca9074d79419a46380cdb95a4524db9b74c,42,20,euler,discrete,1.0,864,480,175,7,908.03,800.75,15366,16596712,c21e4358bb65a3a77cd652cb3936c06898ad1ffeb5b7a98fd50dabf2b6f2cd1a,ffefbd0898e142989f29ceb1731326c3ae3c8f582619e46766223b83b8665191,0,,,,,,not perceptually scored
```

## 10. Faster previews (separate experiment, not this baseline)

The existing local launcher supports:

```bash
H3_STEPS=8 "$H3_ROOT/run-480p.sh" /path/to/prompt.txt /path/to/new-preview.mp4
```

At the measured ~40s/step, 8-step sampling estimates ~5m20s, plus loading,
conditioning, decoding and export; this estimate has NOT been benchmarked.
Fewer steps can reduce detail, motion and dialogue quality. Do not present this
as a full20-step quality comparison. A Turbo/step-distilled adapter may improve
few-step quality but was NOT installed/tested and is a separate model variant.

A shorter preview is another option. The current launcher is fixed at7s; changing
duration needs editing a COPY of the generation configuration and its export
trim, not merely trimming an already-rendered seven-second video. For example,
H3 can align a ~3s preview to73frames and export exactly3s. It cannot test whether
the full seven-second dialogue fits. Lower resolution is also faster but changes
the quality experiment; preserve the480p baseline.

## 11. Source references

These are supporting docs; pinned commits/hashes above determine this run.

- [Runtime at exact commit](https://github.com/leejet/stable-diffusion.cpp/tree/79dc7ca9074d79419a46380cdb95a4524db9b74c)
- [Runtime H3 guide](https://github.com/leejet/stable-diffusion.cpp/blob/79dc7ca9074d79419a46380cdb95a4524db9b74c/docs/models/minimax_h3.md)
- [Runtime build guide](https://github.com/leejet/stable-diffusion.cpp/blob/79dc7ca9074d79419a46380cdb95a4524db9b74c/docs/build.md)
- [Runtime memory/performance guide](https://github.com/leejet/stable-diffusion.cpp/blob/79dc7ca9074d79419a46380cdb95a4524db9b74c/docs/guides/performance.md)
- [Unsloth pinned model repository](https://huggingface.co/unsloth/MiniMax-H3-GGUF/tree/babc040eff0084465460ead58fdb8ec44296f8dd)
- [Comfy-Org pinned components](https://huggingface.co/Comfy-Org/MiniMax-H3/tree/4b53a35191437de05370da548e59aeabe2a5a09a)
