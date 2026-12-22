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
- [x] **A2 [FARZIN] Run `0004_book_processing.sql` on the server database** (PostgreSQL 16, `quest_library`). Why: the book queue tables (`book_processing_jobs`, `book_processing_errors`) do not exist on the server yet, so the queue cannot run there.
  - [x] Redeploy main `0a0b3aa` to `/httpdocs` in Plesk and verify that `/login` returns HTTP 200. Build and startup succeeded on 14 December.
  - [x] Apply `0004` to `quest_library` and verify both queue tables. The Plesk Node.js command runner did not receive `DATABASE_URL`, so the guarded check stopped before the migration.
    - Update 15 December (agent): still blocked. The Plesk browser session was lost and the agent has no saved Plesk login (the vault has none for plesk.impirex.com:8443), so it could not sign in. Farzin must run `node scripts/migrate.mjs` with the app's `DATABASE_URL` set (see `library/docs/book-queue.md`).
    - Done 22 December 2026: `npm run db:migrate` in Plesk applied 0004 to 0008. The command runner now passes `DATABASE_URL`.
- [ ] **A3 [FARZIN] Schedule the queue in Plesk (Scheduled Tasks).**
  - [ ] `node scripts/book-queue.mjs work 500`. This is the worker: each run takes up to 500 books from the queue and processes them one by one. Choose an interval longer than one run takes (for example hourly or nightly), so two workers never overlap.
  - [ ] `node scripts/book-queue.mjs monitor` **once a day** (for example 08:00, cron `0 8 * * *`). This is the watchman: it checks the queue and sends an alert email if it stopped or has too many errors. (Decision on 14 December: once a day is enough, not every 5 minutes.)
  - Not done by agent (server task). No longer blocked: A2 was done on 22 December. Preparation done in quest-library PR #3: `work` now holds a database lock, so a second worker exits with `skipped` instead of overlapping; the doc has a suggested schedule note.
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
- [x] **A11 [AGENT] Write a short manual checklist** for A10 (URLs, expected result for each role) in `library/docs/`, so Farzin can run it in five minutes.
  - Done 18 December 2026: `library/docs/live-access-check.md` (8 pages and routes, expected result per role).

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
- [x] **B5 [AGENT] Login tests (automated).** Add or complete tests for:
  - [x] Token expiry (expired token rejected; `exp` more than 120 seconds ahead rejected)
  - [x] Denial of unauthorised access (no session → redirect to login on every page and API route; list the routes checked)
  - [x] Roles: student cannot open any admin page or admin API; library admin can
  - [x] Attempt limit in the library, and the behaviour when `validate.php` rate-limits
  - [x] The same error message for every failed login case (no hint whether the user exists)
  - Done 18 December 2026: `tests/auth/access.test.ts`, `login-actions.test.ts`, `flows.test.ts` and `tests/browser/access.spec.ts`. The route list is read from `app/`, so a new page fails the test until it is classified. Found and fixed: admin pages without a session sent staff to the student sign-in (which checks passwords against Moodle); they now go to `/admin/login`.
- [x] **B6 [FARZIN] Default language check** with a real account: first login uses the Moodle profile language (Persian or Arabic). The code is done; only the real-account check is open.
  - Done 18 December 2026: the first real login opened in the Moodle profile language.
- [x] **B7 [AGENT] First test of authentication and connections, "ready for the portal".** Write a short doc in `library/docs/` describing the login contract the portal will reuse: token shape, `profile.php` fields (id, username, email, name, lang), session cookie, roles. Check it matches the code.
  - Done 18 December 2026: `library/docs/login-contract.md`, checked against the code. Two go-live risks noted there: the Moodle bridge limits (30 `validate.php`, 60 `profile.php` per 15 minutes) are shared by all students because the library server is the caller, and both servers need NTP (no clock-difference allowance on the 120-second token window).
- [x] **B8 [WAIT] Andrew: add a Moodle menu link after "My courses" to `launch.php`.**
  - Confirmed done by Farzin on 18 December 2026.
- [x] **B9 [WAIT] Andrew: does a Moodle staging environment exist?** (week 1 leftover)
  - Not needed for now (Farzin, 18 December 2026): testing uses the live Moodle with the `elibrarytestuser` account.

