# QUEST Library — week 2 build tasks (10–14 December 2026)

Code: [`library/`](../../library/) · Repository: [farzintarat/quest-library](https://github.com/farzintarat/quest-library) · URL: `https://quest-library.impirex.com`

Status: `[x]` done · `[ ]` still open. A task is ticked only when it is built and tested.

Priority if time runs short: **1 → 2 → 3 → 4 → 6**. Tasks 5, 7 and 8 can move to week 3.

## Progress

| Work | Owner | Status |
|---|---|---|
| 1 and 4: database and search | Agent1 (Claude Code, Sonnet) | Done and reviewed |
| 2: login and session | Agent2 (Claude Code, Opus) | Done, security-reviewed, and the issues fixed |
| 3 and 5: languages, appearance and pages | Agent3 (Claude Code, Sonnet) | Done and checked in the browser |
| 0: Plesk connection and the server database | Farzin | The site and PostgreSQL are running on the server (11 December); Plesk deploys from the `main` branch through Git (Redeploy) |
| 6: book pipeline | ImpireX | Queue, error log and email alert are implemented and tested locally; the alert now uses Brevo SMTP instead of SendGrid; scheduling on the server remains |
| 11 December: local login and fonts | — | Trial login on localhost; Persian and Arabic both use Vazirmatn |

Worker details: [`library/docs/agents/BOARD.md`](../../library/docs/agents/BOARD.md)

---

## 0. Foundation and deployment

- [x] Next.js project in `library/` with `app.js` for Plesk
- [x] Private GitHub repository and the first push
- [x] Block Google indexing (`X-Robots-Tag` and `robots.txt`)
- [x] Connect Plesk to the `main` branch of the private library repository
  - [x] Read-only Plesk deploy key in the GitHub repository settings
  - [x] Deploy path `/httpdocs`; under **Node.js → Redeploy**, Plesk pulls the code from Git and then runs `sh deploy/plesk.sh`. Deploy `606f2b8` was confirmed.
  - [x] Node.js: startup file `app.js`, version 20 or newer, `NODE_ENV=production` (version 24, production mode)
  - [x] Let's Encrypt certificate (valid until March 2027)
  - [x] `https://quest-library.impirex.com/login` opens after the Git deploy (HTTP 200)
- [x] Test domain: `quest-library.impirex.com` itself is the test domain; a separate `staging-quest-library.impirex.com` subdomain is not needed
- [x] PostgreSQL on the Imperial Tech server (version 16, localhost only)
  - [x] Installed, with a separate database and user for the library (`quest_library`)
  - [x] Extensions `unaccent` and `pg_trgm`
  - [x] Connection string in the Plesk settings (not in Git)
- [x] `.env.example` lists every setting name, with no secret values (`DATABASE_URL`, `MOODLE_BASE_URL`, `QUEST_BRIDGE_KEY`, `APP_BASE_URL`, `CLIENT_IP_HEADER`)

## 1. Database

- [x] Choose the migration tool and the first migration (plain SQL with our own runner)
- [x] Tables
  - [x] `users`: Moodle id, username, email, name, language, last login
  - [x] `library_admins`: username, password hash (argon2 or bcrypt), forced password change on first login
  - [x] `sessions` and `used_nonces` (for the one-time token)
  - [x] `books`: title, author, publisher, year, language, ISBN, source library, description, file path, display right
  - [x] `categories` with the six categories in [`QUEST-book-categories.md`](../../data/books/QUEST-book-categories.md)
  - [x] `book_categories` (more than one category per book, matching the reply to Manal)
- [x] Normalised search columns and a `pg_trgm` index on title, author and publisher
- [x] Load the trial books into the local database (300 CSV rows, with `scripts/dev-db.mjs`)
- [x] The same load on the server database, after PostgreSQL on Plesk (300 books, no warnings; the `farzin` admin was also created)
- [x] Detect language from the title during CSV import, only where the language is empty; a recorded language is kept and ambiguous cases stay empty. On the current CSV, 19,304 importable titles received a first label; the filter was tested on the trial database. Server data has not yet been updated with this change.

## 2. Login

- [x] **Moodle side (bridge files on FTPS; a real login test is still open)**
  - [x] Add `lang` to the `profile.php` and `validate.php` responses in `moodle/local/questlibrary/lib.php`
  - [x] Upload the new `lib.php` to Moodle over FTPS and confirm the file on the server
  - [x] Set `library_url` in `config.php` to `https://quest-library.impirex.com/auth/moodle`
  - [x] Add the library server IP (`109.228.51.248`) to `allowed_ips`
  - [x] The 403 on `launch.php` was identified: Cloudflare answers `cf-mitigated: challenge` before Moodle. The same response was confirmed for `profile.php` and `validate.php` from the library server; end-to-end login is not confirmed until this block is removed.
- [x] **One-click login** (`/auth/moodle?token=…`)
  - [x] Check the HMAC-SHA256 signature with the shared key
  - [x] Reject an expired token, or one whose `exp` is more than 120 seconds ahead
  - [x] Reject a repeated nonce
  - [x] Read the user from `profile.php` and create or update the `users` row
- [x] **Login page with the Moodle username and password**, through `validate.php`
  - [x] The password is not stored and not logged
  - [x] The same error message for every failed case
  - [x] Attempt limit on the library side as well
- [x] **Library-admin login** with a local account and a separate link
- [x] Session cookie: `httpOnly`, `Secure`, `SameSite=Lax`, 8-hour lifetime
- [x] Close every page without login, and the admin pages to non-admins
- [x] Set `MOODLE_BASE_URL`, `QUEST_BRIDGE_KEY` and `APP_BASE_URL` in Plesk (plus `CLIENT_IP_HEADER`)
- [x] Check that the visitor's real IP reaches Node on Plesk (for the attempt limit; nginx overwrites `X-Real-IP`)

## 3. Language and appearance

- [x] Three languages: English, Persian, Arabic
  - [x] English by default; the Moodle profile language on first login
  - [x] Language choice at the top of the page, and it is saved
  - [x] `dir="rtl"` for Persian and Arabic, `ltr` for English
  - [x] Title and author name always in their own script (`dir="auto"`)
- [x] Colours from the design that was sent (blue `#003889`). Fonts: Inter for English, Vazirmatn for Persian and Arabic
- [x] Shared page frame: header, user name, language, Library / Search menu (Favourites arrives with its page next week)
- [x] Correct display on a phone (360 pixels) and on a computer

## 4. Search (MVP)

- [x] Search title, author and publisher
- [x] Persian and Arabic normalisation, for both the stored text and the search phrase
  - [x] ی/ي/ى, ک/ك
  - [x] أ/إ/آ/ا, ؤ, ئ, ة/ه
  - [x] Strip diacritics and tatweel (ـ)
  - [x] A unit test for each case
- [x] Limit the search to one field: title, author, publisher, year
- [x] Filter by book language and category, as removable chips
- [x] Sort: best match, title, newest year
- [x] Pagination, keeping the search, filters and page in the address
- [x] "No results" state: keep the phrase and suggest removing a filter

## 5. Pages

- [x] Login (designs 1 and 2)
- [x] Search home: search box, recent books, six categories (design 3)
- [x] Results (design 4)
- [x] List of every book, and the list for each category
- [x] Review of the Persian and Arabic copy by Mehrdad and Manal (the list is in `library/docs/agents/Agent3-report.md`)
  - Confirmed 18 December 2026: Persian approved by Farzin for now, on behalf of Mehrdad; Arabic approved by Manal.
- [x] Book page: details and source library (design 6)
- [x] "Read" button on the book page, with the reading page (next week)
  - Done 18 December 2026 on the app branch `feat/week3` (not yet deployed).
- [x] Error pages: access denied, book not found, session expired

The smart-librarian page (design 5) depends on the smart section. Until then, no button is shown for it.

## 6. Book pipeline

- [x] Queue that loads the book catalogue into PostgreSQL and can resume after a stop; it does not run OCR again
- [x] Record the error and the attempt for each book, with a way to run the failed books again
- [x] A separate queue monitor and a SendGrid email alert; a missing or empty key means no email is sent. A trial send was checked against a simulated response.
  - Update 18 December 2026: Brevo SMTP replaces SendGrid (QUEST has no SendGrid free plan); the change is on quest-library branch `ops/brevo-smtp-alerts`, waiting to be merged.

Run guide: [`library/docs/book-queue.md`](../../library/docs/book-queue.md). The queue is not yet scheduled on the server.

## 7. Tests

- [x] Normalisation unit tests (task 4)
- [x] Token tests: bad signature, expired, repeated nonce
- [x] A real login with the `elibrarytestuser` account, both ways
  - Done 18 December 2026 (moved to week 3 as B3), after Andrew fixed the Cloudflare block.
- [x] Deny access without login, and deny the admin page to a student (unit test; a manual check on the server remains)
- [x] Manual browser check on the local database with 300 real books: login, home, search and the book page
- [x] Local login with the trial account `test` at `http://localhost:3100` (only when `DEV_TEST_LOGIN=1`; this route does not exist on the server)
- [x] Automated browser test for login, search and the book page, in all three languages (`npm run test:browser`)

## 8. Follow-up with others

- [x] **Andrew:** a menu link after "My courses" to `launch.php` (confirmed done by Farzin on 18 December 2026)
- [x] **Andrew:** whether a Moodle staging environment exists (not needed for now, Farzin, 18 December)
- [x] **Tomas:** one category per book, or more than one (tomas confirmed multiple categories per book (reported by Farzin, 18 December 2026))
- [ ] **Manal:** who receives the "Request this book" form, and the video file
  - Recipient decided by Farzin on 18 December (library admins, see G8 in the remaining-tasks list); the video is still open.
- [x] **Farzin:** confirm that categorisation continues (172 of the 300 samples stayed uncategorised)
  - Approved on 14 December 2026 (A8). A9 categorised 89 of the 172; 83 stay empty, with reasons in `data/books/QUEST-books-A9-decisions.csv`.
- [x] **Farzin:** correct the line "Hosting: QUEST's own server" in [`Farzin-plan-1Dec-31Mar-2027.md`](Farzin-plan-1Dec-31Mar-2027.md)
  - Fixed 18 December 2026: the plan now says the Imperial Tech server (`quest-library.impirex.com`), with PostgreSQL on the same server.

## Reminders for next week

- 14 December, 10:00: draft progress report for Matt
- 15 December: final accreditation checklist from Peter and Matt
- 16 December, 16:00 CET: accreditation preparation meeting
- 18 December: written confirmation of the smart-section approach, the copyright list, and the roles list

Manal's requests that come after this week are in [`QUEST-manal-requests-checklist.md`](QUEST-manal-requests-checklist.md).
