# From a different script to a finished reel

The creator supplies words. Codex acts as editor. The importer provides a first timing estimate. **Codex chooses what the viewer sees, checks it and edits the plan.** A creator should never need to hand-author scene arrays. Use the same process for every new topic.

## Run the workshop rehearsal

This is a self-contained practice edit with an already completed plan. Use a fresh ID. On macOS and Linux substitute `python3.12` for `py -3.12`. Run setup first.

~~~powershell
py -3.12 studio.py script 09 templates/workshop/Script.txt
Copy-Item templates/workshop/plan.json episodes/09/plan.json
py -3.12 studio.py arrange 09
py -3.12 studio.py check 09
py -3.12 studio.py preview 09
~~~

On macOS or Linux use `cp templates/workshop/plan.json episodes/09/plan.json` for the copy step. Expect 8 scenes, 13 captions and a 31-second draft. Open the generated storyboard and the preview folder printed by the last command. No voice is required for this exercise. These are sample frames from the preview.

![Workshop date bug, conversion, code and corrected calendar](new-script.png)

## Create an original episode

1. **Keep the input.** Pick the next unused ID. Save the original message or attached file under `private/`. Save only spoken English in `private/Script.txt` as UTF-8. Put the opening in its own paragraph. Keep speaker labels, timestamps, phonetic directions and editing notes on a separate cue sheet. Preserve punctuation and names. A literal vertical bar is reserved for caption breaks. For an exact script that needs such a character, resolve how to say it with the author. Never silently change what they asked to say.
2. **Import.** Run `py -3.12 studio.py script 08 private/Script.txt`. This copies the input to `episodes/08/Original.txt`, creates a working Script.txt and drafts plan.json. The importer starts from about 2.35 words per second plus a pause. It proposes breaks, emphasis and timing only. It refuses to overwrite an existing ID. Use the existing project when continuing a take.
3. **Choose the visual problem.** Read the complete script. Identify the main object, what is wrong, the intervention, and the proof. Follow it through the story. For a concept with no bug, show a concrete question and answer it with an example. Check [sources](evidence.md) and test the data. Use the [production guide](production.md) to choose one close reference. Do not copy its subject-specific claims, numbers or closing by accident.
4. **Complete the plan yourself.** Fill every blank field and select a drawing for the first beat and each meaningful change. Keep the shot across a new caption when the same object is still teaching. Use [the scene catalog](scene-catalog.md). For new subject matter design a drawing with the same primitives, margins, line weights, type and clock. Do not force an unrelated bag, parcel or code panel into a new topic. Keep custom work in the central illustration layer. Never render a full frame as a flat replacement for the shared layout.
5. **Compile.** Run `py -3.12 studio.py arrange 08`. This verifies the plan against Script.txt and writes reel.json, Storyboard.md, Sources.md and Post caption.txt. With a plan, these files are generated. Edit the plan and repeat arrange after any change. Keep extra evidence in a separate file. Run `py -3.12 studio.py preview 08`. Inspect the prompter, contact sheet, individual review frames and phone crop. Correct cramped writing and confusing cuts at the source.
6. **Align.** Follow [the voice guide](voice.md). For a recording handoff return Script.txt, Alternate opening.txt, Teleprompter.html, Storyboard.md and the preview. For a finished film use a matching recording or authorized voice tool. Save a single final Voice.wav in the episode root. Update the beat starts, emphasis, duration, holds and sound hits from the take. Run arrange again. Avoid stretching the voice to fit a draft.
7. **Finish.** Run the commands below for the same ID. Each input change creates a different build path. Review the current preview before building. Follow [verification](verification.md) and return links to the clean export, ZIP, companion files and editable folder. Use a fresh delivery name.

~~~powershell
py -3.12 studio.py arrange 08
py -3.12 studio.py check 08
py -3.12 studio.py mix 08
py -3.12 studio.py preview 08
py -3.12 studio.py build 08
py -3.12 studio.py verify 08
py -3.12 studio.py share MySeries 08
~~~

Append more verified IDs in viewing order to the share command. For a new episode needing only a cover, run `py -3.12 studio.py cover 08` on its compiled project.

## How to edit plan.json

The [complete workshop plan](../templates/workshop/plan.json) is a reference for structure. Choose your own content. See the [schema](scene-catalog.md) for all scene arguments. Times are absolute seconds.

| Field | Editorial rule |
|---|---|
| number, title | Use an integer from 1 to 9999 and a clean filename-safe title up to 85 characters. |
| hook, cover | Write two short cover lines divided by a vertical bar. Count only beats with a shot from zero when choosing the cover. Skip the closing. |
| alt, goal | Supply a different spoken opening and one thing the viewer can explain. The script remains the recommended take. |
| seconds | Include a short tail. Round up to a whole 60 fps frame. Supported length is 3–180 seconds. Split a longer brief into a series with the creator’s agreement. |
| end, chapter | Use up to three lines divided by vertical bars and a compact topic label. The final line receives lime emphasis. ExcelFDE and the URL are drawn separately. |
| post, evidence | Write a short standalone caption and record dated sources plus what was simulated and tested. Keep private details out. |
| roadmap | Omit for illustrations. Enable only for the verified program treatment. |
| beats | One item per caption, in order. Split or merge to match natural speech. At least two beats are required for an opening and closing. |

~~~json
{
  "at": 11.79,
  "say": "One second is a|thousand milliseconds.",
  "focus": 4,
  "on": 13.43,
  "shot": ["Same duration", "compare", "Seconds", "1", "Milliseconds", "1,000", "Same duration"],
  "action": "Show the conversion factor.",
  "sound": [12.2, "connect", -31]
}
~~~

- `at` starts the caption. Start the first shot at zero. `say` must match the spoken script after joining lines. Use a maximum of two lines, each up to 36 characters. Prefer shorter phrases. Use `until` only to leave silence before the next caption.
- `focus` counts words from zero across both lines. Here word 4 is “thousand”. `on` is the moment the narrator reaches that word. It must fall within the caption. Recheck automatic guesses.
- `shot` is the heading, drawing type and its parameters. The importer provides a blank shot. Set the first one explicitly. Use null to hold the previous shot. The final new drawing must be an end scene, for example `["Explore ExcelFDE","end","APIs   /   Debugging"]`. Reserve enough time for the URL even if the script has no spoken brand line.
- `action` describes the movement for the storyboard. Optional `sound` uses the exact hit time, a cue name and gain in dB. Use a few quiet hits at useful changes. No background music.

## Why this example works

A single workshop date looks wrong. The time travels successfully from server to app, so a failed network link would tell the wrong story. Show seconds and milliseconds side by side, convert the value, then return to the same calendar. The [test](../tests/test_scripts.py) runs JavaScript Date with 1798761600 and the same value times 1000. UTC keeps the answer independent of the editor’s time zone. The tests also check that the importer preserves words and that an exact script can end without an extra spoken invitation. Use a similarly small executable check for each future illustration.
