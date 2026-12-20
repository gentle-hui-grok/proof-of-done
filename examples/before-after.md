# Before / after: real failures this skill exists to prevent

These happened to us, in production, to a real user. The skill is the scar tissue.

## 1. The video that was still a slideshow
**Before:** Agent regenerated two text-card videos as cinematic films, overwrote the
same filenames, and reported "done — real film now". The user's player previewed the
new human thumbnail but played the cached old slideshow. User: *"the preview hv human,
y the video still like ppt"*
**With proof-of-done:** redo gets a fresh filename (checklist: video), frames extracted
from the exact delivered file, and the report cites them. Cache trap designed out.

## 2. Cantonese voiceover that was Mandarin
**Before:** Agent set TTS language to `yue`, never listened, claimed "Cantonese
voiceover". The voice list had no Cantonese voice; it read the script in Mandarin.
User caught it in five seconds: *"but y still in mandarin"*
**With proof-of-done:** speech language is a claim; claims need checks. Transcribe a
sample or listen before reporting — or state "language unverified". The fallback
(no voice + big subtitles) would have shipped first time.

## 3. The seal in the wrong corner
**Before:** A greeting-card image shipped with the artist seal misplaced and the
painting shrunk into a narrow band. User: *"Picture too narrow, the 印章走位"*
**With proof-of-done:** image checklist — view the final file, read every character,
check seal position and frame fill — before sending, not after the complaint.

## 4. "Added" that was only planned
**Before:** Asked whether a feature was in the design, the honest answer was "it was
in my plan and caption, not in the picture". The user had to ask because he couldn't tell.
**With proof-of-done:** outcome claims are checked against the artifact, not the plan.
If it's not in the file, the message says "planned, not yet in" — unprompted.

## The pattern
Every case: the work was *mostly* done, the report said *fully* done, and the user
became the QA department. Proof-of-done moves QA back to the agent, where it belongs.
