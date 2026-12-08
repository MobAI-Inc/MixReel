# Diagnosis

This file is the source for how wide a repair is. Other stages link here. Do not restate a wider rule elsewhere.

Compare the result with the approved shot, the selected references, and the inputs that were actually submitted. Describe the visible difference and the evidence for its cause.

Find the earliest stage that introduced the defect. Change only that stage's input or execution, say which later artifacts it affects, and keep accepted work elsewhere.

| Cause | Stage to reopen |
| --- | --- |
| Wrong claim, missing product, wrong action | Script |
| Wrong frame, broken package, identity drift in a still | Keyframes |
| Wrong grouping, prompt, or reference binding | Video plan |
| Bad motion inside an otherwise approved prompt | Produce, that shot only |
| Late cut, level, caption timing | Produce, the edit |

## Where a generated clip's defect starts

In [the tested clips](../../mixreel-script/references/storyboard.md#beats-and-reactions), a generated clip went wrong in a small number of recurring ways, and each starts in a known stage. Find the row before changing anything. Resubmitting the same inputs in the hope of a better result fixes only the row where the model itself varied. A change made at video plan stays inside [what that stage may change](../../mixreel-video-plan/references/planning.md#what-you-may-change-without-going-back-to-the-script), and anything more goes back to the script.

| What you see | Where it starts | Change |
| --- | --- | --- |
| A shot runs longer than written while the person stands, repeats a gesture, or moves slowly, and later shots come out short | The shot had more time than its events use | Video plan, when the prompt dropped events or seconds the script gives, by carrying them over. Script, when the script's own events leave the time empty, by listing the small actions this person really makes or shortening the shot |
| A shot runs long while something keeps happening, and the ending is squeezed | The event needs that long on screen and the script timed it short | Script. Retime the shot to the seconds the clip actually used, and remove an event if the total no longer fits |
| A written action or object never appears | The shot held more than its time, or the object was named only once, early | Video plan, by restating the object in the shot that needs it. Script, when the shot is overloaded |
| A person or prop without a reference changes between shots | Nothing showed the model what it looks like | Keyframes. Add a reference image |
| Left and right flip, or an extra hand or object appears | The prompt left screen sides or a hand unwritten | Video plan |
| A face keeps one expression all clip, or something on a person image shows where it should not | The image's expression came through, or the framing does not crop it | Keyframes for a neutral image. Script for a tighter framing |
| A face becomes a lump, a coloured band, or an exaggerated stare, a feeling becomes vapour or fire, or an object takes its everyday shape | Wording the model drew literally | Video plan, by rewording inside the shot |
| The setting differs from the script, or an object turns into a different object | The scene or object image disagreed with the text | Video plan, by matching the wording to the image. Keyframes when the image is the wrong one |
| Limbs pass through each other, the look drifts toward photo or 3D, or lips miss the line, with no cause in the prompt | The model's own variation | Produce. Resubmit unchanged once, as a paid attempt the user approves |
| A reaction is wrong, or an outcome arrives without a visible cause | The script | Script |
| The key event cannot be read however the shot is worded | The script's camera cannot see it, or the script's setting is not the scene image's | Script, for the camera, after checking the scene image |

## Scope of a repair

A set produced together keeps that limit: an unaffected group is not resubmitted. Carry a passed image forward only when it passed and its requirements and references are unchanged. A pixel diff cannot approve a failed or unreviewed image. A repair that does not change the image stays failed.

For a whole regeneration, revise the original inputs to the stage where the problem arose, and do not take the same model's last version as the base. A masked or cropped local repair may use any suitable model, including the one that made the image, under [images](../../mixreel-keyframes/references/images.md#when-a-frame-is-wrong).

When an accepted clip has a defect confined to one shot, regenerate only that shot. Where the endpoint supports frame conditioning, open the new request on the clip's own frame at that shot's start and ask for the minimum duration. Replace only the picture for that interval in the edit and keep the original clip's sound, so the score, dialogue timing, and cut grid continue. Check that the replacement matches the neighbouring shots.

After the repair, review the changed result against the same target, including the regions that should have stayed still. If the result is not better, revise the diagnosis before another paid attempt. Record findings and costs in the project folder. One project's result does not establish a general rule about a category, a style, or a model.

Do not close a review by switching vendor, adding an extra paid try, or rewriting the script. Those are new user decisions. A review-only request stops at the recommendation.