---

## C. Book reading page (week 2 leftover + week 3)

Everything here is **[AGENT]** unless marked. Files and PDFs may be large. Never load a whole PDF into memory if it can be streamed.

- [x] **C1 "Read" button on the book page.** Shown only if the user may read the book. Opens the reading page. Add the translations in English, Persian and Arabic.
- [x] **C2 Reading page.** Shows the PDF or the extracted text, depending on the role and on each book's display right (field on `books`). The file is served through an authenticated route; the real file path is never exposed to the browser.
- [x] **C3 Page navigation.** Next / previous, jump to a page number, and open a given page or range directly from the address (for example `?page=12` or `?from=12&to=20`). Out-of-range numbers show a clear message, not an error.
- [x] **C4 Text-size control** (smaller, larger, reset), saved for the user.
- [x] **C5 No display right.** A clear message in the user's language, and the file does not open and is not downloadable by guessing the URL. Test the URL directly.
- [x] **C6 Phone and keyboard.** Correct display at 360 px; every control reachable with the keyboard, visible focus, correct reading order in RTL.
- [ ] **C7 Direct link from a Moodle course page.** One link to one book, with automatic login (item 12 on Manal's list, see [`QUEST-manal-requests-checklist.md`](QUEST-manal-requests-checklist.md)). After login the user lands on that book. Check that the return address cannot be used to redirect to another site (open redirect).
- [x] **C8 Favourites page.** The menu already points to it. Add and remove a favourite on the book page and on results; list them on the page. If there is a remove control, ask for confirmation before removing it.
- [x] **C9 Browser tests** for the reading page in all three languages (`npm run test:browser`), including a book with no display right.
  - C1–C6, C8, C9 done 18 December 2026 on the app branch `feat/week3` (deployed 22 December); see `library/docs/reading-page.md`. Only students reach the reader. The PDF is shown when it is in `BOOK_PDF_DIR`, otherwise the extracted text from `BOOK_TEXT_DIR`, split over the PDF page count (the text has no page markers, so page boundaries are approximate and the page says so). Fetching PDFs from Google Drive (decision §6) is not built yet.
  - C7: the library side is done and tested (`?book=<id>` after a launch lands on that book; anything but a plain number lands on the home page). The matching `launch.php` change is in `moodle/local/questlibrary/` and still has to be deployed to Moodle and checked live, so C7 stays open.
  - New Persian and Arabic strings for the reader and favourites are drafts and need native review (Mehrdad, Manal).

---

## D. Book pipeline (week 3)

- [ ] **D1 Concept extraction.** For each book produce a hierarchical summary (book → chapter → section), topics, keywords and key claims. Store these. **Do not store the original text for the smart section.** Make it resumable and record errors per book with the existing queue. Use the 50 pilot books to test.
  - 18 December 2026: built and tested on the app branch `feat/week3` (deployed 22 December), as a `concepts` stage on the existing queue; only summaries, topics, keywords, claims and a fingerprint of the text are stored. **Not yet run for real:** no `ANTHROPIC_API_KEY`, so every run used the test summariser. Next: run the 50 pilot books with a key.
- [x] **D2 Automatic categorisation and AI-generated metadata** in the same six categories (`data/books/QUEST-book-categories.md`). A book may have more than one category (`book_categories`). Record who or what set the category (agent or admin), so a human correction is never overwritten by a re-run.
  - Done 18 December 2026 on the app branch `feat/week3` (deployed 22 December): up to 3 of the six categories per book (Tomas confirmed multiple), each with its source (import, agent or admin), confidence and date; a re-run never changes an admin-set or reviewed book. The real AI categorisation runs with D1.
- [ ] **D3 Page to review and correct categories (admin only).** List books with their category, filter by "not yet reviewed", confirm or change the category in one click. Students get "access denied". Browser test in three languages.
  - 18 December 2026: `/admin/categories` built and tested in three languages on the app branch `feat/week3` (deployed 22 December) (filter, confirm or add/remove in one click, "Are you sure…" before removing). Open point: a student is sent to the staff sign-in, not shown "access denied" (there is no access-denied page yet; same for A10).
- [ ] **D4 Unattended run to the end.** Run the worker over a batch without help. Check: it resumes after a stop, failed books do not block the others, errors are in the error log, and the alert email is sent when it stops (simulated if no real key yet). Document results.
  - 18 December 2026: rehearsed on a local database with the 50 pilot books and the test summariser: stop and resume, `kill -9`, injected faults, retry, the no-key stop and the stalled alert (email faked). Found and fixed a NUL-character bug. Write-up: `library/docs/pipeline-unattended-run.md`. Still open: a real Claude run, real email and the server schedule.
- [ ] **D5 Measure summary quality** on the same 50 pilot books with a few real questions. Write a short report: question, expected answer, what the summary gave, a score, and the weak cases.
  - 18 December 2026: 50-book list, 110 questions and the scoring script are ready (`library/docs/summary-quality.md`); scores need `ANTHROPIC_API_KEY`. No official pilot list was found, so the 50 were picked by a fixed rule (`library/docs/pipeline/pilot-50.csv`); 49 are Arabic, because only one Persian book has extracted text.
- [ ] **D6 Prepare the first batch for 22 December:** books for current-term courses with a clear copyright permission. Produce a CSV of candidates. The permission list itself comes from QUEST (G3), so mark the CSV "waiting for the copyright list" until then.
  - 18 December 2026: `library/docs/pipeline/first-batch-candidates-2026-12-22.csv`, 179 candidates, all marked "waiting for the copyright list". There is no current-term course list in the workspace, so the course column says "unknown".
- [x] **D7 List every pipeline fault that must be closed before the 8 January freeze.** One file, one line per fault, with severity. After 8 January only critical faults are fixed.
  - Done 18 December 2026: `library/docs/pipeline-faults-before-freeze.md`, 15 faults. High: no API key, no copyright list, no official pilot or course list.

---

## E. Persian and Arabic search tests (week 3)

Most of the normalisation is already built and unit-tested. These tasks test it end to end.

- [x] **E1** ی/ي and ک/ك in the search and in the result (both stored text and search phrase).
  - Done 18 December 2026 on the app branch `feat/week3` (deployed 22 December): unit and browser tests for every stored/typed letter combination.
- [x] **E2** Ignore diacritics and tatweel (ـ) in search and display.
  - Done 18 December 2026 on the app branch `feat/week3` (deployed 22 December): every Arabic and Persian mark and tatweel, in stored text and query; the original text is still shown.
- [x] **E3** Right-to-left display on every page (login, home, results, list, book, reading, favourites, admin, error pages). Take a screenshot of each in Persian and Arabic.
  - Done 18 December 2026 on the app branch `feat/week3` (deployed 22 December): `tests/browser/rtl.spec.ts` checks every page in Persian and Arabic, desktop and 360 px, with screenshots in `test-results/rtl/`. "Access denied" and "session expired" are checked as they behave today (no separate page or message yet).
- [x] **E4** A scanned PDF: the book is found by text from inside the PDF, and the extracted text is correct. Use a real scanned book from the pilot set.
  - Done 18 December 2026 on the app branch `feat/week3`, pushed to GitHub `main` (`3ddcd13`, deployed 22 December). New search choice **"Inside the book (from its summary)"**: a book is found by its stored summary, topics, keywords, claims and chapter and section summaries, never by stored book text (migration 0008). Checked on the real scanned book (199 of 203 pages OCR'd): the OCR text has about 17 wrong words in 100, but the summary made from it is correct, so 10 searches for things inside the book find it while title search finds nothing. Under 1 second on 7,700 books. Report: `library/docs/e4-scanned-pdf-check.md`. Limits: only books the pipeline has summarised are searchable this way; the book was not from the pilot list (it has no fully scanned book); full-text search is still not built.
  - 18 December 2026, earlier: checked, not built (`library/docs/e4-scanned-pdf-check.md`). OCR is readable but about 17 words in 100 are wrong, and Bible references are mostly unusable. Search cannot find a book by text inside the PDF, because only title, author and publisher are searched. **Needs Farzin's decision** on content search; the doc recommends metadata now, then adding the smart-section summaries and keywords to search.
- [x] **E5 Advanced search** (Manal's list, between other work): AND, OR, NOT, a phrase in quotes, and ISBN search. Include tests and keep the address shareable.
  - Done 18 December 2026 on the app branch `feat/week3` (deployed 22 December): AND, OR (or `|`), NOT (or `-word`), quoted phrases and ISBN (`isbn:` or a pasted ISBN, 10 and 13 digits match each other), with a "Search tips" box; the address stays shareable.
- [x] **E6 Speed:** combined sort and filters on 59,000 rows. Load the full `QUEST-books.csv` into a local test database, measure, and add indexes if a query is slow. Report the times (target: results in under one second).
  - Done 18 December 2026 on the app branch `feat/week3` (deployed 22 December): every timed search on 59,017 books is under 1 second (slowest about 0.74 s); report in `library/docs/e6-search-speed.md`. Migration 0007 rewrites the `books` table once, so run it outside class hours.
- [x] **E7 [WAIT] Review of the Persian and Arabic copy by Mehrdad and Manal.** The list is in `library/docs/agents/Agent3-report.md`. The agent may prepare a clean review sheet; it must not tick this.
  - Confirmed on 18 December 2026: Farzin approved the Persian wording for now, on behalf of Mehrdad Sajjadi; Manal approved the Arabic wording. If Mehrdad sends comments later, they are applied as a normal copy fix.
- [x] Automated browser test for login, search and the book page in all three languages (`npm run test:browser`) — already done.

---

## F. Farzin: report, meetings and decisions

All **[FARZIN]**. The agent may draft text on request, but does not tick.

- [x] **F1** Draft progress report for Matt (was due 14 December, 10:00). See [`QUEST-progress-14-Dec-2026.md`](QUEST-progress-14-Dec-2026.md).
  - Done and sent to Matt, confirmed by Farzin on 18 December.
- [x] **F2** Accreditation preparation meeting, **16 December, 16:00 CET** (15:00 London). Have answers ready for the library team's 10 questions.
  - Done, confirmed by Farzin on 18 December 2026.
- [x] **F3** Send the progress report to Matt before the board meeting on 18 December.
  - Done and sent to Matt, confirmed by Farzin on 18 December.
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
- [x] **G5** 19 Dec, Andrew: menu link after "My courses" to `launch.php` (same as B8). Confirmed done by Farzin on 18 December 2026.
- [x] **G6** 19 Dec, Andrew / Mina: remove the Cloudflare block, the `elibrarytestuser` password, whether Moodle staging exists (same as B1, B2, B9)
  - 18 December 2026: Cloudflare block removed and password received (B1, B2). Moodle staging is not needed for now (B9).
- [x] **G7** 19 Dec, Tomas: one category per book, or more than one (the database already supports more than one)
  - Tomas confirmed multiple categories per book (reported by Farzin, 18 December 2026).
- [ ] **G8** 19 Dec, Manal: who receives the "Request this book" form, and the video file
  - Recipient: Decided by Farzin, 18 December 2026: requests are saved in the library and listed on an admin "Book requests" page for all library admins; an optional email goes to an address held in a setting. If Manal names someone else, only the setting or an admin account changes. Tell Manal in one line. Still open: the promo video (item 24).
- [ ] **G9** Andrew: SendGrid API key and verified sender address (same as A5)
- [ ] **G10** 5 Jan, academic team: portal form fields and the person responsible for each form
- [ ] **G11** 14 Jan, Peter / management: review of the 41-question GDPR document

---

## Already done (for reference, do not redo)

- Week 1: QUEST email, FTP access, `elibrarytestuser` created, login design, API contract, OCR tool (Tesseract, accurate Arabic model), MCP 4 request. Only the staging question is open (B9).
- Week 2: Next.js project, Plesk Git deploy and certificate, PostgreSQL 16 with `unaccent` and `pg_trgm`, all tables, token login, password login, admin login, sessions, three languages with RTL, search with Persian and Arabic normalisation, filters, sort, pagination, book page, error pages, book queue, error log, SendGrid alert code, 300 trial books, 50-book pilot, 59,130-row book list, six categories, design review PDF sent.
