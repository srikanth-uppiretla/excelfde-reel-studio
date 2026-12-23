# Drawing, timing and scene reference

## Identity and safe regions

The master is 1080 × 1920. Use a single 60 fps clock. The page composition includes the official 687:192 wordmark, square icon and locally supplied fonts. Preserve the wordmark aspect ratio, orientation, transparency, colors and clear space. Give it at least half its height on each side as a production convention. Teal belongs primarily to the mark. Use a lime highlight for the point the audience should remember.

| Element | Implementation |
|---|---|
| Background | Warm cream #FBF7EE, ink #171B20, stone #E2DBCF, slate #6B6E70 |
| Focus and support | Lime #C7FF2E, mint #BDE9DC, supporting teal #007C67 |
| Typeface | Nunito Sans, heavy headings and medium-bold captions. Geist Mono for technical values. |
| Header | Wordmark 336 px wide at center (282, 284). Context right-aligned at x 905. Progress line y 370. |
| Story | Center x 511. Titles at y 513 or y 468 and 559. Main illustration around y 680–1200. |
| Captions | Center around y 1350 with 82 px leading. Begin at 61 px, fit within 768 px. One or two lines. |
| Reserved zones | Keep important elements below y 215, above y 1500 and to the left of x 932 where viewer controls appear. |
| Cover | Center x 540. The 3:4 profile crop retains y 240 to 1680 and is reviewed at 195 × 260. |

Avoid forcing long labels into small boxes. Shorten text before shrinking type. A positive outcome should be legible from a word, shape or checkmark. Never rely on color alone. Reuse an incoming object so the viewer follows the same record.

## Authoring file

Start from [the working starter](../templates/starter/reel.json) or [the corrected production edit](../examples/05/reel.json). JSON uses seconds. The compiler snaps cues to frames and scene switches happen on the first frame at or after their timestamp.

| Key | Meaning |
|---|---|
| number, title | Positive episode number and filename-safe title. Use the actual question mark in the hook. |
| hook | Two cover lines separated by a vertical bar. |
| alt | Alternate first paragraph for the local prompter. |
| goal | What a viewer should be able to explain. |
| seconds | End of the timeline including the tail. Use a multiple of 1/60 between 3 and 180 seconds. |
| cover | Zero-based index of the scene to draw 1.6 seconds into its action. Select a broad, legible shot. |
| end | One to three short closing lines. The final line receives lime emphasis. |
| brand, chapter | ExcelFDE and a short topic for the end card. |
| roadmap | Set true only when using the verified course treatment. It changes the header for desk, road and map. |
| originalPace | Keep false. Film 01 uses the original slower code reveal. |
| scenes, captions, sounds | Ordered arrays. Use the layouts below. |

### Scene rows

Each row holds start seconds, heading, kind and positional strings. The first scene starts at 0. A heading may contain one vertical bar for two lines. The final scene uses `end`. A typical scene needs two to four seconds. The 0.3-second compiler minimum is a technical floor.

~~~json
[
  [0, "In the library…", "duo", "Is desk B4 free?"],
  [3, "Find the bug", "code", "API  /  PATH", "/desk/B4    404", "/desks/B4   200"],
  [7, "One free desk", "seats", "B4", "Free", "3 of 4 taken"],
  [10, "Explore ExcelFDE", "end", "Python   /   APIs"]
]
~~~

| Kind | Arguments after kind | Behavior and constraints |
|---|---|---|
| calendar | short date, large year, note, state | Reuse the same tear-off page before and after the fix. Use off for the issue or ok for a solved date. |
| compare | left label, left value, right label, right value, takeaway | Reveals the second value and a checked takeaway. Use a valid equivalence or action. |
| route | left, center, right, result, state | Uses the flow symbols below with your own result. Use ok for a working connection or off for broken links. |
| desk | chip 1, chip 2, chip 3 | Student, laptop and three tool labels. Keep chips short. |
| duo | one short question | Customer and engineer. A single speech balloon stays above both heads. |
| stock | count, status | Blue bag and count. Use ? for a missing connection. |
| parcel | clock, detail, status | Parcel 104. 4:00 PM is the initial due time. Adapt the drawing if the record changes. |
| code | language or context, first line, second line | Ink panel. Line two reveals through a mask. Prefer 20 characters or fewer per line. |
| flow | left, center, right, optionally "off" | Three linked symbols. Off draws broken links. See mapping below. |
| chat | question, answer, source | A short thinking beat precedes the answer. Keep question under about 30 characters and include an actual source label or identify sample data. |
| docs | first file, second file, third file | Magnifier selects the first document. |
| doc | document ID, evidence sentence, interpretation | A source line receives lime emphasis. |
| tests | test name, first input and result, second input and result | Separate each input and result with a vertical bar. A checkmark means the test met its expectation, including a blocked request. |
| order | status, source ID, target ID | “Copy by hand” or “Typed twice” types the target. Other states move the chip into the queue. Use a three-character ID. |
| seats | B4 or R1, status, count label | Four desks or numbered room seats. Exact “Free” highlights the last seat. |
| tutorial | action | “Watch next” plays. Other labels show pause. |
| map | descriptive note | Six fixed stage labels. The note stays in the storyboard. Check current stage names before use. |
| road | descriptive note | Draws a specific image crop for the Week 12 capstone. See evidence notes before changing the capture. |
| end | short skills line | Uses the icon, end headline, skills, brand, domain and active captions. The scene heading stays in editorial data. |

Flow symbols use exact labels. AI, Chat, Reply and Answer show a robot. Data, Stock, Count and 104 draw a database. Guide, Files, Queue and Order draw a document. App and In transit show a phone. Test, Check and Access show a tick. Cloud, Trigger and Deploy show a cloud. Bag is a product. API is a brace pair. Other labels use the code symbol. The status phrase also depends on the left and right labels in `flow()`. Check the message when changing either label. Use a new drawing if the built-in result would mislead.

### Caption rows

~~~json
[35.43333, "Explore ExcelFDE.", 1, 35.95, 39.38333]
~~~

Fields are start time, caption text, zero-based emphasis word, emphasis onset and optional end time. Use a vertical bar to break a line. Count words across both lines from zero. The end defaults to the next start or the film end. Set an earlier end to leave a gap. The text must match Script.txt after whitespace normalization, including punctuation. If an acronym is spelled out in the voice prompt, keep the brand in its written form here. Avoid highlighting filler words.

### Sound rows

~~~json
[21.99, "confirm", -28]
~~~

Fields are event time, sound name and peak gain in dB. Use tap, connect or confirm. The mixer keeps the lead-in before each effect. The reference mixes already contain these events.

## Adding a new illustration

Inspect [scene.js](../engine/scene.js). Use the existing drawing primitives and save/restore transforms with group. Write a deterministic drawing function, register its name in types and set the argument count in ARGS in [project.py](../engine/project.py). Use `a` for the scene start, `u` for elapsed seconds, `t` for absolute seconds, `e(a+offset,duration)` for eased progress, and `pop(a+offset)` for spring progress. The motion arrays come from Remotion and the paused GSAP timeline is driven through HyperFrames renderSeek. Do not rely on wall time, random values or previous frames. Verify by stepping backward and forward. Preserve the header and subtitle layers. Add an executable case for any computed result, update this table and inspect the first, midpoint and last frame on a phone.
