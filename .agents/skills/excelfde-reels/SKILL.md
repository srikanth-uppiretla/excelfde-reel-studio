---
name: excelfde-reels
description: Produce, revise, preview, verify and package ExcelFDE educational reels using the local branded animation studio. Use for an ExcelFDE topic, script, voice take, storyboard, reel cover, or series handoff.
---

# ExcelFDE production

Run the studio from the repository root, three levels above this file. Resolve the host Python launcher from README.md. Work autonomously through the requested stage. Run the existing renderer and inspect the outputs.

1. For a first install, run setup, test and preview 05. For a new topic, read docs/production.md and docs/evidence.md. Check for supplied recordings and brand materials. Review examples/05 and its reference movie for the current closing. Match a closer subject from the other six examples when useful.
2. Read docs/new-script.md and docs/scene-catalog.md. Save clean narration privately. Run `studio.py script 08 private/Script.txt` with an unused ID. Complete plan.json yourself using templates/workshop/plan.json as a worked example. Choose original, relevant drawings and extend the library when needed. Preserve the shared layout, motion, typography, captions, sound palette and closing. Test the example locally and add dated evidence. Run `studio.py arrange 08` and inspect the generated storyboard. Repeat arrange after retiming the plan. Use new only for direct reel.json editing.
3. Use the user's exact script if given. Otherwise recommend opening A, supply a distinct B and write an easy spoken script. Run read and check the local teleprompter. If the user wants to record, stop with the script, prompter and storyboard until the final take arrives.
4. For a finished-video request with AI presenters, follow docs/voice.md and use an available authorized audio tool if permitted. Use the approved voices in that workspace when available. Do not impersonate a person. If there is no usable narration route, complete the recording handoff and identify what is missing. Never represent a silent preview as final.
5. For a final take, listen to the whole recording, keep clean lines, edit breaths carefully, save an edit map, align the captions and scene changes, then run check, mix and preview. Verify the scene sheet, phone view, grid crop and proper nouns. If timing or content changes, preview the new version. Run build and inspect the finished MP4, Viewer mockup.png, Export.jpg and Checks.json. See docs/verification.md.
6. For revisions copy the source to a fresh episode ID, leaving the number in reel.json unchanged when appropriate. Keep the requested scope. For a cover use cover only, for text supply the text. For series exports use share with a fresh name and verified IDs in viewing order. Keep local working media out of the posting ZIP.

If the skill is opened separately, the renderer and assets are required. Open the complete repository in Codex.
