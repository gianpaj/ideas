# ATOM Echo voice puck

A push-to-talk microphone for
[local-voice-agent](https://github.com/gianpaj/local-voice-agent). An M5Stack
ATOM Echo streams raw mic audio over Wi-Fi to the agent on `gianrtx.local`. The
agent's speech plays through a Google Home Mini paired to gianrtx as a Bluetooth
speaker.

Stage: plan. Nothing is built.

No soldering and no opened cases. The ATOM Echo is flashed over USB-C. The Home
Mini keeps its stock firmware.

## Goal

Talk to the local agent from across the room without a browser tab:

1. Hold the button on the puck and speak.
2. Release. The agent answers through the Home Mini.

## Hardware

| Part | Role | Notes |
| --- | --- | --- |
| M5Stack ATOM Echo | Microphone and button | ESP32-PICO-D4, 4 MB flash, no PSRAM, PDM mic |
| Google Home Mini (gen 1, H0A) | Speaker | Stock firmware, Bluetooth audio sink |
| gianrtx | Runs the agent | Linux, RTX 4060 Ti; needs Bluetooth in range of the Home Mini |

The ATOM Echo's own speaker is unused. It is 0.5 W, and the mic and the speaker
amp share a clock pin, so the board cannot record and play at the same time.

## Architecture

```text
ATOM Echo ── 16 kHz PCM over WebSocket (Wi-Fi) ──▶ agent on gianrtx
                                                   Parakeet → LLM → Phonon
Home Mini ◀── Bluetooth A2DP ── gianrtx audio output ◀── 24 kHz PCM
```

The agent keeps one pipeline. The puck adds a second way in and a second way
out next to the browser's WebRTC transport.

### Push-to-talk replaces echo cancellation and a wake word

The browser client gets echo cancellation from WebRTC. A bare mic has none, so
an open mic would transcribe the agent's own voice from the speaker. The puck
sends audio only while the button is held, which keeps the mic closed while the
agent speaks.

Consequences:

- No wake word model and no always-listening mic.
- Holding the button while the agent speaks interrupts it. The mic hears the
  speaker until playback stops.

### Firmware

PlatformIO with the Arduino core.

- Join Wi-Fi and open a WebSocket to the agent on button press.
- Read the PDM mic through I2S at 16 kHz, 16-bit, mono.
- While the button is held, send 20 ms frames (640 bytes) as binary messages.
- After release, keep sending for the agent's VAD stop time plus a margin, so
  Silero VAD ends the turn without a separate control message.
- LED: off when idle, one colour while sending, another when the socket is down.

Audio uses about 256 kbit/s uncompressed. Opus is not needed on a LAN.

### Agent changes

`apps/agent/src/local_voice/pipeline.py` builds the pipeline around one
`SmallWebRTCTransport`. `build_worker` takes the input and output as parameters
instead, so the same STT, LLM and TTS stages serve both clients:

- Browser: SmallWebRTC in, SmallWebRTC out.
- Puck: WebSocket PCM in, local audio device out.

`server.py` allows one active connection. The puck uses the same lock: one
session at a time, browser or puck.

The agent listens on loopback only. The puck needs a listener that the LAN can
reach:

- A separate port bound to gianrtx's LAN address.
- Accept only the puck's reserved DHCP address and a shared token.
- The audio is not encrypted on the LAN.

### Speaker

Pair the Home Mini from gianrtx once (`bluetoothctl`), then set it as the
default PipeWire sink for the agent's user. In the Google Home app, pairing
mode is under the speaker's Settings → Audio → Paired Bluetooth devices.

A speaker wired to gianrtx works without any change to the plan.

## Check first

These are assumptions until checked:

1. Pipecat 1.15, the pinned version, has a WebSocket input transport and a
   local audio output transport that can share one pipeline.
2. The ATOM Echo pin map: mic data G23, mic clock G33, button G39, LED G27.
   Confirm against M5Stack's documentation before flashing.
3. gianrtx has Bluetooth and reaches the Home Mini from where it stands.
4. The Home Mini does not clip the first syllable when it wakes from idle.

## Build order

Each step ends with something to hear or measure.

1. Pair the Home Mini to gianrtx and play a WAV file through it.
2. Flash the ATOM Echo with firmware that records while the button is held and
   sends the audio to a 20-line WebSocket script that writes a WAV. Listen to it.
3. Split `build_worker` so input and output are parameters. The browser path
   and its tests stay green.
4. Add the puck listener and the local audio output. Hold the button, ask a
   question, hear the answer from the Home Mini.
5. Measure button release to first audio, and compare it with the browser path.

## Open questions

- Should the conversation context reset when the puck's socket closes, or after
  an idle period?
- Is unencrypted audio on the home LAN acceptable, or does the puck need TLS?
- Does the agent play a short tone when it starts listening?

## Alternatives considered

**The Home Mini's own microphones.** The stock firmware sends mic audio only to
Google Assistant, and the local API on ports 8008 and 8443 has no audio
endpoint. The micro-USB port carries no usable data, and the board has no UART
or JTAG pads. Checked on 2026-11-26 against a unit on firmware 3.78.540761:

- [Courk's YAFFS2 exploit](https://courk.cc/running-custom-code-google-home-mini-part2)
  (2020) runs kernel code, but needs the NAND chip desoldered and reports 5–10%
  success per attempt. It does not cover the microphones.
- [HackoogleMini](https://github.com/RemiPelloux/HackoogleMini) aims for shell
  access without hardware changes. Its status table lists shell access as
  pending.
- The Magellan SQLite chain needs a unit that has never been online, per
  [this lab write-up](https://gist.github.com/levkropp/6cb50808f36a77ffb1625aef79677139).

**Onju Voice board swap.** [Onju Voice](https://github.com/justLV/onju-v2)
replaces the Home Mini's board with an ESP32-S3 board and gives an open mic and
speaker in the same shell. It needs a custom PCB and an opened case.

**ESPHome voice assistant with Home Assistant.** Ready-made firmware with a wake
word. Audio would run through Home Assistant's Assist pipeline instead of the
Pipecat agent, and Parakeet and Phonon would need Wyoming wrappers.

**WebRTC on the device.** It would leave the agent unchanged, but
[pipecat-esp32](https://github.com/pipecat-ai/pipecat-esp32) targets ESP32-S3
boards with PSRAM. Whether the ATOM Echo can run it is unchecked.

**Casting TTS to the Home Mini.** The Home Mini buffers a Cast stream for
seconds before playing, which is too slow for conversation.
