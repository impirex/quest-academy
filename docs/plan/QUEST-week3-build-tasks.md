# QUEST Library — week 3 build tasks (15–21 December 2026)

Code: [`library/`](../../library/) · Repository: [farzintarat/quest-library](https://github.com/farzintarat/quest-library) · URL: `https://quest-library.impirex.com`

Status: `[x]` done · `[ ]` still open. A task is ticked only when it is built and tested.

Sources: the "8–21 December" section of [`Farzin-plan-1Dec-31Mar-2027.md`](Farzin-plan-1Dec-31Mar-2027.md), the week 3 table in [`QUEST-weeks-1-3-tasks.md`](QUEST-weeks-1-3-tasks.md), and the open items in [`QUEST-week2-build-tasks.md`](QUEST-week2-build-tasks.md).

Priority if time runs short: **1 → 2 → 3 → 4 → 5**. Sections 6 and 7 can move to after the holiday.

> **Deadline:** the QUEST team is on holiday from 20 December to 8 January. Anything that depends on Andrew, Mina, Peter or Matt must be finished by **19 December**. Loading the first batch of books starts on 22 December, and no new work that depends on other people is scheduled after that.

## Progress

| Work | Owner | Status |
|---|---|---|
| 1: close the week 2 leftovers and deploy | ImpireX | ⬜ |
| 2: real login and login tests | ImpireX | ⬜ |
| 3: book reading page | ImpireX | ⬜ |
| 4: book pipeline (concept extraction, categorisation, review) | ImpireX | ⬜ |
| 5: Persian and Arabic search tests | ImpireX | ⬜ |
| 6: report and meetings | Farzin | ⬜ |
| 7: inputs from QUEST | Peter / Matt / Tomas / Manal / Andrew | ⏳ |

---

## 1. Close the week 2 leftovers and deploy

- [ ] Automatic Plesk connection to the `main` branch (a webhook, or a documented manual Redeploy)
- [ ] Run the book-queue migration (`0004_book_processing.sql`) on the server database
- [ ] Schedule it on the server (Plesk Scheduled Tasks)
  - [ ] `node scripts/book-queue.mjs work 500`
  - [ ] `node scripts/book-queue.mjs monitor` once a day (for example 08:00); the worker must not overlap with itself (database lock added, A4)
- [ ] Set `SENDGRID_API_KEY`, `SENDGRID_FROM_EMAIL` and `BOOK_QUEUE_ALERT_TO` in Plesk (left blank means no email)
- [ ] Update the server database with language detected from titles (so far this is local only)
- [ ] Confirm the categorised books: continue categorisation on the remaining 172 uncategorised samples (needs Farzin's confirmation)
- [ ] Manually review the admin pages, and the denial of student access, on the live server

## 2. Real login and login tests

- [x] **Remove the Cloudflare block** on `profile.php` and `validate.php` (a skip rule, or Super Bot Fight Mode; ask Andrew / Mina)
- [x] Get the `elibrarytestuser` password from Andrew
- [x] A real login with `elibrarytestuser`, both ways
  - Done 18 December 2026, after Andrew fixed the Cloudflare block.
  - [x] From the Moodle menu (token)
  - [x] From the login page with username and password
- [ ] Change the test-account password after the first login and keep it in the vault
- [ ] Login tests (from the plan)
  - [ ] Token expiry
  - [ ] Denial of unauthorised access
  - [ ] Roles: student, library admin
  - [ ] Attempt limit in the library and in `validate.php`
- [x] Default language: on first login, the Moodle profile language (Persian or Arabic) is checked with a real account
- [ ] First test of authentication and the connections (ready for the portal to use)

## 3. Book reading page

- [ ] "Read" button on the book page (left over from week 2)
- [ ] Reading page: show the PDF or the text, according to the role and each book's display right
- [ ] Move between pages, and open a page or a page range directly
- [ ] Text-size control
- [ ] A book with no display right: a clear message, and the file does not open
- [ ] Correct display on a phone (360 pixels), and keyboard access
- [ ] A direct link to one book from a Moodle course page, with automatic login (item 12 on Manal's list)
- [ ] Favourites: the page the menu already points to

## 4. Book pipeline

- [ ] **Concept extraction:** a hierarchical summary (book, chapter, section), topics, keywords and key claims. The original text is not stored for the smart section.
- [ ] Automatic categorisation and AI-generated metadata, in the same six categories
- [ ] A page to review and correct categories (confirm or change a category; admin only)
- [ ] An unattended run through to the end, with an error log and an email alert if it stops (a real trial on the server)
- [ ] Measure summary quality with a few real questions on the same 50 pilot books
- [ ] Prepare the first batch of books for 22 December: books for current-term courses with a clear permission
- [ ] Ready for the freeze: list every pipeline fault that must be closed before 8 January

## 5. Persian and Arabic search tests

- [ ] ی/ي and ک/ك in the search and in the result
- [ ] Ignore diacritics and tatweel
- [ ] Right-to-left display on every page
- [ ] A scanned PDF: the book is found and the extracted text is correct
- [ ] Advanced search from Manal's list (between other work): AND, OR, NOT, a phrase in quotes, and ISBN search
- [ ] Combined sort and filters on 59,000 rows: an acceptable speed
- [x] Automated browser test for login, search and the book page, in all three languages (`npm run test:browser`)
- [x] Review of the Persian and Arabic copy by Mehrdad and Manal ([`library/docs/agents/Agent3-report.md`](../../library/docs/agents/Agent3-report.md))
  - Confirmed 18 December 2026: Persian approved by Farzin for now, on behalf of Mehrdad; Arabic approved by Manal.

## 6. Report and meetings (Farzin)

- [ ] **14 December** (reminder at 10:00): draft progress report for Matt
- [ ] **16 December, 16:00 CET** (15:00 London): accreditation preparation meeting. Have answers ready for the library team's 10 questions.
- [ ] Send the progress report to Matt before the board meeting (18 December)
- [ ] Decide the smart section: "concept-based, with summarisation" (the plan) or "RAG with bge-m3 and Qdrant, without summarisation" (the 4 December decision). This affects the written confirmation on 18 December.
- [x] Correct the line "Hosting: QUEST's own server" in [`Farzin-plan-1Dec-31Mar-2027.md`](Farzin-plan-1Dec-31Mar-2027.md)
- [ ] If the final checklist is larger than the 8 working days of phase 1: a management decision before 15 December (more capacity in January, start the portal in late December, or a smaller first batch)

## 7. Inputs from QUEST, and follow-up

| Due | From | What | Status |
|---|---|---|---|
| 15 December | Peter / Matt | Final accreditation checklist (phase 1 scope is closed from it) | [ ] |
| 18 December | QUEST | Copyright list for the first batch of books | [ ] |
| 18 December | Peter / management | Written confirmation of the smart-section approach | [ ] |
| 18 December | Academic team | Roles list: who manages which form | [ ] |
| 19 December | Andrew | A menu link after "My courses" to `launch.php` | [ ] |
| 19 December | Andrew / Mina | Remove the Cloudflare block, the `elibrarytestuser` password, and whether Moodle staging exists | [ ] |
| 19 December | Tomas | One category per book, or more than one | [ ] |
| 19 December | Manal | Who receives the "Request this book" form, and the video file | [ ] |
| 5 January | Academic team | Portal form fields, and the person responsible for each form | [ ] |
| 14 January | Peter / management | Review of the 41-question GDPR document | [ ] |

## Reminders after this week

- 22–31 December: load the first batch through the pipeline, fix problems found in the real run, and sample-review the categories. (4 to 6 working days because of Christmas.)
- 4–6 January: finish the first batch and prepare the presentation
- 8 January: freeze the pipeline and start automated processing of the remaining books. After that, only a critical fault is fixed.
- 11–12 January: final library test; testing only, with no code changes
- 13–22 January: portal phase 1

The "later" items on Manal's list are in [`QUEST-manal-requests-checklist.md`](QUEST-manal-requests-checklist.md): RIS and BibTeX export, downloading the results, sort by most opened, the "Request this book" form, faculty tools, and analytics after the privacy review (14 January).
