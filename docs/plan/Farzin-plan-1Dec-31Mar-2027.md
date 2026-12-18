# Proposed Plan — Digital Library and Student Portal

**QUEST Academy | Proposal from the Imperial Tech team**
**Basis:** the 60-Day Roadmap and the IT meeting of 25 November 2026
**Delivery period:** 1 December 2026 to 31 March 2027
**Key milestone:** VET Istanbul visit, 3 to 6 February 2027

---

## Summary

Core principle: **no parallel work.** The library is closed first, then the portal is built. Bulk book processing is handed to an automated background job so it does not take time away from building the portal. Anything that appears in the accreditation checklist is ready before the visit.

| Period | Focus |
|---|---|
| 1–7 Dec | Access, Moodle login design and API contract |
| 8–21 Dec | Build the library and the book-processing pipeline |
| 22–31 Dec | Load the first batch of books and fix pipeline issues |
| 4–12 Jan | **Close the library:** pipeline freeze and automated processing start on 8 Jan, final test by 12 Jan |
| 13–22 Jan | **Portal phase 1** for accreditation (book processing continues in the background) |
| 25–29 Jan | Test portal and books, fix bugs, accreditation evidence; no new features |
| 30 Jan – 2 Feb | Finish book processing, review results, reserve time, demo rehearsal |
| 3–6 Feb | VET Istanbul visit |
| 8–26 Feb | **Portal phase 2** for internal needs: forms with full workflow |
| March 2027 | **Smart library section**, **portal phase 3** (course registration), bug fixes and support |

---

## Decisions Taken

- **Hosting:** the Imperial Tech server (`quest-library.impirex.com`), with the PostgreSQL database on the same server
- **Technology:**
  - **Backend:** Node.js, with an API service and a separate queue-based worker for book processing
  - **Frontend:** Next.js
  - **Database:** PostgreSQL, with pgvector for semantic search and `unaccent` and `pg_trgm` for Persian and Arabic search
- **The library and the portal** are new applications. They connect to the SMS and Moodle through APIs and tokens, not directly to their databases.
- **Student login:** Moodle is the identity provider. There are two ways to log in:
  1. **Click from the Moodle menu:** a token is handed over and the student is signed in without logging in again
  2. **Login page:** the student signs in with the same Moodle username and password
- **Academic staff login to the portal admin panel:** staff have Moodle accounts and use the same two paths. Each staff member's role is set in the portal's own roles table.
- **Library admin login:** a separate username and password for each user. Google or Microsoft login is not planned for now.
- **Source of grades and transcript:** Moodle. The portal reads grades from Moodle as read-only and does not store them elsewhere.
- **Forms:** there is no form builder. Each form has its own page and its own table.
- **Admin panel:** built together with the portal and role-based.
- **Smart library section:** concept-based, not RAG over the full text, and built in March.

---

## Timeline

### 1–7 December — Access, login design and API contract

- **Access, QUEST email and a staging environment from Andrew and Mina, by 4 Dec.** This is the most important prerequisite for building.
- **Detailed login design:** token structure (lifetime, signature, one-time use), roles, session length and how to connect to Moodle
- **API contract with the SMS and Moodle:** what data passes between the systems
- **Choose the Persian and Arabic text-extraction tool** and compare quality on 5 to 10 sample books
- **Draft accreditation checklist** from Peter and Matt, even if incomplete

### 1–18 December — Inputs that depend on others

These do not block building the library, but they must arrive early:
- **Book classification structure (taxonomy), by 11 Dec,** because the pipeline needs it
- **Final accreditation checklist, by 15 Dec.** The scope of phase 1 is closed from this list.
- **Copyright list for the first batch of books, by 18 Dec,** because book loading starts on 22 Dec. This list shows whether QUEST has the right to show each book to students.
- **Written confirmation of the concept-based approach for the smart section, by 18 Dec** (see "Smart Library Section")
- **Roles list:** who manages which form, by 18 Dec

