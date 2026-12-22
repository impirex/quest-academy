# QUEST Library — week 4 build tasks (22–31 December 2026)

Code: [`library/`](../../library/) · Repository: [farzintarat/quest-library](https://github.com/farzintarat/quest-library) · URL: `https://quest-library.impirex.com`

Status: `[x]` done · `[ ]` still open. A task is ticked only when it is built and tested.

Sources: the "22–31 December" section of [`Farzin-plan-1Dec-31Mar-2027.md`](Farzin-plan-1Dec-31Mar-2027.md), the open items in [`QUEST-week3-build-tasks.md`](QUEST-week3-build-tasks.md) and [`QUEST-remaining-tasks-weeks-1-3.md`](QUEST-remaining-tasks-weeks-1-3.md), and the spec for Ninja ([`QUEST-ninja-categories-and-text-spec.md`](QUEST-ninja-categories-and-text-spec.md)).

Priority if time runs short: **1 → 2 → 3 → 4**. Sections 5 and 6 can move to 4–6 January.

> **Holiday week:** the QUEST team is away from 20 December to 8 January, and 25–26 December are public holidays, so this week has about 4 to 6 working days. No new work that depends on QUEST is scheduled. Anything that needs Andrew, Mina, Peter, Matt, Tomas or Manal waits until 8 January.

> **Next dates:** 4–6 January finish the first batch and prepare the presentation · 7–8 January management review · **8 January pipeline code freeze** · 11–12 January final library test.

## Progress

| Work | Owner | Status |
|---|---|---|
| 1: deploy week 3 and close the server leftovers | Farzin / ImpireX | 🔄 week 3 is live and the database is migrated (22 December) |
| 2: finish the 50-book pilot and measure summary quality | ImpireX | 🔄 13 of 50 summarised (18 December) |
| 3: load the first batch of books through the pipeline | ImpireX | ⬜ |
| 4: Ninja: categories and text for all documents | Farzin / Ninja / ImpireX | 🔄 spec written 18 December |
| 5: protect copyrighted PDFs from download | ImpireX | ⬜ waiting for Farzin's approach |
| 6: decisions, report and presentation | Farzin | ⬜ |
| 7: inputs from QUEST (after 8 January) | Peter / Matt / Tomas / Manal / Andrew | ⏳ |

---

## 1. Deploy week 3 and close the server leftovers

Week 3 (`3ddcd13`) is live since 22 December, 23:51 UTC.

- [x] **[FARZIN] Plesk → Node.js → Redeploy**, then **Run script → `db:migrate`** straight after. It should print `Applied: 0004_book_processing.sql, 0005_reading_page.sql, 0006_book_concepts.sql, 0007_search_indexes.sql, 0008_contents_search.sql`. Run it outside class hours (0007 rewrites the `books` table once). This also closes A2 (queue tables).
  - Done 22 December 2026: build and start succeeded, `db:migrate` printed exactly that line, and the app was restarted.
  - What blocked it: `/dev/null` on the server had become an ordinary root-only file, so Git in Plesk failed ("could not open '/dev/null'") and Redeploy kept the old code. Farzin recreated the device as root. **Cause not known yet:** if Git fails this way again, check `ls -l /dev/null` first (it must start with `crw-rw-rw-`).
- [ ] Check the live site without a session: every page redirects correctly, `/admin` goes to the staff sign-in, search tips and "Inside the book" search show, the reading page refuses an anonymous user (ImpireX)
  - 22 December 2026: redirects pass on every page tried, `/admin*` goes to the staff sign-in, and the reading page and file refuse an anonymous user. Still open: search tips and "Inside the book" are behind the sign-in, so they are checked with A10.
- [ ] **[FARZIN] A10:** sign in as a student and as `farzin`, and follow [`library/docs/live-access-check.md`](../../library/docs/live-access-check.md)
- [ ] Access-denied page: a signed-in student who opens an admin page sees "access denied", not the staff sign-in (open point of D3 and A10)
- [ ] **[FARZIN] A3: schedule the queue in Plesk** (Scheduled Tasks)
  - [ ] `node scripts/book-queue.mjs work 500` (hourly or nightly, so two runs never overlap)
  - [ ] `node scripts/book-queue.mjs monitor` once a day at 08:00
- [ ] **[FARZIN] A7:** run the language update script on the server database
- [ ] Email for the queue alert (A5): an email provider and a verified sender, set in Plesk. Empty means no email.
- [ ] Book files on the server for the "Read" button: copy the text (and PDFs, where allowed) of the first-batch books only, and set `BOOK_TEXT_DIR` and `BOOK_PDF_DIR` in Plesk. Until then every book says "not available yet".
- [x] Commit the workspace changes: the plan checklists, the Ninja spec and `moodle/local/questlibrary/launch.php`. Keep `docs/plan/quest-first-batch-texts.tar.gz` (book text) out of Git.
- [ ] **[WAIT → Andrew, after 8 January] C7:** deploy the `launch.php` change to Moodle, so a course page can link straight to one book

## 2. Finish the 50-book pilot and measure summary quality

The pilot runs on this Mac through Claude Code and Farzin's subscription. It stops when the usage limit is reached and continues from where it stopped.

- [ ] Summarise the remaining 37 pilot books (13 of 50 done on 18 December; about 6 minutes a book)
- [ ] **D5:** score all 50 with the 110 questions (`scripts/summary-eval.mjs`) and write the short report: category accuracy, answers to content questions, weak cases, time per book
- [ ] **D1:** tick concept extraction once the 50 are done and the scores are acceptable
- [ ] Compare the agent's categories with the 357 titles categorised so far, and list the disagreements for a sample review
- [ ] Decide how the first batch and the rest are summarised: Claude Code on this Mac (free, but slow and limited by the subscription) or the Claude API on the server (needs `ANTHROPIC_API_KEY` in Plesk and a budget). Record the decision and the cost per book.

## 3. Load the first batch of books through the pipeline

The copyright list (G2) has not arrived and QUEST is on holiday. Summaries and categories are internal work, so the batch can be processed now; **no book is shown to students until it has a clear permission** (`can_display` stays off).

- [ ] Process the 179 first-batch candidates ([`library/docs/pipeline/first-batch-candidates-2026-12-22.csv`](../../library/docs/pipeline/first-batch-candidates-2026-12-22.csv)): import, summaries, categories
- [ ] **D4: an unattended run to the end** on the server (or this Mac), with the error log and the alert. Check that it resumes after a stop and that a failed book does not block the others.
- [ ] Put the first-batch summaries on the server database, so "Inside the book" search works on the live site
- [ ] Fix the pipeline problems this real run finds; add each one to [`library/docs/pipeline-faults-before-freeze.md`](../../library/docs/pipeline-faults-before-freeze.md)
- [ ] Sample review of the categories on `/admin/categories` (for example 30 books): confirm or correct
- [ ] Turn on `can_display` only for the books the copyright list allows (after G2 arrives)

## 4. Ninja: categories and text for all documents

- [ ] **[FARZIN]** Send the spec to Ninja: [`QUEST-ninja-categories-and-text-spec.md`](QUEST-ninja-categories-and-text-spec.md)
- [ ] Importer for Ninja's `documents.csv` and `categories.csv`: checks every row (known `file_id`, the six exact names, at most three categories, confidence 0–1), loads categories as agent suggestions, never changes an admin's choice; reports bad rows. With tests.
- [ ] Check Ninja's first batch against the 50 pilot books and the 357 categorised titles before loading the rest
- [ ] New text files from Ninja (Word files and better OCR) go to the text folder in the same `<file_id>.md` format; the pipeline picks them up

## 5. Protect copyrighted PDFs from download

Users must not be able to download the PDF of a copyrighted book (Farzin, 18 December). Farzin has done this before in another project.

- [ ] **[FARZIN]** Share how it was done in the other project
- [ ] A `can_download` right per book, separate from `can_display`
- [ ] For a book without it: a page-by-page viewer that never sends the whole PDF file, and no download button
- [ ] A watermark with the reader's name on each page
- [ ] Tests: a student cannot fetch the whole file for such a book, in all three languages

## 6. Decisions, report and presentation (Farzin)

- [ ] Smart section: the decision of 14 December (concept-based, with summarisation, F4) is built. Make sure the written confirmation from Peter / management (G3) asks about this approach.
- [ ] When reporting the library size, say "about 59,000 files in Drive, about 31,000 distinct documents, about 7,000 with readable text" (the catalogue file lists every Drive file, including images, audio and copies)
- [ ] Prepare the presentation for the management review on 7–8 January: the library with the first batch, search in three languages, the reading page, the category review
- [ ] If the final accreditation checklist (G1) is bigger than the 8 working days of portal phase 1: decide what to do before 4 January (more capacity in January, start the portal earlier, or a smaller first batch)

## 7. Inputs from QUEST (after the holiday)

| Due | From | What | Status |
|---|---|---|---|
| was 15 December | Peter / Matt | Final accreditation checklist (phase 1 scope is closed from it) | [ ] |
| was 18 December | QUEST | Copyright list for the first batch of books | [ ] |
| was 18 December | Peter / management | Written confirmation of the smart-section approach | [ ] |
| was 18 December | Academic team | Roles list: who manages which form | [ ] |
| was 19 December | Manal | The promo video file (the "Request this book" recipient is decided) | [ ] |
| after 8 January | Andrew | Deploy the `launch.php` change (C7) | [ ] |
| 5 January | Academic team | Portal form fields, and the person responsible for each form | [ ] |
| 14 January | Peter / management | Review of the 41-question GDPR document | [ ] |

Chase the overdue items on 8 January, when QUEST is back.

## Reminders after this week

- 4–6 January: finish the first batch, fix the last pipeline issues and prepare the presentation
- 5 January: the academic team delivers the portal form fields
- 7–8 January: management review, with the library and the first batch of books
- 8 January: freeze the pipeline and start automated processing of the remaining books. After that, only a critical fault is fixed.
- 11–12 January: final library test; testing only, with no code changes
- 13–22 January: portal phase 1
