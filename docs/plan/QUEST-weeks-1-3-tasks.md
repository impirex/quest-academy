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
| Library MVP: search, viewing, role-based access | ImpireX | ⬜ |
| One-click login from the Moodle menu (token) | ImpireX | ⬜ |
| Login page with the Moodle username and password | ImpireX | ⬜ |
| Separate accounts for library admins | ImpireX | ⬜ |
| Moodle admin help: a library link or button in the menu, and handing over the token or the plugin | Andrew | ⬜ |
| Bulk file upload and text extraction (OCR for scanned PDFs) | ImpireX | ✅ |
| Resumable processing queue, error log, email alert | ImpireX | ⬜ |
| Run the full pipeline on 50 pilot books (around 14 December) | ImpireX | ✅ |
| Measure time and cost per book, to estimate the 1,200 books | ImpireX | ✅ |
| **Book category structure (taxonomy) by 11 December** | QUEST (Tomas / academic team) | ✅ six categories in [`QUEST-book-categories.md`](../../data/books/QUEST-book-categories.md) |
| File list of Tomas's two libraries in [`QUEST-books.csv`](../../data/books/QUEST-books.csv) | ImpireX | ✅ 59,130 rows; the folder queue is empty |
| Categorise the books with Imperial Tech's own agents, in the same six categories (Farzin's promise to Tomas) | Farzin | 🔄 a sample of 300 titles in [`QUEST-books-categoriesed.csv`](../../data/books/QUEST-books-categoriesed.csv): 128 were categorised, 172 stayed empty. The rest waits for Farzin's confirmation |
| **Draft progress report for Matt** (reminder 14 December at 10:00) | Quest → Farzin | ⬜ |

---

## Week 3 — 15–21 December: continue the build, and inputs from QUEST

| Work | Owner | Status |
|---|---|---|
| Persian and Arabic search tests: ی/ي and ک/ك, ignoring diacritics, right-to-left, a scanned PDF | ImpireX | ⬜ |
| Login tests: token expiry, denial of unauthorised access, roles (with the test student account) | ImpireX | ⬜ |
| Page to review and correct categories | ImpireX | ⬜ Imperial Tech's agents set the category; this page is for corrections |
| **Final accreditation checklist by 15 December** (phase 1 scope is closed from it) | Peter / Matt | ⏳ |
| **Accreditation preparation meeting — 16 December, 16:00 CET** (15:00 London) | Farzin | ⬜ prepare answers to the library team's 10 questions |
| **Send the progress report to Matt before the board meeting (18 December)** | Farzin | ⬜ |
| **Copyright list for the first batch of books, by 18 December** | QUEST | ⏳ |
| **Written confirmation of the smart-section approach, by 18 December** | QUEST | ⏳ |
| **Roles list (who manages which form), by 18 December** | QUEST | ⏳ |
| First test of authentication and the connections | ImpireX | ⬜ |

> Everything that depends on Andrew, Mina, Peter or Matt must be finished before the holiday (the QUEST team is away from 20 December to 8 January).

---

## Important notes

- **Difference from the plan:** the plan describes a "concept-based" smart section with pgvector and summarisation, but the technical decision of 4 December (Ninja) is: no summarisation, RAG with the free bge-m3 embedding and Qdrant on agents.impirex.com, built about 3 to 4 weeks after OCR. One of the two should be settled, because it affects the written confirmation on 18 December and the copyright risk.
- **OCR and RAG cost:** this is not Quest Academy's cost. OCR has been done on Imperial Tech's own equipment, without a public token, and it continues that way. The cost of OCR and of building the RAG is Imperial Tech's.
- Do not raise the details of book processing (OCR) in QUEST meetings unless you choose to.
- After the first login with the test account, change the password and keep it in the vault.
- Turkey evaluation visit: 4–6 February 2027.