> Everything that depends on Andrew, Mina, Peter or Matt must be finished before the Christmas and New Year holidays.

### 8–21 December — Build the digital library

- **Library MVP:** search, viewing and role-based access control
- **Login:**
  - One-click token handoff from Moodle
  - Login page with Moodle username and password
  - Separate accounts for library admins
  - Tests for token expiry, unauthorised access denial and roles
- **Book-processing pipeline:**
  - Bulk file upload
  - AI text extraction of the full book, including OCR for scanned PDFs
  - **Concept extraction:** hierarchical summary (book, chapter, section), topics, keywords and key claims. The original text is not stored for the smart section.
  - Automatic categorisation and AI-generated metadata
  - Resumable processing queue, error logging and reprocessing of failed books
  - **Unattended runs:** processing runs to the end without anyone present, with an error log and an email alert if it stops
  - Review page to confirm or correct categories
- **Run the full pipeline on 50 pilot books** with clear permissions, around 14 Dec, so text-extraction and OCR problems are found early
- **Measure time and cost per book** to estimate the full 1200 books accurately
- **Measure summary quality** with a few real questions on the same 50 books
- **Persian and Arabic search tests:**
  - Normalising "ی/ي" and "ک/ك"
  - Ignoring diacritics
  - Right-to-left display
  - Scanned PDFs
- Initial authentication and integration tests

### 22–31 December — Load the first batch of books

- Load the first batch through the pipeline: books for current-term courses with clear permissions
- Fix pipeline problems found in this real run
- Sample review of the categories
- This week includes the Christmas holiday and has about 4 to 6 working days. We schedule no new work that depends on others.

### 4–12 January — Close the library

Goal: freeze the pipeline on 8 Jan and start automated processing of the remaining books, and have the library complete and tested by 12 Jan.

- **4–6 Jan:** finish the first batch, fix the last pipeline issues and prepare the presentation
- **5 Jan:** the academic team delivers the portal form fields and the staff member responsible for each
- **7–8 Jan:** management review. The library is shown with the first batch of books.
- **8 Jan:** **pipeline code freeze** and start of automated processing for the remaining books
- **11–12 Jan:** final library test, while automated processing runs. Only testing is done, no code changes.

> **Freeze rule:** automated processing runs only on a pipeline that does not change. If a change is needed, processing is stopped and restarted. So after 8 Jan we change it only for critical errors.

### 13–22 January — Portal phase 1

Eight working days. Automated book processing continues in the background, and only its error report is checked once a day.

- Build portal phase 1 and the simple admin panel (see "Student Portal")
- Connect the portal to Moodle login, the library, the SMS and Moodle
- Keep the normal term running: registration, assignments, grading and course access
- Fix failed-book errors once a week, not in the middle of portal work
- In parallel, the academic team prepares the full form rules for phase 2

> If the portal is behind by 18 Jan, the portal takes priority. Book processing continues automatically and its problems are deferred to after 22 Jan.

### 25–29 January — Testing and evidence

- **No new features are added from 22 Jan onward**
- Portal tests: login, roles, grade display, forms, admin panel
- Test the books added so far: search, viewing, access
- Regression test of academic routines
- Role access tests, token expiry and unauthorised access denial
- Proof of restore from backup
- Fix critical bugs
- Complete the accreditation evidence. The resource catalogue in the evidence reflects the status on 29 Jan.

### 30 January – 2 February — Finish book processing and reserve time

- Finish automated book processing
- Sample review of results, especially categories and failed books
- Update the catalogue for the demo
- Rehearse the live demo
- Final readiness review with Matt and Peter
- Reserve time for unexpected problems

### 3–6 February — VET Istanbul visit

- Show the capabilities that have been tested and approved: the library and portal phase 1
- The smart section is not in the demo and is presented as a later phase with a March date

### 8–26 February — Portal phase 2

