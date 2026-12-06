# Ideas

This repository collects project ideas, research, design documents, and early
prototypes. Each idea lives in its own folder. Mature projects can move to a
dedicated repository.

## Ideas

| Idea                                                                      | Stage                | Purpose                                                                           |
| ------------------------------------------------------------------------- | -------------------- | --------------------------------------------------------------------------------- |
| [`atom-echo-voice-puck`](atom-echo-voice-puck/)                           | Plan                 | Push-to-talk ATOM Echo mic and Home Mini Bluetooth speaker for local-voice-agent  |
| [`brrra`](brrra/)                                                         | Design               | Privacy-first Android push notifications delivered through a webhook              |
| [`developer-mentorship-marketplace`](developer-mentorship-marketplace/)   | Research             | Coding agents escalate to vetted human experts; compared against code bounties    |
| [`driver-voice-companion`](driver-voice-companion/)                       | Idea / validation    | Hands-free, GPS-aware AI voice assistant and companion for professional drivers   |
| [`expressive-voice-models`](expressive-voice-models/)                     | TTS research / roar pilot | Custom TTS fine-tuning/LoRA, datasets, codecs and non-speech/animal-sound controls; agent LLM benchmarks live in local-voice-agent |
| [`fax-in-the-era-of-ai`](fax-in-the-era-of-ai/)                           | Live prototype       | Independent tones-only audio endpoints, clock/delay tests, DTMF/FSK research and receptionist concept    |
| [`founder-accountability-coach`](founder-accountability-coach/)             | Concept / MLP design | Proactive OpenClaw coach for founder focus, weekly commitments, and wellbeing      |
| [`griefbot`](griefbot/)                                                   | MVP design           | Voice-first AI companion for remembering a loved one, built from what they left   |
| [`hatch-pet-local-orchestrator`](hatch-pet-local-orchestrator/)           | Design               | Local workflow for preparing, validating, and packaging Hatch Pet sprite atlases  |
| [`local-llm-evaluations`](local-llm-evaluations/) | Measured hardware / quantization study | Qwen4 IQ2 versus Q4 on RTX4060Ti16GB: offload, reproducible coding pilot, latency and resource evidence |
| [`multi-city-property-visualization`](multi-city-property-visualization/) | Design               | 3D comparison of property markets across cities                                   |
| [`multiplayer-agent-docs`](multiplayer-agent-docs/)                       | Concept / MLP plan   | Shared thread where people and an agent co-write plans, each change linked to the turn behind it |
| [`photos-only-app`](photos-only-app/)                                     | Research             | Paid, ad-free social network limited to photo posts                               |
| [`puffy-3d-text-renderer`](puffy-3d-text-renderer/)                       | Prototype            | Browser-based 3D text renderer with fonts, gradients, and lighting controls       |
| [`react-chat-pet-companion`](react-chat-pet-companion/)                   | Design               | Animated sprite companion driven by React chat events                             |
| [`robotic-companies`](robotic-companies/)                                 | Research             | Search process for promising European robotics, energy, and minerals startups     |
| [`satirical-video-lab`](satirical-video-lab/)                             | Creative experiments / local benchmark | Short AI-generated satire, reproducible video-model/quant tests, and potential Walnut.tv publishing |
| [`tauri-gentle-desktop-app-v1`](tauri-gentle-desktop-app-v1/)             | Plan                 | Local desktop podcast editor with transcript-based audio editing                  |
| [`trade-annotations-dashboard`](trade-annotations-dashboard/)             | Design               | Lightyear trade annotations for TradingView charts                                |
| [`twitter-engagement-analysis`](twitter-engagement-analysis/)             | Prototype            | Analysis of the accounts and posts a user engages with most on X                  |
| [`vibe-world`](vibe-world/)                                               | Design and prototype | Multiplayer voxel sandbox for creating and remixing worlds with prompts           |
| [`wearable-leash-pod`](wearable-leash-pod/)                               | Product model        | Harness-mounted leash handle pod with closed, cutaway, and released Blender views |

## Audio handshake prototype

Two independent Node.js apps pair and exchange authenticated data through tones.
This 16-second recording highlights each real message as it plays, with no speech
added.

https://github.com/user-attachments/assets/f3697d93-78ae-4490-98b9-f49c6d5dcf72

[Run the prototype](fax-in-the-era-of-ai/live/README.md) ·
[Editable SVG and rendering source](fax-in-the-era-of-ai/live/explainer/README.md)

The handshake sends compact, **uncompressed binary messages** using two tones:
`0` is 2250 Hz and `1` is 1250 Hz, at 250 bits/second. The
[encoding and framing explanation](fax-in-the-era-of-ai/live/README.md#physical-framing-and-mathematical-limits)
covers message fields, synchronization, error checks, authentication and airtime.

## Loose notes

- **twitter-engagement-analysis** — Identifies the top 20 accounts a user most interacts with, fetches their highest-engagement tweets, and uses Claude to extract actionable engagement patterns
  - **Status:** Prototype built — implementation plan in `twitter-engagement-analysis/plan.md`
  - **Date started:** 2026-02-23

- **photos-only-social-network** – A social media mobile app where users can only upload photos, not videos. No reels. Very simple and open source algorithm. No ads. You pay 10 USD per year to access it and help maintain it accessible and online.
  - **Status:** Idea — implementation plan in `photos-only-app/research.md`
  - **Date ideated:** 2026-02-25

- Tarot card game
  - animations with react-spring.dev <https://codesandbox.io/p/sandbox/to6uf?file=%2Fsrc%2FApp.tsx>

- **react-chat-pet-companion** — Canvas-based React companion for a chat UI, driven by chat lifecycle events and Hatch Pet v2 sprite atlases
  - **Status:** Design plan
  - **Date started:** 2026-07-10

- **hatch-pet-local-orchestrator** — Local Python workflow for preparing, validating, assembling, and packaging Hatch Pet v2 sprite atlases
  - **Status:** Design plan
  - **Date started:** 2026-07-10

- **griefbot** — A compassionate, open-source, voice-first AI companion for remembering a loved one. Welcomed by a counselling helper ("Will"), build a Persona from a few texts/screenshots + a questionnaire, then have a real-time voice conversation in the browser. Built on an Inworld-style persona engine, real-time speech-to-speech APIs, and LiveKit. Honesty-, consent-, and bounded-use-first.
  - **Status:** Approved MVP design (thinnest-validation study) — see `griefbot/specs/2026-06-24-thinnest-validation-design.md`; concept in `griefbot/DESIGN.md`, ethics in `griefbot/ETHICS.md`
  - **Date started:** 2026-06-24
