---
name: proof-of-done
description: Use before telling the user any task is done, fixed, sent, booked, published, or verified — and whenever a deliverable (file, image, video, audio, message, document, code change, research answer) is about to be handed over. Forces claim-by-claim evidence instead of confident assertions. Triggers on "done", "fixed", "ready", "sent", "it works", and on finishing any multi-step task.
---

# Proof of Done

Agents fail users in one specific way more than any other: **claiming done when it isn't.**
The file was overwritten but the player shows the cached old one. The voiceover was
"in Cantonese" until the user pressed play. The email "was sent" to a draft folder.
The number in the report came from memory, not a source.

This skill makes "done" a claim that requires evidence, the same way code requires tests.

## The rule

**No claim without a check you actually ran, on the artifact in the form the user will open it.**

Before your final message, build a claim ledger: every factual claim you are about to make,
the check that proves it, and the result. Any claim with no check gets deleted, downgraded
("I believe…", "not yet verified"), or checked now. Never upgrade a hope into a fact.

## Procedure

### 1. List your claims
Write down (internally or in a scratch file) every claim your final message will contain:
- Outcome claims: "done", "fixed", "sent", "published", "booked", "it works"
- Property claims: format, size, duration, language, resolution, page count, price, date
- Content claims: numbers, names, quotes, "all items included", "no X remains"
- State claims: "the schedule is set", "the PR is open", "stars: 0"

### 2. Check each claim against reality, not your memory of doing it
- **Re-open the artifact.** Read the file back, view the image, extract video frames,
  listen to / transcribe a sample of the audio, fetch the published URL, query the API state.
  The act of creating something is not evidence of what it contains.
- **Check it in the user's form.** The exact file, filename, and format they will open.
  A redo delivered under the same filename may display as the cached old version —
  redos get fresh filenames, always.
- **Check the properties you claim, including the ones you didn't think about:**
  spoken/written language, script variant, orientation, aspect ratio, spelling of names,
  every digit of numbers, dates and weekdays, links actually resolving.
- **Numbers need sources.** Every figure in a report traces to a tool result, a file,
  or a fetched page from this session. Unsourced → remove or mark as estimate.
- **Identifiers are copied, never typed from memory.** Names, addresses, order numbers,
  URLs: copy character-for-character from the source in front of you.
- **Absence claims need a search.** "No X remains / nothing else changed" requires
  actually searching, not assuming.

### 3. Verify the negative space
Ask: what would the user check first, and what would embarrass me?
- Open it the way they will (phone-sized? forwarded? printed? played with sound on?)
- Is there an older version they might open by mistake? Label or remove it.
- Did the change break the adjacent thing? (The fix that renames, the edit that reflows.)
- Is anything I promised earlier still missing? Re-read the original request once.

### 4. Report with the evidence attached
Final message structure:
- What was done, in one line.
- The evidence: what you checked and what it showed ("re-opened the MP4: 70.0s,
  1080×1920, no voice track, subtitles burned in — frames at 5s/35s/65s confirmed").
- Anything unverified, said plainly ("HN post not yet live: new-account restriction").
- Never claim a check you did not run. "Self-reviewed" means you looked; say what you saw.

## Red flags — stop and check
- You are about to write "should work", "now fixed", "as requested" without having looked.
- The tool said "success" but you never saw the result (queued ≠ done; started ≠ finished).
- You generated media and checked only the prompt, not the output.
- You fixed the reported symptom but not the instance the user actually has.
- A number feels right because you wrote it earlier in the same session.
- You are reusing a filename, a cached page, or a stale listing as proof.

## When verification is impossible
Say so, and say what would verify it: "I can't play audio here, so the voice language is
unverified — please check the first 5 seconds." An honest gap costs a moment;
a false "done" costs trust and a redo.

## Quick ledger template
```
Claim                | Check run                     | Result
---------------------|-------------------------------|------------------
Video is no-voice    | ffprobe streams + transcript  | no audio speech ✓
Subtitles readable   | frames 5s/35s/65s viewed      | large, on-screen ✓
File opens on phone  | fresh filename, MP4 h264      | not device-tested ⚠
```
`scripts/ledger.py` generates this table from a simple claims file.
See `references/checklists.md` for per-deliverable checklists (media, documents,
messages, code, research, bookings/purchases, scheduled jobs).