Fifteen working days (Monday 8 Feb to Friday 26 Feb). 27 and 28 Feb are the weekend and reserve time.

**Week 1, 8–12 Feb — feedback, design and shared components**
- **8 Feb:** collect the assessors' feedback; urgent fixes they asked for take priority
- **9–10 Feb:** technical design of phase 2: extra fields for each table, request statuses, roles and access
- **10 Feb:** receive the full form rules from the academic team
- **11–12 Feb:** shared workflow components (status, email, history) and completing the admin panel
- In the background: fix failed books

**Week 2, 15–19 Feb — first two forms**
- **15–16 Feb:** full workflow for the assignment-extension form (the reference form)
- **17–18 Feb:** full workflow for the exam-extension form
- **19 Feb:** start the leave form

**Week 3, 22–26 Feb — last two forms, testing and release**
- **22 Feb:** finish the leave form
- **23 Feb:** withdrawal form
- **24 Feb:** official transcript and request report for management, if time allows
- **25 Feb:** full test and pilot with staff
- **26 Feb:** release

### March 2027 — Smart section and phase 3

- Build the smart library section (see "Smart Library Section")
- Portal phase 3: course registration (see "Student Portal")
- Bug fixes after the visit and support
- The order of work is set by the next term's registration date. If registration is close, course registration comes first.

---

## Student Portal

**How the work is split:**
- **Phase 1 is for accreditation.** Its scope is set by the accreditation team's checklist, not by our preference.
- **Phase 2 is for internal needs.** The same processes are completed and automated so staff do less work and tracking is more accurate.
- **Phase 3** is course registration.

### Phase 1 scope rule

**Anything that appears in the accreditation checklist must be ready before the VET visit.** The checklist takes priority over everything else in the plan.

- **The checklist is staged:** each item is labelled "required" or "recommended". Required items are built by 29 Jan.
- **Draft checklist by 7 Dec** and final version by 15 Dec. The later it arrives, the more pressure falls on January.
- **Each item is built with the least implementation that satisfies the assessor,** for example a simple form and a read-only list, with the full version moving to phase 2.
- **If the scope exceeds the capacity of 8 working days,** one of these is needed: more monthly capacity in January, starting the portal in late December, or reducing the first batch of books. Management decides this before 15 Dec.

### Phase 1 — 13–22 January (for accreditation)

The proposed scope below is matched against the Peter and Matt checklist. Items with no trace in the checklist are removed or moved to phase 2:

| Area | Description |
|---|---|
| Login and profile | Login from the Moodle menu with a token handoff, or with the login page and Moodle password. This mechanism is built for the library in December and connected to the portal here. |
| Dashboard | Summary of the student's status and links to Moodle, the library and Zoom |
| Grade view | Read-only, from Moodle |
| Grade breakdown and transcript | Unofficial version for viewing, from Moodle |
| Student handbook | A searchable page or PDF, including academic policies |
| Contact us | Contact routes, working hours and the person responsible for each area |
| Simple forms | Assignment extension, exam extension, leave and withdrawal. Each form has its own page and table. The request is saved in that form's table and an email goes to the responsible staff member. |
| Simple admin panel (role-based) | An authorised staff member sees the requests of each form in that form's management section, for example "Leave management": list, search, details and a "reviewed" mark. |

> **Why are the forms simple in phase 1?** Assessors usually want to see that a formal process exists for student requests and that it is accessible. Simple recording, email and an admin panel are enough for that.

**Other suggested forms,** if they appear in the accreditation checklist: complaint, grade appeal and document request (certificate of enrolment, official transcript, letter). Complaints and grade appeals need a university-approved process: who reviews them and within what time.

### Roles and access (from phase 1)

Roles are stored in the portal's own database:

| Role | Access |
|---|---|
| Student | Only their own forms and requests |
| Section manager (for example, leave manager) | Only the requests of that form |
| Academic staff | All forms, read-only |
| System admin | Manage users and roles, see everything |

