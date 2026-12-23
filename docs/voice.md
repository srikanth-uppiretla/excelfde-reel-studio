# Directing and editing the two presenters

## What travels with this repository

Each example includes the edited studio dialogue in Voice.flac, quiet effects in Cues.flac and the approved mix in Mix.flac. They are lossless versions of the final stems. The examples can render offline after setup. Separate raw speaker takes and private continuation files are excluded. There is no personal voice recording, cloning model, cloud credential or entitlement here.

For a new script use the friend’s recording or an authorized voice service in their own workspace. The CLI edits and mixes local files. It does not generate speech. Availability, identity and delivery of fresh AI speech depend on that workspace. An identical cast cannot be guaranteed from text. Do not feed the example tracks into a cloning service.

## Casting notes for Codex

Listen to 00:00–00:13 and 00:31–00:39 of the corrected film 05. The student opens the question with energy and curiosity. The engineer replies to that exact question and carries the explanation. Both sound close to the microphone with a similar noise floor. Watch the spoken handoff just before six seconds. Use the same two choices across a batch. Keep any account-specific selections private to the editor’s workspace.

Suggested performance direction for an authorized audio tool

> Speak to one student who has just made their first app. Start brightly, as if you have found something interesting together. Give the question a small lift. Answer with a smile and a calm, confident explanation. Leave a short pause before the result. Say the final invitation clearly. Keep the sound dry, close and free of music.

For a voice tool with separate speakers, prepare exact lines and timed turns. Audition likely voices in the friend’s own account and follow that tool’s permission and saving rules. Keep filenames, IDs and alternate takes outside the share folder. Do not promise that saving this Git project saves voices. When recording a human, keep the natural pace and clear breaths. Never synthesize a replacement for their voice without authorization.

| Written | Suggested pronunciation |
|---|---|
| ExcelFDE | Excel, eff dee ee. Give the last ee a full ending. |
| FDE | eff dee ee |
| API / APIs | ay pee eye / ay pee eyes |
| AI | ay eye |
| SQL | ess cue ell |
| Python | PIE-thon |
| excelfde.com | Excel eff dee ee dot com |

Use the phonetic form only to guide the recording. Keep ExcelFDE in the actual script and subtitles. Listen for missing consonants in F D E, especially when another acronym follows. Check 01, 04, 05 and 07 for examples of repaired endings.

## Timing workflow

1. Listen to the complete source. Select the cleanest complete delivery of each line. Keep raw takes in an ignored folder. Trim interruptions at natural pauses, apply short fades in silence and preserve the speaker’s phrasing. Save a cut list in the episode.
2. Place one final dialogue track called Voice.wav, Voice.flac, Voice.mp3 or Voice.m4a directly beside reel.json. Prefer PCM WAV at 48 kHz. The timestamps start at the beginning of that file. Keep the room quiet and leave about half a second at the end.
3. Set seconds high enough to fit the take. Run mix. It preserves the input, prepares stereo at 48 kHz, applies a 68 Hz high-pass filter and gentle compression, places quiet effects at the specified times and adjusts the mix toward −16.1 LUFS. Extra time becomes silence. Overlong takes fail. Listen to the processed track before finalizing.
4. Optional local word timings use `.venv/Scripts/python.exe -m pip install -r requirements-words.txt` on Windows or `.venv/bin/python -m pip install -r requirements-words.txt` on macOS and Linux. Then run `studio.py words 08` after mix. The first call downloads the English base model into .models. The transcription runs locally on CPU. The output words-draft.json is a timing aid. It never rewrites captions.
5. Set every caption start, word emphasis and scene start against the cleaned recording. Review titles and all negations, numbers, names and acronyms by ear. Line up movements with the relevant noun or verb. Preview again after edits. Always listen to the finished MP4 in full.

## Effects

Use tap for a key appearing, connect for a completed path and confirm for a tested result. The onset time is in seconds. A sound near −28 dB peak is a useful starting point. Leave most moments quiet. No music by default. Existing films use their original final mixes. New edits are remixed and measured. A new mix can sound slightly different from its archived reference.
