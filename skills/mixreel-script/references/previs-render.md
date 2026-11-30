# Render a previs

Read this for each scene that [previs](previs.md) says gets one. If the scene skips previs, close this file.

`<mixreel-script>` below is this installed skill's own folder, the parent of this `references` folder. Replace it with the real path.

## Render it in two steps

Write the scene once as a scene file and render it. Scene files are JSON, in metres, Z up. `--schema` prints the format, which is also the docstring of `<mixreel-script>/scripts/previs_scene.py`. Two complete examples:

- `<mixreel-script>/assets/previs-scene.example.json`, a counter handoff
- `<mixreel-script>/assets/previs-product-orbit.example.json`, a bottle orbit with no people

First check the framing with stills. This takes seconds.

```sh
python3 <mixreel-script>/scripts/previs.py SCENE.json --out previs/
```

It writes `plan.png` and `review.png`. Look for a 9:16 frame cropping the sides, a point-of-view camera sitting inside a body, a prop facing the wrong way, and a background showing through where it should not. Edit the scene file and render the stills again until every shot reads.

Then, when the scene calls for a moving previs, render the video once.

```sh
python3 <mixreel-script>/scripts/previs.py SCENE.json --out previs/ --video previs.mp4
```

`--video` adds a clean MP4 at the scene's frame rate, 24 unless the scene says otherwise, and `previs-sheet.jpg`, a contact sheet of 16 or 24 frames. Both are drawn without floor grid lines, object outlines, or cavity shading. Add `--video-only` when the stills are already checked. `--clean` draws the stills the same way. Encoding needs `ffmpeg`.

The default `--backend auto` uses Blender when it is installed: on `PATH`, in `$BLENDER`, or in the usual install folders, such as `/Applications/Blender.app` on macOS. Let the script look, because `which blender` misses app installs. When Blender is missing, the script stops and downloads nothing. Ask the user to install Blender, free from blender.org. If they would rather not, ask before downloading its `bpy` package, several hundred MB, and rerun with `--backend bpy` for the same images. That needs `uv`. If they decline that too, or there is no network, use `--backend raster`, which needs only `numpy` and Pillow. It shows positions, occlusion, screen direction, and framing without shadows or depth of field, and marks every still as rough. Call those renders rough whenever you show or use them. Use these fallbacks only when Blender cannot be used.

A user who runs their own headless Blender service can point `--remote-url`, or `MIXREEL_PREVIS_URL`, at it, with `--remote-token` or `MIXREEL_PREVIS_TOKEN` when it needs one. `--video` then sends the scene file, and the token when one is set, there and saves the MP4 and sheet it returns. The address must be `https`, or `http` on localhost. MixReel ships no such service and none is needed. Use it only when the user has set it up.

When every renderer fails and the moving previs was optional, write `previs skipped` with the reason and work from the shot plan.

## Build the blocking scene

Real scale matters more than detail. When the video goes to a model as a reference, how things move matters as much, because the model takes its motion and pacing from it. Frozen stand-ins, a thrown object that crawls, or a camera that never breathes give stiff video.

- Each named person is a proxy in its own flat colour. Keep the colour legend fixed for the project. The product and the set pieces that matter get real positions, such as a counter, a shelf, a doorway, or a staircase.
- Keep places that have nothing to do with each other in separate scene files. When several spaces must share one file, close each interior's sightlines with walls, and set `"visible": false` on a prop outside the shots it belongs to.
- Actors and props move by keys on the film's one timeline, so the end of one shot and the start of the next come from the same scene. Beyond position and facing, a key can turn the torso and head and bend each arm at shoulder and elbow, and an actor can carry `breath` and `shivers`, so a turn, a flinch, or breathing stays alive across cuts. In a leaning point-of-view close-up keep the two bodies 0.9 to 1.0 m apart so the camera never sits inside a torso.
- Choose each key's `interp` by what is physically happening: `linear` for something thrown fast, `ease_out` for an impact or a crisp stop, `ease_in` or `ease_in_quad` for a fall, `smooth` for ordinary moves, and `step` for an instant switch. A key that leaves `interp` out keeps the one before it, so a `linear` set for a throw stays on until a later key sets another. For something that disappears, shrink its `scale` on the way to `visible: false`.
- Each video shot gets a camera with `start` and `end`, or several `keys`, with look targets and vertical field of view, plus an optional slow `drift` and `shakes` at an impact. The frame size follows the delivery aspect ratio. In 9:16 the visible width at distance `dist` is `2 * dist * tan(vfov / 2) * 9 / 16`, so check that a two-shot fits.
- Keep the scene file beside the renders as the record of positions, facings, gaze targets, held props, and cameras.

Proxies do not prove faces, gaze nuance, hand contact, or performance. Record those as not checked.

## Review outputs

Render the plan and every video shot of the scene in one pass. A shot left unrendered is the one whose staging nobody checked.

- `plan.png` is drawn straight down, with names, movement arrows, and each camera's position and facing.
- Each shot gets a start and an end frame, and `review.png` lays them out with shot ids. `previs.json` names the backend and the video files.
- Read the stills, and every tile of `previs-sheet.jpg` when there is one, with [frame reading](../../mixreel/references/frame-reading.md). Then play `previs.mp4`. Check that the subject is not hidden behind foreground figures, that screen direction and eyelines hold across cuts, what lies behind each subject, where the product and every prop that matters are, and whether each action fits its time. If a hand covers the label or a move crosses the line, that is a problem to fix here.
- Fix problems inside the scene file, for example by moving a camera or opening a gap between people, then render again before you write keyframes.
- With Blender or `bpy`, `--save-blend` also saves `previs.blend`, the whole film on one timeline with a marker at each cut that switches to that shot's camera. The user can scrub it in Blender, and `blender -b previs.blend -a` renders it as a moving preview. The raster backend saves no `.blend`.

## Use the results downstream

- A shot render can be the composition source for a keyframe, in place of a searched or reference-video frame.
- `storyboard.png` lays the rendered shots out in playback order with only a panel number on each. Keep captions, UI, and production notes out of any sheet given to a model.
- When the video endpoint accepts a reference video, the checked `previs.mp4` can go in as one, to hold staging, camera movement, cut timing, and the speed of motion. The prompt then states which colour is which subject, and that the whole frame is redrawn in the target look, with no proxy shapes or flat shading carried into the video.
- When no moving reference is used and the endpoint accepts it, the storyboard sheet can be the first ordered reference image. The prompt then states the colour legend and that mannequins, numbers, colours, and grid lines must not be drawn.
- Previs renders supply layout and motion only. Never use them as style or identity references.