- **Staff login:** all academic staff have Moodle accounts and log in with their Moodle username and password or from the Moodle menu. Having a Moodle account does not by itself give admin access. Each staff member's role is read from the portal's roles table, and someone with no role only gets the student view (or no access).
- **Access testing:** each role sees only what is allowed and everything else is denied. This is also one of the acceptance criteria of the main document.

### Phase 2 — 8–26 February (for internal needs)

The simple phase 1 forms become full forms with workflow.

**There is no form builder.** Each form has its own page and its **own table in PostgreSQL** with its own fields. Because the tables are built in phase 1, phase 2 only adds columns and workflow pages, and **no data migration is needed.**

**1. Shared workflow components**

The forms are independent, but repeated work is written once as shared code. This is not a form builder, only shared functions and components:
- **Request status:** submitted, under review, approved, rejected
- **Email notification** on submission and on every status change
- **Audit log:** who did what and when
- **Completing the admin panel:** approve or reject with a note, filter by status, show the history of each request

**2. Forms, in order of simplicity**

| Form | Prerequisite from the academic team |
|---|---|
| Assignment extension | Deadlines, maximum extension, approver |
| Exam extension | Eligibility conditions, required documents, approver |
| Leave | Maximum duration, effect on tuition and academic status |
| Withdrawal | Tuition refund policy, effect on records, and any visa impact for international students |

A form whose rules are not approved is not built and continues with the simple phase 1 version.

**3. If time allows (24 Feb)**
- Official transcript as a signed or stamped PDF
- Request report for management

### Phase 3 — March 2027

**Course registration** is the most complex part of the portal:
- Prerequisites, class capacity and time clashes
- Link to tuition
- Syncing enrolment with Moodle

This part changes academic records and must not be rushed out. Its exact schedule is set by the next term's registration date, and until then course registration continues the current way.

---

## Smart Library Section — March 2027

The smart section has been moved out of the December–February plan to March. It is not shown in the VET visit demo and is not part of the accreditation evidence.

**Approach: concept-based, not RAG over the full text.** The system keeps only the concept of each book: a hierarchical summary (book, chapter, section), topics, keywords and key claims. The original book text is not stored for the AI.

**A student can ask two kinds of question:**
- "Which book is about this topic?"
- "What did this book say about this concept?"

The answer is built from the summaries and shows the relevant book and chapter. If the topic is not in the summaries, the system says "I don't have enough information."

**The depth of the summary determines answer quality.** The finer the summary, the more precise the answer, but the closer it also gets to the original text. A summary must be shorter than the text and in the system's own words, not a close rewrite. The right depth is tuned by testing on the 50 pilot books.

- **By end of January:** concept extraction and categorisation of the 1200 books in the same library pipeline, so they are not processed again in March
- **In March:** build embeddings for the summaries and topics (with pgvector), semantic search and the smart interface for students
- **Prerequisite:** written confirmation of this approach from management or legal counsel by 18 Dec, before the first batch is processed. This confirmation must make clear that extracting summaries and keywords from the books is allowed without separate publisher permission.
- **The right to show a book to students is separate** and still depends on the copyright list.

---

## Responsibilities

