---
name: video-studio
description: "Make a finished video with the EMVY Video Studio (`vs`): product demos, screen walkthroughs, short social video, talking-head edits, explainers, captions and voiceover. Use when someone says make a video, reel, demo video, add captions, or cut this into clips. Needs the `vs` tool installed."
version: 0.1.0
license: MIT
metadata:
  author: "Jake Marchin-Vincent"
  org: "EMVY"
---

# Video Studio

One CLI (`vs`), seven templates, one QA gate. Every command prints JSON.

## When to use
- Short social video, product demos, screen walkthroughs, talking-head edits, explainers, captions, voiceover and publish packs.
- Not for live streaming, or for a single still image.

## Prereqs
- The `vs` CLI from [emvy-video-studio](https://github.com/JakeMarchin-Vincent/emvy-video-studio). It is not included in this skill.
- A person who approves anything public.

## Run
A prompt you can paste:

> "Make a 30 second product demo of my booking app. Draft only."

## Setup
- Run `vs doctor` first. Run `vs setup-local` once per machine.

## Creative foundation: Claude cinematic and motion skills

Before planning a new film, read [Claude cinematic core](references/claude-cinematic-core.md). Treat this collection as the creative foundation, not one fixed template. Read the relevant upstream skill instructions and record their chosen techniques in the existing brief before selecting the template. Community Claude Code skills are not automatically official Anthropic skills. Preserve existing production ownership, approval steps and spending limits.

## Pick the template
| Job | Template | Input you need |
|---|---|---|
| Social short from a script | `Short` | script.md, optional images/clips |
| Product demo, site tour | `ProductDemo` | take.json (scripted browser steps) |
| Step-by-step tutorial | `Walkthrough` | take.json with `chapter` steps |
| Talking head, founder clip, customer story | `UGC` | real phone/webcam footage |
| One idea, bold type | `KineticType` | 3–6 short lines |
| How something works | `Explainer` | 3–4 steps, optional real stat |
| Paid or organic ad | `Ad` | hook, problem, proof, CTA |

## Procedure (do not skip steps)
1. **Brief.** `vs new <Template> <slug>` then fill `projects/<slug>/brief.md`. One goal, one viewer, one CTA. Read `reference/brief-and-script.md`.
2. **Script + storyboard.** Write `script.md` (one beat per paragraph). Run copy through the `human-voice` skill. **The owner approves anything public before production.**
3. **Assets.**
   - Voice: `vs voice <slug>` (OpenAI if a working key exists, else free local Kokoro).
   - Word timing: `vs transcribe <slug>` then `vs captions <slug>`.
   - Screen: write `take.json`, `vs record <slug>`.
   - Footage: `vs ugc <slug> --footage raw.mp4`.
   - Stills/b-roll: `vs image` / `vs broll` (OpenAI only, spend-capped).
4. **Assemble.** Pick a `style` (clean, hype, cinematic, editorial, retro, playful, minimal) and vary scene kinds (mock, screen, device, split, grid, list, quote, logo). Every scene shows a visual. See `reference/effects-and-styles.md` and `reference/templates.md`.
5. **Draft.** `vs render <slug> --draft`.
6. **QA.** `vs qa <slug>`. Then **open every contact sheet and cuts sheet with the Read tool and look.** Fix and re-render until clean. Read `reference/qa-checklist.md`.
7. **Pack.** Review first: `vs pack <slug> --draft` (half size, no paid calls, copy brief for you to write). After the owner's yes: `vs pack <slug>` (full size, all formats).
8. **Approval.** Show the owner the file and the pack. Nothing posts without their yes.
9. **Learn.** `vs metrics <slug> ...` at 48 h and 7 days. Winning hooks go in `reference/hooks-that-worked.md`.

## Reference (load only what the job needs)
- `reference/brief-and-script.md`: formats, hooks, structures, writing for voice
- `reference/effects-and-styles.md`: styles, 20 transitions, camera moves, text animations, looks, recipes (read for every Short)
- `reference/storyboard.md`: scene planning, timing, visual variety
- `reference/screen-recording.md`: take.json, clean demo data, zoom and callouts
- `reference/ugc-playbook.md`: filming guide, scripts, auto-edit, honest testimonials
- `reference/motion-design.md`: easing, timing, type, colour, depth
- `reference/editing-and-pacing.md`: cuts, rhythm, pattern interrupts
- `reference/captions.md`: styles, safe zones, line rules
- `reference/voice.md`: AI voice choice, pronunciation, disclosure
- `reference/sound-design.md`: music beds, ducking, SFX, loudness
- `reference/ai-generation.md`: when to use AI images/b-roll and when not to
- `reference/export-specs.md`: sizes, codecs, platform specs
- `reference/marketing-and-distribution.md`: titles, thumbnails, posting, repurposing, metrics
- `reference/rights-and-honesty.md`: hard rules (read once per session)
- `reference/templates.md`: every prop for every template

## Pitfalls and hard rules
- No fake testimonials, invented numbers, fake reviews or made-up customers. Label example figures as examples.
- No one's face or voice without their recorded consent. No cloned voices of real people without written consent.
- No client private data on screen. Use demo accounts or the `redact` prop.
- Disclose AI voice / AI imagery where the platform requires it.
- Paid generation stays under the per-project cap (`vs.config.json`). Never pass `--allow-over` without the owner's OK.
- A passing `vs qa` is the floor, not the finish. You must look at the frames.

## Verify
- `vs qa <slug>` passes and you have looked at the frames.
- The owner has approved anything public.
- Test the skill with [evals/evals.json](evals/evals.json).
