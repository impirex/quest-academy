# QUEST Library — remaining tasks, weeks 1–3 (for Claude Code)

Code: [`library/`](../../library/) · Repository: `farzintarat/quest-library` · URL: `https://quest-library.impirex.com`
Built from: [`QUEST-week3-build-tasks.md`](QUEST-week3-build-tasks.md), [`QUEST-week2-build-tasks.md`](QUEST-week2-build-tasks.md), [`QUEST-weeks-1-3-tasks.md`](QUEST-weeks-1-3-tasks.md). Updated 14 December 2026.

## Rules for the agent

1. **Tick a box (`- [x]`) only when the task is built AND tested.** Add one line under it: what was done, which files changed, which test proved it.
2. Tasks marked **[AGENT]** are code, tests or docs inside `library/`. Do them.
3. Tasks marked **[FARZIN]** need Plesk, the server, a decision, or a person. **Do not do them and do not tick them.** If one blocks you, write the blocker under the task and move on.
4. Tasks marked **[WAIT]** depend on another person (Andrew, Mina, Peter, Matt, Tomas, Manal). Do not tick them. Only Farzin ticks these, when the answer arrives.
5. Never put secrets (API keys, passwords, the bridge key) in code, logs, tests or docs. Names of settings only.
6. Never commit to `main` directly without Farzin's request. Work on a branch unless told otherwise.
7. Any delete control must ask "Are you sure you want to delete this?" with a browser `confirm` before the request.
8. Run `npm test` and `npm run test:browser` before ticking anything that changes behaviour. Run the full suite once at the end.
9. Do not store the original book text for the smart section. Only summaries, topics, keywords and claims.
10. UI work must follow the existing design (blue `#003889`; Inter for English, Vazirmatn for Persian and Arabic; RTL for Persian and Arabic) and work at 360 px width.

**Deadline:** the QUEST team is on holiday from 20 December to 8 January. Anything that depends on other people must be done by **19 December**. Loading the first batch of books starts on **22 December**.

**Priority if time runs short:** A → B → C → D → E. Sections F and G can wait.

---

## A. Server and deployment leftovers (weeks 2–3)

Most of this is on the server and belongs to Farzin. The agent prepares the files, docs and checks.

- [x] **A1 [AGENT] Check the migration file `0004_book_processing.sql`** and the migration runner. Confirm it runs cleanly on an empty database and on a database that already has migrations 0001–0003. Write the exact command Farzin must run on the server, in `library/docs/book-queue.md`.
  - Recovered the existing queue branch and documented the runner in library/docs/book-queue.md. Migration tests in tests/db/migrate.test.ts verified 0004 on empty and 0001–0003 databases, including both queue tables and a no-op rerun. Quest-library PR #2 was merged into main at `0a0b3aa`. Standard `npm test` passed all 226 tests on main. All 3 browser tests passed on PR commit `1b4ddc1`.
- [ ] **A2 [FARZIN] Run `0004_book_processing.sql` on the server database** (PostgreSQL 16, `quest_library`). Why: the book queue tables (`book_processing_jobs`, `book_processing_errors`) do not exist on the server yet, so the queue cannot run there.
  - [x] Redeploy main `0a0b3aa` to `/httpdocs` in Plesk and verify that `/login` returns HTTP 200. Build and startup succeeded on 14 December.
  - [ ] Apply `0004` to `quest_library` and verify both queue tables. The Plesk Node.js command runner did not receive `DATABASE_URL`, so the guarded check stopped before the migration.
    - Update 15 December (agent): still blocked. The Plesk browser session was lost and the agent has no saved Plesk login (the vault has none for plesk.impirex.com:8443), so it could not sign in. Farzin must run `node scripts/migrate.mjs` with the app's `DATABASE_URL` set (see `library/docs/book-queue.md`).