| Owner | Task | Due |
|---|---|---|
| Mina / Andrew | QUEST email, access and staging environment | 4 Dec |
| Farzin | Detailed login design (token, roles, session) | 7 Dec |
| Andrew / Farzin | API contract with the SMS and Moodle | 7 Dec |
| Peter / Matt | Draft accreditation checklist, labelled required or recommended | 7 Dec |
| Academic team / Farzin | Book classification structure | 11 Dec |
| Farzin | 50 pilot books through the pipeline | 14 Dec |
| Peter / Matt | Final accreditation checklist (sets phase 1 scope) | 15 Dec |
| Academic team | Copyright list for the first batch of books | 18 Dec |
| Peter / management | Written confirmation of the concept-based smart section approach | 18 Dec |
| Academic team | Roles list: who manages which form | 18 Dec |
| Farzin | Library MVP with login and the processing pipeline | 21 Dec |
| Farzin | Load the first batch of books | 31 Dec |
| Academic team | Full list of resources and copyright, and term-routine needs | 31 Dec |
| Academic team | Form fields and responsible staff member for each form (phase 1) | 5 Jan |
| Farzin | Pipeline freeze and start of automated processing of remaining books | 8 Jan |
| Farzin | Close the library and final test | 12 Jan |
| Peter / management | Review the 41-question GDPR document and approve policies | 14 Jan |
| Farzin | Portal phase 1 and simple admin panel | 22 Jan |
| Andrew / Farzin | Integration test of login, SMS and Moodle | 22 Jan |
| IT team | Security, recovery, regression tests and evidence | 29 Jan |
| Farzin | Finish automated book processing and review results | 31 Jan |
| Matt / Peter / IT | Final readiness review | 2 Feb |
| Academic team | Full form rules: deadlines, approval steps and consequences (phase 2) | 10 Feb |
| Farzin | Phase 2 technical design | 10 Feb |
| Farzin | Shared workflow components and completing the admin panel | 12 Feb |
| Farzin | Assignment-extension and exam-extension forms | 18 Feb |
| Farzin | Leave and withdrawal forms | 23 Feb |
| IT team | Test and release phase 2 | 26 Feb |
| Management / academic team | Next term's registration date, to schedule phase 3 | 28 Feb |
| Farzin | Smart library section | 31 Mar |
| Farzin | Portal phase 3: course registration (per registration date) | March |

---

## Assumptions, Capacity and Company Commitments

### Capacity

- The minimum capacity required from the **Imperial Tech team** to deliver this plan is **60 hours per month**, from December 2026 to the end of March 2027.
  - **December to February:** library, portal phase 1 and phase 2
  - **March:** smart library section, portal phase 3, bug fixes and support
- Development is AI-assisted, under human supervision and review: manual code review, testing and a security check before every release.
- These hours include testing, review, meetings and preparing the accreditation evidence.
- OCR and building the RAG are not part of the 60 hours, and Quest Academy does not pay for them. Imperial Tech runs OCR on its own equipment, without public model tokens, and will keep doing so. The cost of OCR and of building the RAG stays with Imperial Tech.
- Work by other teams (Andrew, the IT team and the academic team) is not part of these hours.
- **March has two big tasks** (the smart section and course registration). If both are needed and the registration date is close, March capacity must be more than 60 hours.
- **If the accreditation checklist asks for more work than this capacity,** required items take priority and January capacity is increased accordingly. This decision is made before 15 Dec.

### Company commitments and the effect of delay

The dates in this plan depend on the inputs below. A delay in any of them moves later dates by the same amount:

| Commitment | Due |
|---|---|
| Access, QUEST email and staging environment (Mina / Andrew) | 4 Dec |
| Moodle admin cooperation to set up the token handoff | 7 Dec |
| Draft accreditation checklist (Peter / Matt) | 7 Dec |
| Book classification structure | 11 Dec |
| Final accreditation checklist | 15 Dec |
| Copyright list for the first batch of books | 18 Dec |
| Written confirmation of the concept-based smart section approach | 18 Dec |
| Roles list and the manager of each form | 18 Dec |
| Form fields and responsible staff member for each form | 5 Jan |
| Full form rules for phase 2 | 10 Feb |
| Next term's registration date | 28 Feb |

- The company responds to coordination and approval requests within **2 working days**.
- The phase 1 scope is locked once Peter and Matt approve it. Changing scope after that changes the dates or the working capacity.
- Bug fixes and support after the VET visit, until the end of March, are part of the same 60 hours per month. After March this is agreed separately.

---

## Accreditation Evidence (by 29 January)

