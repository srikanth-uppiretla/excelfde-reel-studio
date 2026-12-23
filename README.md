# ExcelFDE Reel Studio

**Open an empty local folder in Codex and paste the prompt below.** Codex downloads the studio, installs the video tools, checks the seven examples and shows you the film 05 preview. No GitHub account or Git installation is required.

[One-page PDF](docs/Quick-Start.pdf) · [Copy the prompt](START-HERE.txt) · [Download the ZIP](https://github.com/srikanth-uppiretla/excelfde-reel-studio/archive/refs/heads/main.zip)

~~~text
Set up ExcelFDE Reel Studio in this empty folder. Download and extract
https://github.com/srikanth-uppiretla/excelfde-reel-studio/archive/refs/heads/main.zip
Open the extracted project, read AGENTS.md and follow the README.
Run the one-step setup for my computer. Fix setup errors and show me
the film 05 phone preview. Keep my work local. When I send a script,
make a new reel in the same style with fresh illustrations and upbeat
narration. Use my recording or an available authorized AI voice.
If neither is available, give me a preview and recording kit.
~~~

**Already downloaded?** Open the folder containing studio.py in Codex. Say “Read AGENTS.md, run the one-step setup and show me the film 05 phone preview.” Keep the whole project together, including the hidden .agents folder.

**For every new reel**, stay in that project and paste a new script or attach a text file. You can also give Codex a topic to write about. For a final recording, attach the audio and say “Finish this episode using my take, check it and give me the posting ZIP.” No need to install again.

![A fresh script about a 1970 date bug rendered with the shared studio](docs/new-script.png)

These frames come from the [workshop script](templates/workshop/Script.txt). To watch all seven example films, open reference/Watch all.html in the extracted folder.

## One-step setup for Codex

Run **one** of the commands below from the extracted project root. If you have an existing project, reuse it. Keep a working copy in a short, writable folder path. Internet is required for the initial downloads.

**Windows x64** · PowerShell or Command Prompt

~~~powershell
.\studio.cmd start
~~~

This launcher downloads portable [Python 3.12 from Astral](https://github.com/astral-sh/python-build-standalone/releases/tag/20261215) and [Node.js 24 with npm](https://nodejs.org/dist/v24.24.0/) into .tools. It verifies both archives by SHA-256 before extraction and uses them only within the launcher. It uses the Windows curl.exe, tar.exe and PowerShell utilities. No machine-wide PATH change is needed. Use the same launcher for every future command, for example `.\studio.cmd preview 08` or `.\studio.cmd build 08`. Do not mix the portable and manual Python environments in the same project.

**macOS or Linux** · Terminal

~~~sh
python3.12 studio.py start
~~~

First check for Python 3.12 with venv and Node.js 24 with npm. If missing, use the machine’s supported package manager or a user-local install with the permissions available. This path depends on platform wheels, Chrome or Chromium and codec support. The portable Windows x64 path is the tested one.

**What happens next** · The start command sets up the local environment, runs the test suite, checks the seven reference films and generates a preview of film 05. It installs Remotion, HyperFrames, GSAP, Playwright, FFmpeg and FFprobe. It tries Chrome and downloads Chromium when needed. Open the printed folder, inspect Phone preview.png and Grid preview.png, then show the user the phone preview. For a test with fresh words, follow the [workshop rehearsal](docs/new-script.md#run-the-workshop-rehearsal). Optional local transcription has its own [setup](docs/voice.md).

**Voice availability.** Each reference film has its finished dialogue, cues and mix. New words need your recording or a speech tool available to your Codex workspace. The original presenters’ private voice settings are excluded. The [voice guide](docs/voice.md) describes the delivery and pronunciation. You can make complete visual previews without voice access.

## What stays consistent

- The studio draws the actual ExcelFDE wordmark and icon, cream canvas, lime emphasis, mint diagrams, rounded dark outlines, Nunito Sans and Geist Mono. It uses the same 60 fps animation and caption system for every story.
- Choose from 19 scene types or let Codex add a subject-specific drawing using the shared primitives. Keep the illustrated problem recognizable until the viewer sees the solution. The [worked plan](templates/workshop/plan.json) shows exactly how this works.
- Use the corrected film 05 for the closing and the two-presenter direction. New invitations use **Explore ExcelFDE.** The visual closing also works when an exact script ends without an invitation.
- Final delivery includes a vertical 1080 × 1920 MP4, thumbnail, SRT and post copy. Review files are separate. A multi-reel delivery adds a local player. Nothing is posted.

![Seven reference covers](docs/covers.png)

## Manual setup for an existing Python and Node installation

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

## Keeping your projects local

To use Git with history, run `git clone https://github.com/srikanth-uppiretla/excelfde-reel-studio.git`. Open the cloned folder. The project includes its own [Codex instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md) and [local skill](https://learn.chatgpt.com/docs/build-skills). No global skill installation is needed. If the picker is unavailable, ask Codex to read the skill file directly.

The repository is public. Keep personal work local. Use `episodes/<ID>/` for editable projects, `build/<ID>/<version>/` for previews and single-film exports and `deliveries/` for collections. Those directories are ignored by Git. Back up your work separately. To give another editor a new episode, include its approved script, plan, storyboard, sources, post copy, reel.json and authorized final voice, plus any new drawing code or media. Remove raw takes, account files and private evidence. To share finished films, use the generated posting ZIP.
