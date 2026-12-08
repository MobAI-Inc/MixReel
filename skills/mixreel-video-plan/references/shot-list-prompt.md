# Shot-list prompt

Open this when you are writing the prompt for `MiniMax-H3-Max`, or for another model whose provider profile sets `prompt_family` to `shot-list`, as [providers](../../mixreel/references/providers.md) defines it. The other H3 models take the six sections in [MiniMax H3](minimax-h3.md), and Seedance follows [Seedance 2](seedance-2.md) and its own guide. Limits and prices stay in each model's file. This file writes one prompt. It submits nothing, and changes the approved script only as [planning](planning.md#what-you-may-change-without-going-back-to-the-script) allows, in `script.md`, before the prompt is written from it. When a shot leaves its camera position or movement open, frame it first with [cinematic coverage](cinematic-coverage.md).

The prompt is one continuous English shot list that cites reference images as `Image N`, the way MiniMax's own example prompts cite them.

## How the model reads it

The model reads the prompt top to bottom as one description. It draws every person, object, and quality the text names, follows the reference images closely, and plays each shot out for exactly the time it is given. The script was written for that reader, as [write only what a camera could record](../../mixreel-script/references/storyboard.md#write-only-what-a-camera-could-record) and [beats and reactions](../../mixreel-script/references/storyboard.md#beats-and-reactions) describe, so the prompt carries the script's decisions over and does not make them again.

Three more habits of this reader decide how the prompt is laid out. They, like the other observations in this file, were seen on MiniMax H3-Max and one other reference-image model, on painted-illustration clips of up to ten shots. Photoreal and product footage has not been checked, so confirm them on one sample before a batch relies on them.

- **Something mentioned once fades.** An object named once while the scene was being set stayed where that sentence put it through five later shots in which it should have moved. Whatever a later shot needs to show is written again in that shot.
- **Cuts drift later as the clip goes on.** Fifteen-second clips with nine or ten shots rendered every shot. The first cuts landed within 0.15 to 0.4 seconds of their written times and the last ones more than a second late, so the ending hold carries the margin the script gave it.
- **It cannot tell a reference's look from its content.** An image supplies everything drawn in it, so the prompt says what each image is for.

## Four blocks, in this order

### 1. Style

Copy the approved rendering description whole and bind it to the style reference's `Image N`, changing any image number inside it to that image's real position. Say that the style image supplies the rendering only and that its people, clothes, and setting are not used.

The description is copied whole because its short corrective sentences, such as keeping painted skin from turning photographic, are the first thing lost when it is shortened, and on one model a shortened description gave visibly more photographic faces. Where the description asks for a slow camera drift and a shot below holds the camera still, the shot's own wording wins.

### 2. Space and people

Write the setting, and which side of frame each light source sits on, as the scene image shows it. Then write each person once.

- A name used unchanged for the whole prompt, because a person renamed `the man` halfway through becomes someone else to the model.
- The images that define them and what each supplies. A person image supplies face, hair, build, and clothes, and also the expression drawn on it, which the model copies into every shot. Telling it not to weakens that pull without removing it, which is why [the reference check](planning.md#check-the-script-against-the-references-before-writing-the-prompt) sends a neutral image. Still write `identity, outfit and build from Image 2; facial features from Image 5, not the expression drawn there`, and leave expression out of this block. Each shot writes its own.
- Their screen side, the direction they face at the start, and what each hand holds. A hand left unwritten tends to gain an object nobody asked for, in those clips an extra weapon.

Close the block with one sentence that keeps these screen sides in every shot, including close inserts of hands and the product.

The product, and any prop with its own image, is introduced here once, with its name, its `Image N`, whose hand holds it, and half a sentence of outline, such as `the bottle is the object in Image 4, a squat glass bottle as tall as her palm with a cork stopper`. Say that the image supplies shape, material, and pattern only. A packshot or cut-out shows the object alone, and the model copies its backdrop or glow along with it. Readable marks and label text still come from the edit, as [brand fidelity](../../mixreel/references/brand-fidelity.md) describes. A person or prop with no image gets three or four identifying traits here, and a prop with no image is described again in every shot where it appears, by which part shows and where it points.

Leave out anything that has not happened yet or is still hidden, such as a stain that arrives later, a product still in its box, or a face kept back for a reveal. The model draws whatever this block names from the first frame. A product or prop with its own image that appears later is still bound here, described in the state it is in at the first frame, such as closed in its box.

### 3. Shots

Head each shot `[Shot N: 00:00–00:01.6]`, and write times past ten seconds as `00:10.4–00:15.0`. The first shot starts at `00:00`, each shot starts where the previous one ends, and the last ends at the request's duration, set from the script's shots as [request duration](planning.md#request-duration) describes.

Inside each shot, write these in order.

1. The scale and camera position from the script, meaning its height, which side of whom it faces, and whether it holds still or moves and which way.
2. Who is screen left and who is screen right.
3. What happens, in order, each event followed by its seconds in parentheses, such as `(0.5s)`, adding up to the shot's window. A quick action marked only by the shot's start and end tends to be stretched to fill the window, and a sword draw given only those times came back as two to four seconds of slow motion.
4. Any spoken line, written as who speaks, how, and in which language, with the original words in double quotes, such as `Mara speaks low and steady in English: "Close your eyes."`. A listener on screen keeps closed lips.

The script already fills each shot, as [beats and reactions](../../mixreel-script/references/storyboard.md#beats-and-reactions) describes. A fast shot opens with the person moving, and a long shot lists the small actions this person really makes and how the camera moves. Carry those over in order, each with its seconds. When the script's events leave part of a shot empty, its timing is off, and the fix belongs to the script. A gesture added here to fill the gap, such as an extra head tilt, is usually ignored by the model and pushes out the reaction that should follow. The ending hold is an event with its own seconds, margin included.

### 4. Sound

End with one line that starts `Soundscape:` and lists the synchronous sounds in order. Say there is no background music, unless the approved sound plan asks the model for score and the model is verified to make it.

## Before handing over

Check each `Image N` against the final upload order, never against file names or the order people appear. Check that each shot's seconds add up to its window and the windows add up to the duration. Keep the prompt inside the text limit in the model's own file, such as [MiniMax H3](minimax-h3.md#request-parameters), by cutting repeated appearance and atmosphere before any cause of an action. Paths, links, model parameters, captions, and logos stay out of the prompt.

Return one JSON object with no commentary.

```json
{"duration": 10, "description": "<style>\n\n<space and people>\n\n[Shot 1: 00:00–00:02.4] ...\n\n[Shot 2: 00:02.4–00:06.0] ...\n\nSoundscape: ...; no background music."}
```
