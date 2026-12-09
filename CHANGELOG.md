# Changelog

## Unreleased

- README showcase: six unofficial concept ads for three real brands, a performance ad and a creator ad or brand film for each, with per-brand production notes in `examples/showcase/`.

## 0.0.3

- The script owns the cuts, the shot lengths, and the events in them, because the edit, the caption and UI layers, and review all use them. Video plan frames and moves the camera inside the script's shots and carries their events over with their seconds. Cinematic coverage and the H3 notes now send a missing cut, insert, or retiming, or a script camera decision that is physically impossible, back to the script. Planning states once how a request's duration follows from the script's shots, with one to two seconds of margin after every request's last cut, and a group over the maximum ends its first request at the last script cut that fits and continues from there.
- A new shot-list prompt writes one continuous English shot list with `Image N` labels. It is the format for MiniMax H3-Max. MiniMax and Seedance models are routed by model. For any other video model, the profile's `prompt_family` can name `shot-list`, `minimax-h3`, or `seedance-2`, set only after one sample has followed that format's shot times. The other H3 models keep the six-section format. Coverage opens, for any format, when a shot leaves its camera position or movement open.
- The storyboard now writes for how a video model reads. Each shot gets a camera position as well as a scale, is given exactly as much action as fills its time, and asks for a spare second or two of ending hold, because generated cuts drift later through a clip. Descriptions name only what a camera could record, a close shot writes one facial feature and lets the body carry the feeling, and intensity is written as action instead of softening adverbs. Reactions are weighed by how far the person expected the moment and what it costs them, an action whose reason is not on screen gets a beat that shows it is chosen, and two faces stay half an arm apart unless the film has a kiss. These habits were seen on MiniMax H3-Max and one other reference-image model on painted-illustration clips, and the files say to confirm them on one sample for other footage.
- Video planning checks the script against every reference image before writing the prompt, because the scene image sets the space, a person image carries its drawn expression into every shot, and a packshot is drawn as the object alone. It lists what that stage may change without sending the script back, which is rewording a shot, adding a contact the viewer needs inside the same shot, matching wording to an approved image, lengthening the tail after the final cut, and writing in a camera position or movement the script left open, chosen with cinematic coverage. On a painted look, a major subject with no reference gets one image in the target look first.
- Person images that will go to a video model are made with a neutral face, since telling the model not to copy a drawn expression weakens it without removing it.
- Review measures each generated shot's own length against the script, and adds a planned short event to the suspects list so the frame pack bursts it. Diagnosis has a table from a clip's visible defect to the stage where it starts.

## 0.0.2

- The idea step splits in two. A short vertical feed or performance ad follows the new feed-ad idea reference, with a hook and line draft, lines timed to real speech, and two made-up examples. A brand film keeps the earlier reference, now named brand-film idea. `marketing-idea.md` is gone, so update any link to it.
- Previs is chosen per scene: a moving `previs.mp4`, stills, or none with the reason recorded. It is no longer required for every scene told in several shots.
- `previs.py --video` renders a clean moving previs and a contact sheet, with `--video-only`, `--clean`, and an optional headless Blender service the user runs themselves, set with `--remote-url` or `MIXREEL_PREVIS_URL`, which must be `https`, or `http` on localhost. Encoding needs `ffmpeg`.
- Previs scene files accept a jointed stand-in with torso, head, and arm keys, breathing and shivers, an `interp` mode on every key, prop `scale` and `visible`, several camera keys per shot, and camera `drift` and `shakes`. Scenes written for 0.0.1 render as before.
- A moving previs can go to a video model as a reference video. The planning, H3 format, and MiniMax H3 notes say how to bind it and what to ask of it.
- Camera wording no longer asks for one locked move per shot. How to word a fixed camera is left to the chosen model's notes, because a hard lock was seen to freeze the people on one model.
- `render_edit.py` rounds an odd frame size up to even, writes each output through a temporary file, adds `+faststart`, and takes `--fill-missing-audio` to pad a silent clip with silence.
- Production notes for vertical feeds: captions and hook cards sized for a small screen, trimming the drifting tail of a generated clip, and music that arrives early enough to be heard.
- A synthesized voice may carry narration over the picture once the user has heard and approved that voice. Lines spoken inside a scene still come from the model's synchronized audio or a real recording.
- Before a paid call, each group's bound prompt and ordered reference list are saved to disk, and a resume reuses them unchanged.
- The package check also scans `.html`, `.mjs`, and `.js` files.

## 0.0.1

First release of MixReel, for ad, e-commerce, and product short videos.

- Seven agent skills: the router, analyze, script, video plan, keyframes, produce, and review. Each stage can be invoked alone, and the router keeps them in order.
- One project folder per brand. `brand/` holds the brand context, standing requirements, audience taste, competitors, a taste library, source assets, and `films.md`, a ledger of every film idea with its state, the user's words, and a rework log. `init_project.py` creates it under `--root`, `$MIXREEL_PROJECTS_DIR`, or `mixreel-projects/`, and never overwrites a file.
- A new user can go from an empty folder to brand files and a first script with two plain requests. Skill commands are written against the installed folder, a missing reference skips analysis, and a requested script arrives whole.
- Reference analysis with time-labelled evidence, a cut list, and a rule that every extracted frame is looked at before the step counts as done.
- Scripts built from what the audience longs for and a proven moment they already know, with the theme written first, one beat per shot, each cause followed by the reaction it lands on, a dialogue checklist, an early feasibility and sound check, a review by a fresh agent that only sees the shot table, and a reference sheet of real images.
- A 3D previs for every scene told in more than one shot in one place, rendered with Blender or a pure Python raster fallback, with example scenes for a counter handoff and a product orbit.
- Video planning that groups shots into as few requests as the provider allows, plans continuations with `continues_from`, and asks for only the keyframes the groups need.
- MiniMax H3 and Seedance 2 notes with official limits and prices as of their check dates, links to the vendors' prompt guides, and the way MixReel writes each prompt: a six-section H3 prompt built from a coverage plan, and a single-setup Seedance direction.
- Image model notes for Midjourney, Ideogram, and GPT Image, with where to start for each kind of step and official request parameters. They are recommendations. The model stays the user's choice.
- Edit renderer with plan versions 1 to 3, local app recordings through `app_recording.py`, overlays, per-shot sound, and frame holds.
- Cut QA for flashes, flicker, cut offset, missed and off-beat cuts, stray frames, silence, loudness, and size, plus frame packs and keyframe diffs.
- Optional CLIP, DINOv2, InsightFace `buffalo_s`, and SyncNet checks. SyncNet runs per shot and reports an offset only at confidence 3 or above. `MIXREEL_PYTHON` picks the interpreter, and `MIXREEL_FACE_PACK` another face pack. Weights are not downloaded unless you ask.
- Optional Gemini review that returns hints and does not decide the cut.
- A budget journal that reserves before a paid call, stores the task id first, and reconciles billing apart from the download.
- Provider interface plus official MiniMax and Seedance examples. No hosted relay.
- Local quickstart that needs no API key.
