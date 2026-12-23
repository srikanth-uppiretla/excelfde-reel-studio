# ExcelFDE Reel Studio

**Paste a new script into Codex.** Codex plans the shots and uses the same logo, typography, illustrations, motion, captions, sound cues and cover layout as the original seven reels. You can also start with a topic or add a voice recording.

![A fresh script about a 1970 date bug rendered with the shared studio](docs/new-script.png)

These four frames come from the [workshop script](templates/workshop/Script.txt). The date, unit conversion and code are specific to this story. The same renderer makes [all seven original films](reference/Watch%20all.html).

## Start here

1. Extract the entire ZIP. Open the **excelfde-reel-studio** folder containing this README in Codex. Keep the hidden `.agents` folder. The ZIP works without Git.
2. Have [Python 3.12](https://www.python.org/downloads/) and [Node.js 24 with npm](https://nodejs.org/en/download) available. The first setup needs internet for dependencies. Codex can check the installation for you.
3. Start a new chat in this folder and paste the following message with your script. You can attach a text file instead.

~~~text
Read AGENTS.md and use the excelfde-reels skill. Set up and test this studio if needed.
Make a new ExcelFDE reel from the script below. Preserve my words. Use the same
style as film 05, with new illustrations that explain this specific story.
Handle the storyboard, timing, captions, cover, phone checks and export yourself.
Use the attached narration or an available authorized AI voice with an upbeat,
encouraging delivery. If neither is available, give me the recording kit and preview.
Keep everything local.

[Paste my script here]
~~~

**For the next reel**, just write “New ExcelFDE reel” and paste the next script. For a topic only, ask Codex to write the script first. For a recording, say “Here is the final take for episode 08. Finish the edit and check the export.” For several scripts, ask for a numbered series and a single offline playlist ZIP.

**Voice availability.** Each reference film has its finished dialogue, cues and mix. New words need your recording or a speech tool available to your Codex workspace. The original presenters’ private voice settings are excluded. The [voice guide](docs/voice.md) describes the delivery and pronunciation. You can make complete visual previews without voice access.

## What stays consistent

- The studio draws the actual ExcelFDE wordmark and icon, cream canvas, lime emphasis, mint diagrams, rounded dark outlines, Nunito Sans and Geist Mono. It uses the same 60 fps animation and caption system for every story.
- Choose from 19 scene types or let Codex add a subject-specific drawing using the shared primitives. Keep the illustrated problem recognizable until the viewer sees the solution. The [worked plan](templates/workshop/plan.json) shows exactly how this works.
- Use the corrected film 05 for the closing and the two-presenter direction. New invitations use **Explore ExcelFDE.** The visual closing also works when an exact script ends without an invitation.
- Final delivery includes a vertical 1080 × 1920 MP4, thumbnail, SRT and post copy. Review files are separate. A multi-reel delivery adds a local player. Nothing is posted.

![Seven reference covers](docs/covers.png)

## Setup and self-test for Codex

Run at the repository root. On macOS or Linux substitute `python3.12` for `py -3.12`. Windows with Python 3.12, Node 24 and Chrome is the tested environment. Other systems depend on platform wheels, Chromium and codec binaries. Setup creates a local virtual environment, installs the locked Node packages and pinned Python dependencies, checks a browser and downloads Chromium if needed. FFmpeg and FFprobe are resolved locally.

~~~powershell
py -3.12 studio.py setup
py -3.12 studio.py test
py -3.12 studio.py preview 05
~~~

Open the printed folder and inspect `Phone preview.png` and `Grid preview.png`. To exercise the encoder and verifier, run `py -3.12 studio.py build 05`. This uses the approved dialogue. The original master remains in reference/. To try a completely new script, follow the [workshop rehearsal](docs/new-script.md#run-the-workshop-rehearsal).

| I need to… | Read |
|---|---|
| Give Codex a different script | [Script to storyboard and render](docs/new-script.md) |
| Write a story from a topic | [Hook, pacing, proof, revisions and seven examples](docs/production.md) |
| Match the animation or add a drawing | [Colors, coordinates, motion, scene arguments and extension guide](docs/scene-catalog.md) |
| Direct the hosts or use my recording | [Voice, edit, alignment and mixing](docs/voice.md) |
| Check a claim or asset | [Sources, examples, rights and font notices](docs/evidence.md) |
| Deliver a film or troubleshoot | [Quality checks and fixes](docs/verification.md) |
| Understand how Codex is guided | [Project instructions](AGENTS.md) and [repository skill](.agents/skills/excelfde-reels/SKILL.md) |

## Storage and private sharing

The Git bundle contains the history. To use it instead of the ZIP, put it in a new directory and run `git clone excelfde-reel-studio.bundle excelfde-reel-studio`. Open the cloned folder. The project includes its own [Codex instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md) and [local skill](https://learn.chatgpt.com/docs/build-skills). No global skill installation is needed. If the picker is unavailable, ask Codex to read the skill file directly.

Keep the studio private. Use `episodes/<ID>/` for editable projects, `build/<ID>/<version>/` for previews and single-film exports and `deliveries/` for collections. Those directories are ignored by Git. Back up your work separately. To give another editor a new episode, include its approved script, plan, storyboard, sources, post copy, reel.json and authorized final voice, plus any new drawing code or media. Remove raw takes, account files and private evidence. To share finished films, use the generated posting ZIP.
