# Quest Academy e‑Library — Design specification

**Reference review:** 8 December 2026 · Quest Academy Learn signed in, MENATE Digital Library in visitor mode  
**Deliverable:** A responsive e‑Library design that works from Quest Academy Learn and as a standalone destination.

## 1. Product goal

Give learners a single place to discover, open, and return to theological and course-related resources. The main journey is **open Library from Learn → search or browse → inspect a record → read or follow the official access link**. The learner dashboard should make it easy to resume reading and find saved items. Preserve the Academy's multilingual experience and familiar institutional colours in a distinct, library-first interface.

**First release:** Library home, search and browse, resource detail, an access handoff or first-party reader according to rights, and personal saves and recent reading when identity is available. Ship a Learn Home entry first. Add a Dashboard entry and course reading lists when the Academy confirms how links and course mappings can be maintained.

## 2. What the current sites show

### Quest Academy Learn — signed in

| Screen | Observed behaviour | Implication for the app |
|---|---|---|
| [Learn Home](https://qaintl.org/Learn/?redirect=0) | The top utilities include notifications, messages and an account menu. The main navigation has **خانه** (Home), **میز کار** (Dashboard) and **درس‌های من** (My Courses). A promotional carousel precedes the content. The page has a **MENATE Library** heading and an English deep link to MENATE, which opens a new tab. | Put a named **Library / کتابخانه** entry where learners can find it quickly. Label the external MENATE destination and preserve back navigation. |
| [Dashboard](https://qaintl.org/Learn/my/) | The **گاه‌شمار فعالیت‌ها** activity timeline opened with **Next 7 days** and date sorting, had search by activity type or name, and displayed an empty in-progress state. **تقویم** (Calendar) is a monthly grid with a course selector, month controls, a new-event action and links to the full calendar and subscriptions. The block drawer showed **تابلوی اعلانات** (Announcements) and **دسترسی‌های اخیر** (Recently Accessed), with quiz, lesson-note and video items in the reviewed session. | Use the familiar “Recently accessed” concept for library items. A dashboard library entry should coexist with the LMS timeline and calendar. |
| [My Courses](https://qaintl.org/Learn/my/courses.php) | Course Overview showed a status filter, course search, name sort and a Cards display selector. Status choices included all except hidden, in progress, future, past, starred and hidden. The in-progress view was empty in the reviewed session. Changing to all except hidden revealed two course cards. | A course reading-list link can carry a course context into the library. Keep library search and resource filters specific to library content. |
| Account and locale | The session used Persian with HTML `lang="fa"` and `dir="rtl"`. The account language menu offered English, French, Arabic and Persian. The footer identifies Moodle and LMSACE. | Treat locale and reading direction as part of the app shell. Confirm identity and course-access integration with the Moodle administrator. |

**Measured Academy desktop reference:** At a 1,126 × 712 CSS-pixel viewport, the signed-in dashboard had a 61 px blue utility bar, a separate white navigation area and a broad vertical stack of white content panels. Body text computed to 17 px in the theme's `alegreyasansR` family, with the page title about 29 px bold in `alegreyasansM`. Brand blue was `#003889`, the page surface was `#FFFFFF`, body text `#656565` and panel borders `#E5E5E5`. The observed font declarations do not establish which fallback rendered Persian glyphs. Sizes are desktop observations.

### MENATE Digital Library — visitor

| Screen | Observed behaviour |
|---|---|
| [Library Home](https://library.menate.org/?lang=en) | The header identified the session as **Visitor** after following the link from signed-in Learn. The public UI offered **Sign In**, **Become a Member**, and English, Arabic and French locale choices. The main search defaulted to **in Full Text** with Title, Author and Subject alternatives. An **Advanced Search** link and a virtual keyboard control were present. |
| Browse | MENATE offers [By Subject](https://library.menate.org/Browse/Subject), [By Title](https://library.menate.org/Browse/Title) and [By Publisher](https://library.menate.org/Browse/Publisher). The reviewed Title screen exposed a Journals link, a journal-title filter and ascending or descending title and publisher sorts. |
| [Advanced Search](https://library.menate.org/Search/Advance) | The search starts with a Title row and an add-row control. Field choices included FullText, Abstract, Keywords, Author, DocumentID, PISSN, EISSN, DOI, ISBN, BISAC, Speaker and Available in Print Format. Refinements included publication year, document type (Book, Article), publishing country, document language, journal, main topic and publisher. The topic facet exposed And, Or and Not. Persian was listed as a **document language**. Pars Publications was listed as a publisher. |
| [Search Results](https://library.menate.org/Search/Result?q=&sf_2_0_2=Bible&opsf_2_0=1) | An advanced Title search for `Bible` reached the results page and returned an empty state in the visitor session. The page showed a query chip, a search-within-results control and Publisher and Main Topics refinements. Sort, result permalink and mass download were disabled in this state. This single search does not establish catalog coverage or visitor search permissions. |
| [About the eLibrary](https://library.menate.org/AbouteLibrary) and [Sign In](https://library.menate.org/Account/Login) | MENATE describes its collection as Arabic theological books and articles with full-text search and online interaction. Its sign-in form accepts username or email and password. Visitor-facing account messaging advertises an author's dashboard, bookshelf, highlighting/annotation and download/print features. Their member screens, entitlements and quotas require verification with a MENATE account. |

The signed-in Learn session did not carry through to the MENATE visitor session in this review. The Academy dashboard evidence above is from inside Learn. The MENATE evidence covers public pages and search controls. A populated result, item detail, reader and member dashboard were unavailable for direct inspection in the reviewed session.

## 3. Proposed app structure

| Route | Screen | Content and primary action |
|---|---|---|
| `/library` | Library Home | Prominent labelled search, scope selector, browse links for Subjects, Titles and Publishers, and recently opened resources for returning learners. Primary action **Search library**. |
| `/library/search` | Search Results | Query and scope, result count when supplied by the catalog, applied filter chips, sort, resource list and pagination. Each resource shows title, author, type, language, year where available and access status. Primary action **View resource**. |
| `/library/search/advanced` | Advanced Search | Add fielded search rows. Provide explicit Boolean operators between rows and a year range. Include type, language, subject, publisher and journal filters where data supports them. Primary action **Search**. |
| `/library/browse/:facet` | Browse | Subject hierarchy, alphabetical title index or publisher directory. Choosing a value opens the filtered list and keeps the value visible. Provide locale-aware index labels. |
| `/library/items/:id` | Resource Detail | Cover when licensed, original title, contributors, language, type, publisher, year, description, identifiers, subjects and citation details. Display supported actions and their access requirements. Primary action **Read online** or **Open in MENATE**. |
| `/library/me` | My Library | **Saved items** and **Recently opened**. Show **Continue reading** only if a position can be captured and restored. Primary action **Resume** or **Open resource**. |
| `/library/courses/:courseId` | Course Reading List | Academy course name and librarian- or instructor-curated resources, grouped by course section if provided. Gate private lists by course capability. Add this route after an approved course mapping is available. |

**Desktop:** Use a compact Academy-branded header with Library, Browse, My Library and language/account controls. Put filters beside results on the logical start side. Use a single main content column for records, with a secondary cover and actions area where space allows.

**Mobile:** Keep search visible near the top. Collapse global navigation into a menu and filters into an accessible drawer. Show active filters and a clear reset above one-column results. Use a clear primary action on resource detail. Preserve query, filters, page and focus when a learner returns from a record.

## 4. Search and access behaviour

- Default to **All fields** for the app. Offer **Title**, **Author** and **Subject**. Show **Full text** when indexing or the provider supports it. Enter submits the search. Persist shareable query, scope, filters, sort and page in the URL. Reset to the first page when query, filters or sort change.
- Match Persian and Arabic character variants and common diacritic differences in the search index. Preserve original text in display and citation. Rank exact title matches and make the relevance sort available when supported. Default alphabetical views to the locale's sort order.
- Show selected filters as removable chips. Use OR within one facet and AND across facets for basic search. Keep advanced Boolean choices explicit. When no matches are returned, retain the query and offer broader scope, removing a filter or clearing filters. Give provider failures their own retry state.
- Resolve each record's access as **read in app**, **open at provider**, **sign-in required** or **unavailable**. Show download and print only when explicitly permitted. Display an external-link indicator for MENATE and explain that MENATE may require separate sign-in. Keep the learner's search and selection when they return.
- A first-party reader requires licensed files and enforced delivery permissions. For an external MENATE record, record an open in My Library if allowed. Show page-level progress or annotations only with a supported and authorised provider integration.
- Save and unsave items idempotently. Require sign-in for personal data. Show distinct states for an empty shelf, session expiry, access denied, a removed resource, and provider downtime. When the app can authenticate the user, return them to the original destination after sign-in.

## 5. Visual and multilingual direction

| Token | Proposed choice |
|---|---|
| Brand | Academy blue `#003889` for primary actions and active navigation. Confirm approved logo variants before release. |
| Surfaces | White `#FFFFFF` panels on a soft `#F5F7FB` background. Use `#DCE3EE` for subtle separators and `#64748B` where control boundaries need stronger contrast. |
| Text | `#17263E` for primary copy and `#475569` for metadata. Pair colour with text or an icon for all access states. |
| Typography | Inter or a system sans for Latin. Trial Vazirmatn for Persian and a matching Arabic face such as Noto Sans Arabic. Use 16 px body text, 14 px metadata, 24 px section headings and 32 px page titles as starting points. |
| Layout | 8 px spacing scale, 12 px card radius, 44 px touch targets and a 1,200 px main-content maximum. Use consistent cover aspect ratios with a neutral fallback. |

**Locale coverage:** Plan for Persian and Arabic (RTL), English and French (LTR). Confirm which locale set is required at launch. Set page direction from UI locale and use logical CSS properties. Isolate mixed-script titles, identifiers and contributor names with `bdi` or `dir="auto"`. Keep UI language independent of the document-language filter. Localise dates, numbers and sorting while preserving bibliographic values. Support keyboard navigation, visible focus, labelled controls, sequence-preserving RTL layouts and live announcements for search, filtering and save feedback. Target WCAG 2.2 AA.

## 6. Data, ownership and integration

- **Catalog record:** Stable ID, source and provider ID, canonical access URL, title and optional translated title, contributor names and roles, document type, language codes, subjects, publisher, country, year, journal when relevant, summary, optional cover and bibliographic identifiers. Maintain edition-level records where licensing or formats vary.
- **Access policy:** Keep discovery visibility, provider entitlement and read/download/print rights separate. Use the server to enforce rights for hosted files. Published course associations are a separate relationship between a course and a resource.
- **Personal records:** Associate saved items and recent opens with a stable user identity and item ID. Store reading progress only for supported readers. Proposed roles are learner, librarian/catalog editor and administrator. Add instructor curation if course owners will manage reading lists.
- **Initial integration:** Link to the app from Learn and retain approved MENATE links. Until catalog rights and a data feed are confirmed, use approved local metadata and supported provider links as the catalog source. Treat Moodle identity reuse, course access and MENATE membership as separate integration decisions.
- **Deferred until verified:** MENATE member dashboard parity, automatic sign-in, provider-side bookshelf synchronisation, highlighting and annotation, bulk download, print quotas and importing or indexing MENATE full text.

## 7. Release checks

1. A signed-in learner can find the Library entry in Learn and reach the app. A course-context entry point opens the right reading list when enabled.
2. A learner can search by title or author, filter by document language and type, open a result, and return to the same result position and filters. Test with Persian characters and mixed Persian, Arabic and Latin metadata.
3. Empty searches, unavailable provider responses and permission failures show distinct messages. Disabled actions have an understandable reason or an available next action.
4. With a verified app identity, saving twice produces one saved item. Another user cannot see it. A supported reopen restores progress. An external record has an explicit provider handoff.
5. At 360 px mobile and desktop widths, RTL and LTR layouts remain usable without horizontal scrolling. Search, filtering, resource actions and the mobile drawer are operable by keyboard.
6. Verify MENATE item and member screens with authorised access before committing to feature parity. Confirm branding assets, catalog/data rights, identity, course mapping, and launch locales with Quest Academy and MENATE before implementation depends on them.
