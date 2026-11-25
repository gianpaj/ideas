# Office: AI consulting

**Scenario ID:** `office-ai-consulting`

**Created:** 2026-11-25

**Purpose:** A short deadpan satire clip and repeatable audio/video comparison scene.

## Gag and shot

A documentary-style office manager announces an AI-consulting pivot, then
reveals that the training material was himself. One continuous close-up;
performance, the pause and the glance to camera carry the joke.

Requested dialogue:

> We've pivoted Dunder Mifflin to AI consulting.
>
> I trained the AI. On me.

Target: seven seconds, landscape 480p, 24fps, with generated speech and office
ambience; no non-diegetic music. The first baseline used 864×480. Other models
must record any dimension/duration differences.

## Original H3 prompt

Keep this version byte-for-byte for the first comparison set. If adapting it to
a different model's prompt format, retain both the original and adapted prompt
in that experiment and record the adaptation explicitly.

```text
integrated_multimodal_description: [Shot 1] Live-action, cinematic, handheld medium close-up documentary shot of Michael Scott from the US TV show The Office, played by Steve Carell as seen in the show, sitting in the Dunder Mifflin Scranton conference room under harsh fluorescent ceiling lights. Vertical blinds, a leftover paper stack, and the familiar cheap conference table sit behind him. The documentary camera holds on his face with a small amplitude, slow handheld drift. Looking into the lens, Michael Scott, a mid-40s regional manager with receding hair, a slightly too-formal white dress shirt and loosened dark tie, speaking in a deadpan, overconfident mid-American tenor (S1) says <d>[English] We've pivoted Dunder Mifflin to AI consulting.</d> After a short pause he flicks a knowing glance straight into the camera, then (S1) <d>[English] I trained the AI. On me.</d>
overall_soundscape: A low fluorescent hum and distant open-plan office murmur fill the Dunder Mifflin conference room. His dry close-miked speaking voice is accompanied by a faint chair creak and a soft rustle of paper on the table.
non_diegetic_music: N/A
```

Original standalone prompt-file SHA-256 (UTF-8, final newline):
`c21e4358bb65a3a77cd652cb3936c06898ad1ffeb5b7a98fd50dabf2b6f2cd1a`.

## What to evaluate

- Does the setup and final line land as a joke, rather than just a realistic shot?
- Does the single shot preserve the requested office framing and restrained camera drift?
- Are both spoken lines complete, intelligible, and in the right order?
- Is the pause/glance timed naturally, with plausible mouth movement and stable anatomy?
- Is the soundtrack appropriate, without unwanted music?
- Does the seven-second export cut off a word or gesture? Check the longer source too.

Do not declare a model winner from one seed. Distinguish technical validation,
subjective quality, joke effectiveness and comparison against the hosted output.

## Recorded experiments

- [2026-11-25 H3 FL2VA Pruned Q4 baseline](../experiments/2026-11-25-office-h3-fl2va-pruned-q4/README.md): successful local generation; quality scoring and hosted comparison remain open.