- [ ] **A3 [FARZIN] Schedule the queue in Plesk (Scheduled Tasks).**
  - [ ] `node scripts/book-queue.mjs work 500`. This is the worker: each run takes up to 500 books from the queue and processes them one by one. Choose an interval longer than one run takes (for example hourly or nightly), so two workers never overlap.
  - [ ] `node scripts/book-queue.mjs monitor` **once a day** (for example 08:00, cron `0 8 * * *`). This is the watchman: it checks the queue and sends an alert email if it stopped or has too many errors. (Decision on 14 December: once a day is enough, not every 5 minutes.)
  - Not done by agent (server task). Blocked on A2 (queue tables do not exist on the server yet). Preparation done in quest-library PR #3: `work` now holds a database lock, so a second worker exits with `skipped` instead of overlapping; the doc has a suggested schedule note.
- [x] **A4 [AGENT] Update `library/docs/book-queue.md` and the week 3 doc** so they say "monitor once a day" instead of "every 5 minutes". Also add a note: the worker must not overlap with itself. If the code does not already prevent two workers running at once (for example an advisory lock), propose and implement it, with a test.
  - Docs changed in `library/docs/book-queue.md` (monitor once a day, caveat on the 15-minute window, new section on one worker at a time). The week 3 doc line was also fixed. Code: `withWorkerLock` in `lib/books/queue.mjs` and `scripts/book-queue.mjs` (PostgreSQL advisory lock; a second worker prints `skipped` and exits 0). Tests: 3 new in `tests/db/book-queue.test.ts`; `npm test` 231/231 pass. Also checked on real PostgreSQL 16: the second connection is refused while the first holds the lock. quest-library PR #3, commit `3e2aef6`, not yet merged.
- [ ] **A5 [WAIT → FARZIN] SendGrid settings.** Andrew provides the SendGrid API key (Mail Send permission only) and a verified sender address. Farzin sets `SENDGRID_API_KEY`, `SENDGRID_FROM_EMAIL` and `BOOK_QUEUE_ALERT_TO` in Plesk. Empty means no email is sent.
  - Update 18 December 2026: Andrew set up Brevo instead (SendGrid has no free plan). Brevo SMTP replaces SendGrid (QUEST has no SendGrid free plan); the change is on quest-library branch `ops/brevo-smtp-alerts`, waiting to be merged. After merge and redeploy, Farzin sets `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASS`, `SMTP_FROM_EMAIL` and `BOOK_QUEUE_ALERT_TO` in Plesk (also for the scheduled tasks), runs `node scripts/book-queue.mjs test-alert`, and asks Andrew to confirm delivery.
- [x] **A6 [AGENT] Language-from-title update script for the server.** Language detection from the title was done on import, but the server data does not have it yet. Write a safe, re-runnable script (it only fills empty `language`, never overwrites a recorded value, and prints counts) and document the command. Test it on the local database.
  - New `scripts/backfill-language.mjs` (+ `lib/books/language-backfill.mjs`): fills only empty `language`, never overwrites, `--dry-run`, prints counts; command documented in `library/docs/book-queue.md`. Tests: `tests/db/language-backfill.test.ts` (2), `npm test` 231/231. Local run on PostgreSQL 16 with all 59,017 imported rows blanked except one recorded value: filled 17,586 `ar` + 1,725 `en`, 39,705 stayed empty (no clear clue), second run wrote 0, the recorded value was kept. quest-library PR #3, commit `3e2aef6`, not yet merged.
- [ ] **A7 [FARZIN] Run the language update script on the server database** (after A6).
  - Not done by agent (server task). Blocked on A6 being merged and deployed, and on Plesk access (same as A2). Command for Farzin: first `node scripts/backfill-language.mjs --dry-run`, then `node scripts/backfill-language.mjs`.
- [x] **A8 [FARZIN] Confirm categorisation continues.** In `data/books/QUEST-books-categoriesed.csv`, 172 of 300 sample titles stayed empty. Farzin must say yes before more is run.
  - Approved by Farzin on 14 December 2026: continue categorising the 172 empty titles (task A9 may start).
