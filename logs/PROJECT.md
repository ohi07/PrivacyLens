# Project history

## 2026-12-17 · v0.1 · Asia/Dhaka

- Created the private ohi07/PrivacyLens repository on main. Chose Lecture 9 Option I, four student slots and a shared roster. No collaborators added.
- Checked the scraper with a five-entry chart probe. Collected a separate ten-entry sample at 13:23 UTC. Only the saved ten-entry snapshot supplies study ranks. Node 24.24.0, google-play-scraper 10.1.4, Python 3.12, Trafilatura 2.4.0 and spaCy 3.8.21.
- Inspected installed source. Current keys are collectedData and sharedData. The reader accepts the alternate lecture keys. Data Safety sends hl but no gl. Country selection applies to the chart.
- Trafilatura's initial direct fetch yielded no HTML. Retained all ten errors. Switched the HTTP transport to urllib and kept Trafilatura extraction. Six texts, three HTTP 403 responses and one short or missing extraction. See timestamped runs/*/events.jsonl including hashes.
- Excluded two future-dated TikTok pages. Retained the first three eligible apps by rank. Messenger was beyond the three-app pilot. See logs/screen.txt for rule output before eligibility review.
- Reviewed twelve collection cells. The provisional decisions in pilot.csv include policy context missed by sentence matching. No second reviewer yet. Do not infer privacy violations.
- Compiled and inspected the three-page A4 report and one-page A1 poster. Fixed second-line heading size. Tests recorded in tests.txt.
- Next revision should verify the two location cases, independently code collection and sharing, review purpose and optionality, and update both TeX documents after reconciliation.

## Future entries

Append date, contributor, affected run, change, rationale, validation and open questions. Preserve failed attempts. Git history records the corresponding revisions.

## 2026-12-17 · v1.0 · Asia/Dhaka

- Expanded the chart to 20 entries at 13:41 UTC. Preserved 20 labels, 11 extracted texts locally and all retrieval outcomes in the event log. Kept three pilot packages and added a file transfer app and a cloud messaging app.
- Captured metadata and permissions for the five selected packages. Used permission groups only as context. Expanded the phrase rules and saved screening counts.
- Matched pilot entries by action and subtype because label order changed. Checked all five policy hashes against the local texts. Reviewed 53 collection entries and one sharing entry. Added nine exploratory checks outside the primary denominator.
- Generated app JSON, summary, evidence appendix, vector graphics, a seven-page report and an A1 poster. Checked rendered layout and ran eight tests. See tests-v1.txt and demo.txt.
- Limitations include inaccessible pages, changing policies, possible region differences, one coding pass and incomplete reverse coverage. Further work should independently check disputed entries and investigate processing context.