- Live demo of the library and portal phase 1
- Resource catalogue and copyright records (status on 29 Jan; updated by 2 Feb)
- Architecture and access diagrams
- Test results, including role tests and unauthorised-access denial
- Proof of a successful restore from backup
- Approved privacy and data-retention documentation

---

## Risks and Mitigations

### Plan and inputs

| Risk | Mitigation |
|---|---|
| The accreditation checklist arrives late, is vague or exceeds capacity | Draft by 7 Dec and final by 15 Dec; required and recommended labels; if it exceeds capacity, a management decision on more capacity or an earlier portal start; if it does not arrive, the proposed phase 1 scope is the reference |
| The copyright list is delayed | Start in the first week of December; process only books with clear permissions |
| Key people are absent over the holidays | Finish tasks that depend on them by mid-December |
| 8 working days is too little for portal phase 1 and the admin panel | Scope based only on the checklist; login already built in December; simple forms and panel; if behind, the admin panel is reduced to a read-only list |
| Phase 2 time is short, especially if the visit asks for many fixes | Course registration is in phase 3; forms are built in order of simplicity; any form that is not ready continues with the simple phase 1 version |
| Form policies are not approved by the start of phase 2 | Collect them in January; a form without an approved policy is not built |
| March is not enough for the smart section and course registration | Concept extraction is already done; order of work follows the registration date; March capacity is increased if needed |
| Disruption to the term routine | Regression testing; release to the main server only after testing in staging |

### Login and access

| Risk | Mitigation |
|---|---|
| Token login is insecure | Short-lived, signed, one-time token; HTTPS only; short session so removal of access in Moodle takes effect quickly |
| The Moodle-password login page is attacked | Limit on attempts; the password is not stored and is only sent to Moodle for verification |
| The planned Moodle migration to DigitalOcean breaks the token connection | Connection address and key kept in configuration, not in code; login tested after every change to the Moodle address |
| Library admin passwords are weak or shared | Separate account per user; strong password hashing; password change on first login |
| A staff member can see requests they should not | Role-based from day one; access-denial test for every role; log of who viewed and changed requests |
| Forms collect sensitive student data (medical documents, leave reasons) | Role-based access control; data retention set within the GDPR document |
| The portal shows grades from Moodle that are not yet final or released | Only grades visible to the student in Moodle are shown; test with several sample students before 22 Jan |

### Book processing and the smart section

| Risk | Mitigation |
|---|---|
| Persian and Arabic search problems are found late | Test with the 50 pilot books in December |
| Poor text-extraction quality, especially on scanned PDFs | Compare tools in the first week of December; flag low-quality books for reprocessing |
| Time to process all 1200 books | Time per book is already measured on the pilot. OCR and RAG stay on Imperial Tech equipment, at Imperial Tech's cost, not Quest Academy's |
| Automated processing breaks or stops midway | Resumable queue, error log and email alert; short daily check; errors fixed once a week |
| The pipeline needs changes after 8 Jan | Full test on the 50 books and first batch in December; changes only for critical errors |
| The 1200 books are not finished by end of January | The evidence catalogue reflects the status on 29 Jan; the rest finishes in the background during 8–12 Feb |
| Automatic categorisation is wrong | Sample review; category correction page; bulk correction after processing |
| The concept-based approach is not approved legally | Written confirmation by 18 Dec; otherwise books without permission stay in the catalogue only and do not enter the smart section |
| Sending book text to an external AI service for concept extraction | Review under GDPR and data-processor agreements; prefer services that do not train on the data |
| Summaries are not deep enough for precise questions | Hierarchical summary with the main claims of each section; measured with real questions on the 50 books |
| The AI says more than what is in the summaries (hallucination) | Answers only from the summaries, citing book and chapter; otherwise "I don't have enough information" |
| Assessors ask about the smart section | The accreditation criterion is search and access to resources; the smart section is presented as a later phase with a March date |
