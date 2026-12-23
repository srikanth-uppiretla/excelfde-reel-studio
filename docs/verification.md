# Review and troubleshooting

## Acceptance checks

| Stage | Automatic check | Editor review |
|---|---|---|
| setup and doctor | Browser launch, FFmpeg and FFprobe versions, synthetic cases, SHA-256 of each original MP4 and matching reference SRT | Confirm seven playable films in reference/Watch all.html. |
| check | Shot arguments and order, timing, hook, cover index, caption text against Script.txt and ExcelFDE closing for new work | Verify public claims, example outcomes and usefulness of the hook. |
| read and preview | Load local fonts and assets, seek forward and backward, render cue and scene samples, compare prompter to the script | Check every beat, text fit, subtitle breaks, emphasis, spacing, wordmark, phone overlay and grid crop. |
| mix | Decode and lay out audio, reject silent or overlong takes, measure new mixes | Listen for missing words, breaths, overlaps, room changes and distracting cues. |
| build | Check every encoded segment, assemble fast-start H.264 and AAC, run verify | Watch the full export at normal speed and a phone-sized view. |
| verify | Full decode, duration, frame count, color metadata, loudness, peak, alignment, wordmark, SRT and final contact sheet | Confirm the time and meaning of each animation against the words. |
| share | Recheck master hashes and compare packaged files with the sources | Extract in a separate folder. Open Watch all.html, select each film and check automatic advance. |

The target is 1080 × 1920 square-pixel portrait, H.264 yuv420p, 60 fps, BT.709, stereo AAC at 48 kHz and 256 kb/s. The accepted loudness window is within 0.8 LU of −16 with a true peak of −2 dBTP or lower. Audio and video durations must differ by less than 30 ms. Six signal samples compare decoded audio with Mix.wav at 12 kHz. Silent windows are skipped. The lag threshold is 200 samples, about one video frame. This tests mux alignment. It cannot certify speech accuracy, timing of meaning, or caption placement. The logo test compares the fixed header crop on every decoded frame to the source with a minimum normalized correlation above 0.92.

## Outputs

Each command prints the current build directory. Input changes create another hash under build/ID. Use the actual directory printed by the tool. A different browser or encoder can change pixels or compressed bytes. Use the supplied reference MP4 if you need that exact original. The hash is based on the input files, local engine, assets and npm lockfile. It does not include the browser binary or environment settings. To compare two runtimes, use separate clean checkouts.

- Script.txt, Alternate opening.txt and Teleprompter.html are recording aids. Open the HTML directly. Test play, pause, restart, speed and font size.
- Frames.jpg and Phone preview.png show generated drawings. Inspect individual review PNGs when small text is hard to read.
- thumbnail.png is the cover. Grid preview.png is the 195 × 260 center crop. Viewer mockup.png contains simulated interface regions on top of sampled final frames. Actual platform controls can vary.
- Export.jpg and Checks.json document the encoded film. Review images stay out of distribution.
- The per-film ZIP contains exactly the MP4, thumbnail, post copy and SRT. The series ZIP adds an offline HTML player and groups posting assets by episode number. Both keep raw media, account information and sources local.

## Common fixes

| Symptom | Action |
|---|---|
| Python is missing or points to a store shortcut | Use the Windows Python launcher with -3.12, or python3.12 on macOS and Linux. Confirm the interpreter can create a virtual environment. |
| npm or node missing | Install Node.js 24 with npm. Restart the terminal and run setup again. |
| No matching wheels | Use a supported 64-bit platform with Python 3.12. On Linux, Chromium may require system libraries. Read the Playwright launch error before installing anything system-wide. |
| Browser missing | Run setup. It tries Chrome then installs Playwright Chromium locally if needed. Set REEL_BROWSER to chromium to select that browser explicitly. |
| Encoder or probe unavailable | Set REEL_FFMPEG or REEL_FFPROBE to a compatible local executable and rerun doctor. FFmpeg needs libx264, AAC, loudnorm, alimiter and h264_metadata. |
| Export interrupted | Rerun build with identical input. Completed six-second blocks are reused. Partial blocks are encoded again. Lower REEL_JOBS to 1 on a small computer. |
| Audio exceeds duration | Edit the take or increase seconds, then retime cues and preview. Preserve the final syllable. |
| Captions disagree | Verify punctuation, apostrophes, hyphens, text and case in both Script.txt and reel.json. A vertical bar is a line break. |
| Blank site illustration | Use a public capture after the reveal finishes. Confirm the source dimensions, context and crop. |
| Film does not play from the ZIP | Extract the whole directory. Keep Watch all.html together with its MP4s and Posting files. Open an MP4 directly if a mobile browser restricts local HTML playback. |
| Build looks stale | Confirm the ID, input hash and selected folder. Never edit generated files to fix a problem. Work in a new revision. |

The optional English transcription model, alternate operating systems and audio tools in another workspace require their own checks. No external publishing step is part of this workflow.