- [x] **A9 [AGENT] After Farzin confirms A8:** categorise the remaining 172 samples in the same six categories from `data/books/QUEST-book-categories.md`. Use the same method as the first 128. Report how many were categorised and how many still stay empty, and why.
  - Classified 89 titles (98 rows), leaving 83 unclassified with reasons in data/books/QUEST-books-A9-decisions.csv. Both catalogue CSVs retain all 59,130 rows in order with only empty category cells filled (PR #1, a0dba48). Verified CSV diff and npm test (210/210 on quest-library PR #1, 41fbc78).
- [ ] **A10 [FARZIN] Manual check on the live server:** admin pages open for a library admin, and a student gets "access denied".
- [ ] **A11 [AGENT] Write a short manual checklist** for A10 (URLs, expected result for each role) in `library/docs/`, so Farzin can run it in five minutes.

---

## B. Real login and login tests (week 2 leftover + week 3)

- [x] **B1 [WAIT] Remove the Cloudflare block** on Moodle `profile.php` and `validate.php`. Cause: Cloudflare answers `cf-mitigated: challenge` before Moodle, so the library server cannot reach them. Ask Andrew or Mina for a skip rule or to turn off Super Bot Fight Mode for those two paths. Library server IP: `109.228.51.248`.
  - Done 18 December 2026: Andrew fixed the Cloudflare block; the library server now reaches `profile.php` and `validate.php`.
- [x] **B2 [WAIT] Get the `elibrarytestuser` password from Andrew.**
  - Done 18 December 2026: Farzin has the password.
- [x] **B3 [FARZIN] Real login with `elibrarytestuser`, both ways**, after B1 and B2.
  - Done 18 December 2026: Farzin logged in with `elibrarytestuser` both ways on the live site. The temporary test sign-in (`DEMO_LOGIN`, user `test`) is still switched on in Plesk by Farzin's choice; switch it off (remove `DEMO_LOGIN` and `DEMO_LOGIN_PASSWORD`) before real users arrive.
  - [x] From the Moodle menu (token, `/auth/moodle?token=…`)
  - [x] From the library login page with Moodle username and password (through `validate.php`)
- [ ] **B4 [FARZIN] Change the test-account password after the first login** and keep it in the vault.
  - 18 December 2026: not confirmed yet whether the password was changed after the first login.
- [ ] **B5 [AGENT] Login tests (automated).** Add or complete tests for:
  - [ ] Token expiry (expired token rejected; `exp` more than 120 seconds ahead rejected)
  - [ ] Denial of unauthorised access (no session → redirect to login on every page and API route; list the routes checked)
  - [ ] Roles: student cannot open any admin page or admin API; library admin can
  - [ ] Attempt limit in the library, and the behaviour when `validate.php` rate-limits
  - [ ] The same error message for every failed login case (no hint whether the user exists)
- [x] **B6 [FARZIN] Default language check** with a real account: first login uses the Moodle profile language (Persian or Arabic). The code is done; only the real-account check is open.
  - Done 18 December 2026: the first real login opened in the Moodle profile language.
- [ ] **B7 [AGENT] First test of authentication and connections, "ready for the portal".** Write a short doc in `library/docs/` describing the login contract the portal will reuse: token shape, `profile.php` fields (id, username, email, name, lang), session cookie, roles. Check it matches the code.
- [ ] **B8 [WAIT] Andrew: add a Moodle menu link after "My courses" to `launch.php`.**
- [ ] **B9 [WAIT] Andrew: does a Moodle staging environment exist?** (week 1 leftover)

---

## C. Book reading page (week 2 leftover + week 3)

Everything here is **[AGENT]** unless marked. Files and PDFs may be large. Never load a whole PDF into memory if it can be streamed.

- [ ] **C1 "Read" button on the book page.** Shown only if the user may read the book. Opens the reading page. Add the translations in English, Persian and Arabic.
- [ ] **C2 Reading page.** Shows the PDF or the extracted text, depending on the role and on each book's display right (field on `books`). The file is served through an authenticated route; the real file path is never exposed to the browser.
- [ ] **C3 Page navigation.** Next / previous, jump to a page number, and open a given page or range directly from the address (for example `?page=12` or `?from=12&to=20`). Out-of-range numbers show a clear message, not an error.
- [ ] **C4 Text-size control** (smaller, larger, reset), saved for the user.
- [ ] **C5 No display right.** A clear message in the user's language, and the file does not open and is not downloadable by guessing the URL. Test the URL directly.
- [ ] **C6 Phone and keyboard.** Correct display at 360 px; every control reachable with the keyboard, visible focus, correct reading order in RTL.
- [ ] **C7 Direct link from a Moodle course page.** One link to one book, with automatic login (item 12 on Manal's list, see [`QUEST-manal-requests-checklist.md`](QUEST-manal-requests-checklist.md)). After login the user lands on that book. Check that the return address cannot be used to redirect to another site (open redirect).
- [ ] **C8 Favourites page.** The menu already points to it. Add and remove a favourite on the book page and on results; list them on the page. If there is a remove control, ask for confirmation before removing it.
- [ ] **C9 Browser tests** for the reading page in all three languages (`npm run test:browser`), including a book with no display right.

---

## D. Book pipeline (week 3)

- [ ] **D1 Concept extraction.** For each book produce a hierarchical summary (book → chapter → section), topics, keywords and key claims. Store these. **Do not store the original text for the smart section.** Make it resumable and record errors per book with the existing queue. Use the 50 pilot books to test.
- [ ] **D2 Automatic categorisation and AI-generated metadata** in the same six categories (`data/books/QUEST-book-categories.md`). A book may have more than one category (`book_categories`). Record who or what set the category (agent or admin), so a human correction is never overwritten by a re-run.
- [ ] **D3 Page to review and correct categories (admin only).** List books with their category, filter by "not yet reviewed", confirm or change the category in one click. Students get "access denied". Browser test in three languages.
- [ ] **D4 Unattended run to the end.** Run the worker over a batch without help. Check: it resumes after a stop, failed books do not block the others, errors are in the error log, and the alert email is sent when it stops (simulated if no real key yet). Document results.
- [ ] **D5 Measure summary quality** on the same 50 pilot books with a few real questions. Write a short report: question, expected answer, what the summary gave, a score, and the weak cases.
- [ ] **D6 Prepare the first batch for 22 December:** books for current-term courses with a clear copyright permission. Produce a CSV of candidates. The permission list itself comes from QUEST (G3), so mark the CSV "waiting for the copyright list" until then.
- [ ] **D7 List every pipeline fault that must be closed before the 8 January freeze.** One file, one line per fault, with severity. After 8 January only critical faults are fixed.

---

## E. Persian and Arabic search tests (week 3)

Most of the normalisation is already built and unit-tested. These tasks test it end to end.

- [ ] **E1** ی/ي and ک/ك in the search and in the result (both stored text and search phrase).
- [ ] **E2** Ignore diacritics and tatweel (ـ) in search and display.
- [ ] **E3** Right-to-left display on every page (login, home, results, list, book, reading, favourites, admin, error pages). Take a screenshot of each in Persian and Arabic.
- [ ] **E4** A scanned PDF: the book is found by text from inside the PDF, and the extracted text is correct. Use a real scanned book from the pilot set.
- [ ] **E5 Advanced search** (Manal's list, between other work): AND, OR, NOT, a phrase in quotes, and ISBN search. Include tests and keep the address shareable.
- [ ] **E6 Speed:** combined sort and filters on 59,000 rows. Load the full `QUEST-books.csv` into a local test database, measure, and add indexes if a query is slow. Report the times (target: results in under one second).
- [x] **E7 [WAIT] Review of the Persian and Arabic copy by Mehrdad and Manal.** The list is in `library/docs/agents/Agent3-report.md`. The agent may prepare a clean review sheet; it must not tick this.
  - Confirmed on 18 December 2026: Farzin approved the Persian wording for now, on behalf of Mehrdad Sajjadi; Manal approved the Arabic wording. If Mehrdad sends comments later, they are applied as a normal copy fix.
- [x] Automated browser test for login, search and the book page in all three languages (`npm run test:browser`) — already done.

---

## F. Farzin: report, meetings and decisions

All **[FARZIN]**. The agent may draft text on request, but does not tick.

- [ ] **F1** Draft progress report for Matt (was due 14 December, 10:00). See [`QUEST-progress-14-Dec-2026.md`](QUEST-progress-14-Dec-2026.md).
- [ ] **F2** Accreditation preparation meeting, **16 December, 16:00 CET** (15:00 London). Have answers ready for the library team's 10 questions.
- [ ] **F3** Send the progress report to Matt before the board meeting on 18 December.
- [x] **F4 Decide the smart section:** "concept-based, with summarisation" (the plan) or "RAG with bge-m3 and Qdrant, without summarisation" (the 4 December decision). This affects the written confirmation on 18 December and task D1.
  - **Decision (14 December 2026): concept-based, with summarisation** (the approach in the proposal sent to QUEST). Keep only a hierarchical summary (book, chapter, section), topics, keywords and key claims; do not store the original text for the smart section. No RAG over the full text, no bge-m3 or Qdrant for now. Task D1 is built on this. Peter or management must still confirm it in writing by 18 December (G3); if they refuse, books without permission stay in the catalogue only and do not enter the smart section.
- [x] **F5** Correct the line "Hosting: QUEST's own server" in [`Farzin-plan-1Dec-31Mar-2027.md`](Farzin-plan-1Dec-31Mar-2027.md) (it is on the Imperial Tech server).
  - Fixed 18 December 2026: the plan now says the Imperial Tech server (`quest-library.impirex.com`), with PostgreSQL on the same server.
- [ ] **F6** If the final accreditation checklist is bigger than the 8 working days of phase 1: a management decision before 15 December (more capacity in January, start the portal in late December, or a smaller first batch).

---

## G. Inputs and answers from QUEST

All **[WAIT]**. Farzin ticks each when the answer arrives.

- [ ] **G1** 15 Dec, Peter / Matt: final accreditation checklist (phase 1 scope closes from it)
  - Due 15 December. Not received yet. Remind Peter and Matt on 15 December; when it arrives, check its size against the 8 working days of phase 1 (F6).
- [ ] **G2** 18 Dec, QUEST: copyright list for the first batch of books
- [ ] **G3** 18 Dec, Peter / management: written confirmation of the smart-section approach
- [ ] **G4** 18 Dec, academic team: roles list, who manages which form
- [ ] **G5** 19 Dec, Andrew: menu link after "My courses" to `launch.php` (same as B8)
- [ ] **G6** 19 Dec, Andrew / Mina: remove the Cloudflare block, the `elibrarytestuser` password, whether Moodle staging exists (same as B1, B2, B9)
  - 18 December 2026: Cloudflare block removed and password received (B1, B2). Still open: whether Moodle staging exists (B9).
- [ ] **G7** 19 Dec, Tomas: one category per book, or more than one (the database already supports more than one)
- [ ] **G8** 19 Dec, Manal: who receives the "Request this book" form, and the video file
- [ ] **G9** Andrew: SendGrid API key and verified sender address (same as A5)
- [ ] **G10** 5 Jan, academic team: portal form fields and the person responsible for each form
- [ ] **G11** 14 Jan, Peter / management: review of the 41-question GDPR document

---

## Already done (for reference, do not redo)

- Week 1: QUEST email, FTP access, `elibrarytestuser` created, login design, API contract, OCR tool (Tesseract, accurate Arabic model), MCP 4 request. Only the staging question is open (B9).
- Week 2: Next.js project, Plesk Git deploy and certificate, PostgreSQL 16 with `unaccent` and `pg_trgm`, all tables, token login, password login, admin login, sessions, three languages with RTL, search with Persian and Arabic normalisation, filters, sort, pagination, book page, error pages, book queue, error log, SendGrid alert code, 300 trial books, 50-book pilot, 59,130-row book list, six categories, design review PDF sent.
