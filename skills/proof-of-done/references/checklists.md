# Per-deliverable verification checklists

Run the relevant list before claiming done. Tick only what you actually checked.

## Generated image
- [ ] Viewed the final file (not the prompt, not a thumbnail of an earlier version)
- [ ] Every character of in-image text read back and correct (language + script variant)
- [ ] Orientation / aspect ratio as requested; subject fills frame as intended
- [ ] Logos, seals, signatures in the right place, right reading order
- [ ] Format the user can share directly (e.g. JPG, not webp, if they forward it)
- [ ] Fresh filename if it is a redo

## Video / audio
- [ ] Duration, resolution, orientation probed from the file
- [ ] Frames extracted at start / middle / end and viewed
- [ ] Audio actually checked: speech language verified by listening or transcription,
      never assumed from the TTS setting
- [ ] Subtitles present, readable size, not hidden behind platform UI bars
- [ ] Fresh filename for redos (players cache by name — preview can show new, playback old)
- [ ] Old wrong versions renamed/marked do-not-use, or removed

## Document / PDF / spreadsheet
- [ ] Page count and layout rendered and eyeballed (first, middle, last page)
- [ ] Totals recomputed independently; formulas present where numbers must stay live
- [ ] Names, dates, amounts copied from source, digit-checked
- [ ] Editable source kept alongside the export

## Message / email / post sent on user's behalf
- [ ] Recipient, thread, and exact text confirmed before sending
- [ ] Send result confirmed by the tool (not just queued)
- [ ] Attachments actually attached; links in the message resolve
- [ ] Nothing private included beyond what the task required

## Code change / PR / release
- [ ] Tests or a real run executed after the final edit, output seen
- [ ] Diff re-read; no unrelated files, no secrets, no debug leftovers
- [ ] Published state fetched back (PR open? release exists? package version live?)
- [ ] README claims match what the code now does

## Research answer / report
- [ ] Every number traces to a source fetched this session; estimates labelled
- [ ] Dates checked (weekday computed, not guessed); "current" data actually current
- [ ] Quotes short and attributed; paraphrase not dressed as quotation
- [ ] Contradictions between sources noted, not averaged away
- [ ] What could not be verified is stated

## Booking / purchase / account action
- [ ] Confirmation reference copied from the confirmation itself
- [ ] Total charged matches the approved total; dates/times in user's timezone
- [ ] Cancellation/change terms captured
- [ ] Unknown outcome reported as unconfirmed, never as booked

## Scheduled / recurring job
- [ ] Saved job read back after creating/updating (schedule, timezone, instructions)
- [ ] Next run time stated from the saved job, not from intention
- [ ] One-off vs recurring matches what the user approved

## "Fixed" claims
- [ ] The exact failing case re-run and now passing
- [ ] The instance the user actually has (their file/account/device) is the fixed one
- [ ] Adjacent behaviour spot-checked for regressions
- [ ] Root cause named in one line, if known; "unknown" if not
