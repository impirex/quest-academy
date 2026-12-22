# Manal's 24 requests: checklist

Source: Manal's reply of 9 December 2026 to the week 2 design review.
Tick a box when the item is built and checked. "Later" items are promised in the reply, with no date.

Legend: **Now** = build in the first delivery. **Later** = after the library is open. **Others** = work on the Moodle side (Andrew / Mina).

## Language and categories

- [ ] 1. English is the default; Moodle language (Persian or Arabic) opens in that language; switcher: English, Persian, Arabic. English version of all screens. **Now**
- [x] 2. A book can sit in more than one of the six categories. Confirm with Tomas. **Now**
  - Tomas confirmed multiple categories per book (reported by Farzin, 18 December 2026); the library already supports it (`book_categories`).
- [ ] 11. "View all" list of the whole library, in pages. **Now**

## Search

- [ ] 3. Search covers title, author and publisher. **Now**
- [ ] 6. Normal search for title, author, publisher; the librarian answers questions in the student's own words. **Now**
- [ ] 8. Arabic and Persian books both visible to every signed-in student; language filter narrows. **Now**
- [ ] 15. Limit search to title, author, publisher or year. **Now**
- [ ] 15. AND, OR, NOT and exact phrases in quotes. **Now (between other work)**
- [ ] 15. ISBN search, for books that have an ISBN. **Now (between other work)**
- [ ] 16. Normalise hamza, alif forms, alif maksura, taa marbuta, ye and kaf; ignore diacritics; show original spelling. **Now**
- [ ] 17. Sort by best match, title, newest year. **Now**
- [ ] 17. Sort by most opened. **Later (needs student use)**
- [ ] 18. Zero results: keep the query, suggest a shorter search or spelling. **Now**
- [ ] 18. "Request this book" form. Need: who receives the requests. **Later**
  - Recipient: Decided by Farzin, 18 December 2026: requests are saved in the library and listed on an admin "Book requests" page for all library admins; an optional email goes to an address held in a setting. If Manal names someone else, only the setting or an admin account changes. Tell Manal in one line. The form itself is not built yet.

## Results and book page

- [x] 4. Title opens the book page; Read button opens the book. **Now**
  - Read button done 18 December 2026 on the app branch `feat/week3` (not yet deployed).
- [ ] 5. Copyable citation in APA, Chicago and Harvard on the book page. **Now**
- [ ] 5. Export selected results as RIS and BibTeX. **Later**
- [ ] 13. Download the results list as PDF or CSV. **Later**
- [ ] 19. Short description on the book page when the book has one. **Now**
- [ ] 19. Descriptions for books that have none. **Later**

## Reading, phone, accessibility

- [ ] 20. Search pages and reader work on phones. **Now**
- [ ] 21. Real text, named buttons, keyboard access on search pages and reader. **Now**
- [ ] 21. Text-size control inside the reader. **With reading screen**

## Moodle links and tracking

- [ ] 12. A course-page link opens one chosen book, signed in automatically. **Now**
- [ ] 12. Links to a chapter or page range. **With reading screen**
- [ ] 12. Faculty picker that places links on the Moodle course. **Later, with Others**
- [ ] 22. Mark a Moodle activity complete via API; agree what counts as complete. **Later, with Others**
- [ ] 22. Count of a course's students who opened the assigned book. **Later**
- [ ] 14. Faculty features (assigned readings, counts). **Later, with 12 and 22**

## Help and monitoring

- [ ] 7. Librarian on the search page works as the instant help. **Now**
- [ ] 9. Google Analytics on the library, with cookie notice. Wait for the privacy review (14 January). **After review**
- [ ] 9. Google Analytics on Moodle, if wanted. **Others**
- [ ] 9. Live chat block (MyLiveChat style) on Moodle. **Others**
- [ ] 10. Moodle Helpdesk block. **Later, with Others**

## Other

- [ ] 23. Admin views (reports, dashboards) are separate from the student PDF. No action beyond the admin screens already planned.
- [ ] 24. Promo video above the search. Waiting for Manal to send the video or link.

## Open questions

- [x] Tomas: one category per book, or more than one?
  - Tomas confirmed multiple categories per book (reported by Farzin, 18 December 2026).
- [x] Manal: who receives "Request this book" messages?
  - Decided by Farzin, 18 December 2026: requests are saved in the library and listed on an admin "Book requests" page for all library admins; an optional email goes to an address held in a setting. If Manal names someone else, only the setting or an admin account changes. Tell Manal in one line.
- [ ] Manal: send the promo video or link.
- [ ] Andrew / Mina: SSH with sudo on the company server, and the staging environment.
  - Staging: not needed for now (Farzin, 18 December 2026). SSH with sudo is still open.
