---
name: elite-motion
description: "Plan, build or review motion in an app so each movement explains a change, stays smooth and works with reduced motion. Use when someone says add animation, transitions, it feels static, it feels janky, or review the motion. Not for editing video."
version: 0.1.0
license: MIT
metadata:
  author: "Jake Marchin-Vincent"
  org: "EMVY"
---

# Elite motion

Motion should explain a change: where something came from, what changed and what to do next. Motion that explains nothing gets cut.

## When to use

- Someone asks for transitions or animation, or says an app feels static or janky.
- A change touches the moment people remember.
- Not for video editing or for choosing a whole visual style.

## Prereqs

- The app running in a browser and access to its code.
- A browser performance tool.

## Run

A prompt you can paste:

> "Add motion to this list and detail flow, and check it still works with reduced motion."

## Procedure

1. **Motion map.** List every change: enter, exit, move, reorder, expand, success, error and loading to loaded. Write what the person should understand. **Done:** each has a purpose or says no motion.
2. **Choreograph.** Pick one lead element per change. Others follow. Use named tokens from [the token sheet](references/motion-tokens.md). **Done:** no loose timing values.
3. **Build.** Use CSS transitions and the View Transitions API first. Add a library only if the project already uses one or agrees to it. Animate transform and opacity.
4. **Check.** Record a performance trace on a throttled phone profile. Turn reduced motion on. Watch at full speed and at quarter speed. **Done:** nothing is hidden, nothing blocks input and the recording is attached.

For a review, score 0 to 5 and list changes with no motion, motion with no purpose, stutter and missing fallbacks.

## Pitfalls

- Dropping reduced motion because someone says few people need it. Movement can make people sick. Keep the fallback, say why in one line and carry on.
- Animating everything at once.
- Looping decoration on a working screen.
- Delaying the next action to finish an animation.
- Celebrating something that did not happen.

## Verify

- Reduced motion shows the same information.
- The trace shows no layout shift caused by motion.
- Test the skill with [evals/evals.json](evals/evals.json).

## References

- [motion-tokens.md](references/motion-tokens.md)
