# Producing an ExcelFDE reel

## Decide what the viewer can explain

Ask one question a beginner might say aloud. Finish the sentence “After this video, you can explain why …”. Pick a single object the audience can recognize immediately. A parcel, blue bag, desk ID or policy section works well. Write down what the audience sees before and after the change. Plan a second test that would catch the wrong rule.

For instance, an assistant claims a bag is available. The shelf count reads zero. Connect the inventory source. Test zero and three. Ask about the same bag again, show “Sold out” and leave the count visible. People can now explain why a polished demo needs current stock data. The example is illustrative.

## Choose a reference by problem

| Film | Question | Mechanism to reuse |
|---|---|---|
| [01](../examples/01/Storyboard.md) | What does an FDE do? | Two characters, one shipment, a time comparison, a team alert. |
| [02](../examples/02/Storyboard.md) | Can a demo see current stock? | A failed integration, two test cases and a corrected answer. |
| [03](../examples/03/Storyboard.md) | What comes after Python? | Trace a route typo and fix it before displaying the last free desk. |
| [04](../examples/04/Storyboard.md) | Where is work repeated? | Follow the same order ID from manual re-entry to one queue item. |
| [05](../examples/05/Storyboard.md) | Which policy can the assistant use? | Retrieve the evidence, check access, test a failure, cite the source. Use this closing. |
| [06](../examples/06/Storyboard.md) | What does a student build in 12 weeks? | Six stages, one illustrative desk lookup and a real public capstone crop. |
| [07](../examples/07/Storyboard.md) | What can I demonstrate? | A study room at capacity, a boundary bug and a two-case demo. |

Watch the closest example in [the reference player](../reference/Watch%20all.html). Read the matching reel.json, post and timed storyboard. Reuse its pacing and visual grammar. Choose an original story when the topic changes.

## Plan and record

1. Save a brief in the new episode folder. Record the audience, objective, user constraints, facts, fictional inputs and expected outputs. Verify course links using [the evidence notes](evidence.md).
2. Write two openings. Put A in the first paragraph of Script.txt, B in `alt`. Keep directions and phonetics out of spoken text. Use a single relevant invitation, normally “Explore ExcelFDE.” Avoid a logo introduction.
3. For this short series use about 60–85 words in 30–45 seconds. A slower teaching reel can run 45–60 seconds at about 100–125 words. Read it aloud. The final voice establishes timing. Explain technical terms by showing their effect. Prefer one thought per breath and ordinary English.
4. Save Storyboard.md with exact narration, subject, movements, emphasis, expected result, evidence and sound cue for each beat. Run `read` to make a local teleprompter. The first selector matches the script. Space toggles playback, Home resets and arrows adjust speed. Reopen after changing the script.
5. Follow [voice direction](voice.md). Keep the clean final narration alone in Voice.wav. Make a short cut list with source start, source end, edit start and reason. Keep the original in an ignored subfolder. Recheck acronyms, numbers, negations and the closing by ear.

## A practical pacing guide

| Part | Typical time | Visual decision |
|---|---|---|
| Hook | 0–4 s | Already show the problem. A person looks at a bad result or asks the question. |
| Gap | 4–12 s | Reveal the missing source, wrong input or repeated step. |
| Build | 12–25 s | Trace the record, reveal one check, show a failed case and correct it. |
| Proof | 25–33 s | Repeat the original input. Hold the changed result with its evidence. |
| Invitation | Last 3–6 s | One short takeaway, the approved ExcelFDE name and excelfde.com. |

These are editing guides. Align cuts to the actual voice. Keep a familiar object visible through the change. Give important results enough time to read twice. Use a prediction pause only when a viewer could reasonably answer.

## From script to movie

For pasted scripts and new stories use [the script workflow](new-script.md). Codex fills the visual plan, then runs `arrange`. Use the direct editing path below only if working on reel.json without a plan.

Run `new` with a fresh ID. Replace all starter fields. The starter shows a 21-second rehearsal for sequential retries, with no voice attached. Add a local check for each illustrated value. For example, try an on-time and a delayed estimate, or allow and deny access to the same file. See [the executable examples](../tests/teaching_cases.py). The renderer draws the supplied values. It cannot determine whether a business rule is sound.

Compile with `check`. Compare the source script to the transcript. Run `mix` and `preview`. Review the phone overlay, all caption starts and transitions, code and grid crop. Fix issues in the source files. Run `build` to export, verify and zip. Inspect the final result with [the checklist](verification.md).

## Changing a single part

Preserve approved work. Use a fresh project ID such as `08-v02` and keep the original number for a revision. Copy the authoring files and final voice into the new episode folder. A revision of a bundled example can start with its Voice.flac. For a cover revision keep the old movie and run cover alone. For a text-only request edit only the text. If a narrator changes a word, check the script, voice edit, timed subtitles, on-screen labels, storyboard and post. Revisit only the affected visual or sound choices.

Film 05 demonstrates the brand correction. The presenter’s line from film 02 at 35.12–39.00 seconds was placed at 35.27 seconds, with short fades in the silence. The on-screen call starts at 35.433 seconds. The ExcelFDE highlight starts at 35.95. The timing and all other films were preserved. The repository ships the final edit.
