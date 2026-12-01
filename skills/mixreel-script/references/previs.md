# When to block in 3D

You are checking whether this scene gets a previs, and at what level. The stage card is [the script skill](../SKILL.md). Render steps are in [how to render](previs-render.md).

## Choose the level

Shots generated one at a time drift in position, facing, and screen direction, and the previs is where a scene is laid out before you pay for any image. A simple locked setup rarely repays a 3D build. Pick the lightest level that removes the staging risk, and record the choice for each scene.

**A moving previs, `previs.mp4`.** Use it when the scene has complex movement, one thing passing in front of another, or a camera move in several stages, or when a clean moving reference will go to a video model that accepts one, to hold staging, timing, and cuts. Typical cases:

- a product orbit or a turntable move that must keep its speed
- hands entering frame to open, pour, or place while the camera travels
- a handoff across a counter with people crossing

**Stills, `plan.png`, `review.png`, and `storyboard.png`.** Use them when a scene is told in more than one shot in one place and the layout, eyelines, screen direction, or keyframe composition need checking, and no moving reference is needed. Typical cases:

- several angles of the same pack or device that must match
- a screen recording whose frame must sit in a set
- a person's entrance shown in pieces, such as feet, back, hand, and then face

**No previs.** A scene of a single shot, such as one locked-off pack shot, a caption card, or a recording you already have, gets none. Image shots and post shots get none either. A simple scene with few people, a fixed or gently pushing camera, and nothing tricky in the blocking may skip it too. Write `previs skipped` and the reason in `script.md`, and work from the shot plan.

The previs is a blocking check. It is not the finished picture. Then read [how to render](previs-render.md), which also covers a machine without Blender. A scene that skips previs stops here.
