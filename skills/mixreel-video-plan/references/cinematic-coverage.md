# Cinematic coverage

Open this while writing a video prompt in either format, before the model's own file, when a shot in the approved script leaves its camera position or movement open. Otherwise close it and return to [the video-plan skill](../SKILL.md).

The script owns the cuts and their lengths, because the edit, the caption and UI layers, and review all use them, as [planning](planning.md#what-you-may-change-without-going-back-to-the-script) explains. This file places and moves the camera inside those shots, and helps you see when a shot cannot carry its event, which then goes back to the script. It writes prompts only and submits no generation job.

## Keep the script before directing

The approved scene controls the event, action order, positions, gaze, product and props, reactions, and final image. Coverage may show those facts more clearly. It may not replace them. If the script says `close-up`, `cut to`, `from inside`, `through the window`, `tracking`, or another concrete camera decision, keep it unless it creates a direct physical contradiction.

Do not collapse two places into one convenient composition. A person seen through a window stays on the stated side of the window. A reaction that comes after an action stays after it. A final product shot or gesture still owns the final frame.

## When a shot needs a cut it does not have

One composition cannot clearly carry the information when one of these holds.

- A wide action and a small facial reaction both matter.
- The viewer must understand what one person sees and then read that person's response.
- The product or a prop changes state, and the change would be unclear in the master shot.
- The scene moves between distinct spaces or sides of a threshold.
- A held-back touch, a kept distance, or an eyeline carries the beat.

When a script shot meets one of these, the missing cut is the script's to add, so take it back with the reason. A continuous shot is right when unbroken time, physical distance, mounting discomfort, or one flowing action is itself the point.

## Direct the atmosphere

Find the scene's emotional arc, not only its main feeling. Mark the opening state, the beat that changes or intensifies it, and what is left in the final image. If the script has no turn, keep a deliberately still mood. State the atmosphere once in the description, then let things the camera and microphone can catch carry it: shot distance, pace, stillness, gaze, breath, a small hesitation, light, weather, movement in the setting, physical sound, touch, and a touch held back.

Let atmosphere shape coverage without hiding the event. A change in the product's state stays readable, and a beat between two people still shows who chooses, who waits, and who reaches out.

Do a silent-frame check before you finish the plan. The emotional change should still read from performance, distance, light, or composition with the dialogue and sound removed. Sound can deepen the scene but should not carry the whole turn by itself.

## Make decisive actions complete

The shots around an action that lands on another person come from the approved script, as [storyboard](../../mixreel-script/references/storyboard.md#beats-and-reactions) describes. This section writes the action inside its shot. For an action that matters, show a short chain of cause instead of naming the result. Establish the starting state, make the contact or force visible, show the transition, then make the result readable, in this shot or in the next one that carries it. The model should see where the hand, tool, object, and resistance are relative to one another.

Do not hide the decisive contact behind a body, cut away before the state changes, or ask one brief insert to perform several unrelated actions. Prefer positive placement such as `both shoes stay one step behind the threshold` over a bare negative such as `do not enter`.

## Two-person coverage

When the script leaves the framing of an exchange open, frame its first shot wide enough to show the geography, and later shots closer where a gaze, a hesitation, a refusal, or a reaction changes the meaning.

For each such shot in a spoken or silent exchange, choose the framing from these.

- A two-shot establishes distance, obstruction, or who holds an object.
- An over-the-shoulder shot connects one person's look to the other person's response.
- A reverse shot gives the second person an equal point of view.
- A clean near shot isolates a reaction the other person does not notice, framed as [close framing](../../mixreel-script/references/storyboard.md#close-framing-enlarges-whatever-you-write) explains.
- A shared final frame shows the relationship after the action has changed it.

Keep to the 180-degree line unless the script deliberately disorients the viewer. Match eyelines, screen direction, hand positions, and who holds what through every reverse angle.

When a boundary, a kept distance, or who holds the product is the beat, design a frame that proves it. Keep the hands, feet, gap, threshold, obstruction, or object in the same readable frame. Do not let the final angle flatten two people onto the same plane when their separation is the point.

## Environment shots and inserts

An environment shot in the script may establish place, weather, isolation, or the direction of travel, or bridge two spaces. A product or prop insert may reveal evidence, mark a change of state, or make a transition. Frame each for that job, and come back from an insert with positions and motion continuous. An environment shot or insert the script lacks is the script's to add, and only when it carries information, mood tied to the setting, or a transition the script supports.

## Camera movement

Choose camera behavior per shot, from what causes what in it and from the rhythm of a moving previs when there is one. A shot may stay still, or run one coherent move into the next across a continuous beat, such as a track that settles into a push-in. A rigid lock written into the prompt has been seen to freeze the people into cutouts on one model, so word a fixed camera the way the chosen model's notes say. Do not stack moves that compete for the same short interval.

Describe movement concretely, such as `tracks sideways beside the cyclist`, `slowly pushes from a two-shot into the listener's close-up`, or `holds calmly on the doorway while their breathing shifts`.

## Timing

A group's duration is the sum of its script shots, with the ending margin the script gave the last one. A cut inside the group does not need another generated file. There is no default clip length.

Shot lengths come from the approved script, timed as [storyboard](../../mixreel-script/references/storyboard.md#beats-and-reactions) describes. A spoken line still needs its natural time. Add them and round up to a whole second. Use the verified minimum duration when the total is shorter. When the total exceeds the verified maximum, split the group at one of the script's cuts and continue, as [planning](planning.md#continue-past-the-duration-limit) describes. Choose only durations the endpoint supports. Having used a duration on another scene is not a reason to choose it.

A script shot too short for its action to read, or a cut that falls during the decisive change without carrying it, goes back to the script. A cut may carry the change itself, such as shears closing in close-up followed by the tyre landing in a wider shot.
