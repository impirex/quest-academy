# QUEST — tasks for weeks 1 to 3 (1–21 December 2026)

Based on the Farzin-plan-1Dec-31Mar-2027 plan and what we knew by 8 December.
Status: ✅ done · 🔄 in progress · ⏳ waiting on others · ⬜ not started

---

## Week 1 — 1–7 December: access, login design, API contract

| Work | Owner | Status |
|---|---|---|
| QUEST email | Andrew / Mina | ✅ |
| FTP access | Andrew / Mina | ✅ |
| Moodle test student account (`elibrarytestuser`) | Andrew | ✅ created on 6 December (a teacher account is not needed) |
| Staging environment | Andrew / Mina | ⏳ unknown — needs a follow-up |
| Detailed login design: token shape (lifetime, signature, one-time use), roles, session length, connection to Moodle | ImpireX | ✅ in phase 1 it is built for the library only; the portal uses the same login |
| API contract with SMS and Moodle (what data is exchanged) | Farzin | ✅ Imperial Tech decides this. The library takes only the id, username, email, name and language from Moodle. The portal uses the same login and reads grades and the unofficial transcript from Moodle as read-only; it keeps the roles itself. SMS is not needed in phase 1; fees and academic status are for phases 2 and 3 |
| Choose the Persian and Arabic text-extraction tool | ImpireX | ✅ Tesseract with the accurate Arabic model |
| First accreditation checklist | Peter / Matt | ✅ covered in practice by Manal's pack (interview questions, MCP 4/6/7/8/9) |
| Request to join the MCP 4 team (digital certificate / Europass) | Farzin → Ghaith | ✅ nothing left on Farzin's side |

**Week 1 summary:** nearly complete. Only staging is still open.

---

## Week 2 — 8–14 December: build the library and the book pipeline (part one)

| Work | Owner | Status |
|---|---|---|
| First design of the six week-2 pages (login, search, results, librarian, book page) and sending the review PDF | ImpireX | ✅ sent on 8 December to Matt, Tomas, Peter, Mehrdad, Manal, Andrew and Mina. Comments by 10 December; building starts Friday 11 December |
| Library MVP: search, viewing, role-based access | ImpireX | 🔄 search and the book page are live. Still open (18 December): deploy the reader and the admin sign-in fix (app branch `feat/week3`), then Farzin's live access check (A10) |
| One-click login from the Moodle menu (token) | ImpireX | ✅ tested with a real account on 18 December, after Andrew fixed the Cloudflare block |
| Login page with the Moodle username and password | ImpireX | ✅ tested with a real account on 18 December (through `validate.php`) |
| Separate accounts for library admins | ImpireX | ✅ built and tested: own accounts, separate from Moodle, with their own sign-in at `/admin/login` and a temporary password that must be changed. Still open on the live site: `/admin` goes to the student sign-in until week 3 is deployed (use `/admin/login` until then), and a real sign-in with the `farzin` account is part of A10 |
| Moodle admin help: a library link or button in the menu, and handing over the token or the plugin | Andrew | ✅ confirmed by Farzin on 18 December |
| Bulk file upload and text extraction (OCR for scanned PDFs) | ImpireX | ✅ |
| Resumable processing queue, error log, email alert | ImpireX | ✅ built and tested (in `main`). Still open on the server: create the queue tables (A2), schedule the queue in Plesk (A3) and an email provider for the alert (the Brevo version is on branch `ops/brevo-smtp-alerts`, not merged) |
| Run the full pipeline on 50 pilot books (around 14 December) | ImpireX | ✅ |
| Measure time and cost per book, to estimate the 1,200 books | ImpireX | ✅ |
| **Book category structure (taxonomy) by 11 December** | QUEST (Tomas / academic team) | ✅ six categories in [`QUEST-book-categories.md`](../../data/books/QUEST-book-categories.md) |
| File list of Tomas's two libraries in [`QUEST-books.csv`](../../data/books/QUEST-books.csv) | ImpireX | ✅ 59,130 rows; the folder queue is empty |
| Categorise the books with Imperial Tech's own agents, in the same six categories (Farzin's promise to Tomas) | Farzin | 🔄 the 300-title sample is done (A8 confirmed, A9 categorised the remaining 172), one category per book. Tomas has since said a book can have more than one. On 18 December Farzin asked Ninja to categorise all ~31,000 distinct documents and extract text for all of them; the library imports that result. The book pipeline (D2) gives categories as part of its summaries, so the 50-book pilot also checks Ninja's categories |
| **Draft progress report for Matt** (reminder 14 December at 10:00) | Quest → Farzin | ✅ done and sent to Matt, confirmed by Farzin on 18 December |

---

## Week 3 — 15–21 December: continue the build, and inputs from QUEST

| Work | Owner | Status |
|---|---|---|
| Persian and Arabic search tests: ی/ي and ک/ك, ignoring diacritics, right-to-left, a scanned PDF | ImpireX | ✅ built and tested 18 December (E1, E2, E3, E4; on GitHub `main`, not yet deployed). The scanned book is found by "Inside the book" search through its pipeline summary |
| Login tests: token expiry, denial of unauthorised access, roles (with the test student account) | ImpireX | ✅ automated tests done 18 December on the app branch (not yet deployed) |
| Page to review and correct categories | ImpireX | ⬜ Imperial Tech's agents set the category; this page is for corrections |
| **Final accreditation checklist by 15 December** (phase 1 scope is closed from it) | Peter / Matt | ⏳ |
| **Accreditation preparation meeting — 16 December, 16:00 CET** (15:00 London) | Farzin | ✅ held on 16 December (confirmed by Farzin on 18 December) |
| **Send the progress report to Matt before the board meeting (18 December)** | Farzin | ✅ done and sent to Matt, confirmed by Farzin on 18 December |
| **Copyright list for the first batch of books, by 18 December** | QUEST | ⏳ |
| **Written confirmation of the smart-section approach, by 18 December** | QUEST | ⏳ |
| **Roles list (who manages which form), by 18 December** | QUEST | ⏳ |
| First test of authentication and the connections | ImpireX | ✅ `library/docs/login-contract.md`, 18 December |

> Everything that depends on Andrew, Mina, Peter or Matt must be finished before the holiday (the QUEST team is away from 20 December to 8 January).

---

## Important notes

- **Difference from the plan:** the plan describes a "concept-based" smart section with pgvector and summarisation, but the technical decision of 4 December (Ninja) is: no summarisation, RAG with the free bge-m3 embedding and Qdrant on agents.impirex.com, built about 3 to 4 weeks after OCR. One of the two should be settled, because it affects the written confirmation on 18 December and the copyright risk.
- **OCR and RAG cost:** this is not Quest Academy's cost. OCR has been done on Imperial Tech's own equipment, without a public token, and it continues that way. The cost of OCR and of building the RAG is Imperial Tech's.
- Do not raise the details of book processing (OCR) in QUEST meetings unless you choose to.
- After the first login with the test account, change the password and keep it in the vault.
- Turkey evaluation visit: 4–6 February 2027.

---

Week 4 (22–31 December) continues in [`QUEST-week4-build-tasks.md`](QUEST-week4-build-tasks.md).
