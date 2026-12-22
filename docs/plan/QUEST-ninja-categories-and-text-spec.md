# QUEST library: categories and text for all documents (spec for Ninja)

From: Farzin (ImpireX / Imperial Tech). Date: 18 December 2026.

Farzin asked Ninja to categorise all of Quest Academy's documents and to extract the text of all of
them. This spec says what to deliver, so the library can load the results without rework.

## 1. What is in scope

The source is the listing of Quest's Google Drive folders: `data/books/QUEST-drive-files.jsonl`
(one line per file: `title`, `file_id`, `library`, `folder`). It holds **59,017 files**. They are
not all books:

| Kind | Files | In scope? |
|---|---|---|
| Documents: `.pdf`, `.doc`, `.docx`, `.epub`, `.rtf`, `.txt`, `.djvu`, `.odt` | 40,768 | **Yes** |
| Images (`.tif`, `.jpg`, `.png`, …): charts, photos, single scanned pages | 11,858 | No |
| Audio and video (`.mp3`, `.mp4`, …) | 2,288 | No |
| Slides and spreadsheets (`.ppt`, `.pps`, `.xls`, …) | 2,110 | No |
| System files and others (`.db`, `.tmp`, `.ini`, fonts, no extension) | 1,993 | No |

The 40,768 documents have **31,139 distinct names**: about 9,600 are copies (the same file in two
folders, or the same book as PDF and Word). Report copies (section 3); do not process a copy twice.

**Key everything on the Drive `file_id`.** Never match by title: titles repeat and are often just
the file name.

## 2. Order of work

1. The first-batch candidates: `library/docs/pipeline/first-batch-candidates-2026-12-22.csv` (179 books).
2. Word files (`.doc`, `.docx`, 16,653): their text needs no OCR, so they are quick.
3. All other documents.

Deliver in batches (for example 1,000 documents each), so the library can load and check them as
they arrive. Every run must be resumable: a stop or crash must not redo or lose finished documents.

## 3. Deliverable A: `documents.csv` (one row per document)

| Column | Content |
|---|---|
| `file_id` | Drive file id, exactly as in the listing |
| `kind` | `book`, `article`, `sermon`, `course_material` or `other` |
| `language` | `ar`, `fa`, `en` or `other` (main language of the text, not of the file name) |
| `duplicate_of` | if this document is a copy, the `file_id` of the copy to keep; otherwise empty |
| `title` | the real title, from the title page or first pages, in its own language |
| `author` | the author if the document says it; otherwise empty |
| `publisher` | the publisher if the document says it; otherwise empty |
| `year` | 4-digit year of publication if the document says it; otherwise empty |
| `note` | why something is empty or uncertain (for example "no text", "title page missing") |

Leave a field empty rather than guess. Author, publisher and year are empty for almost all of the
catalogue today, so they are worth reading from the title page.

## 4. Deliverable B: `categories.csv` (one row per category of a document)

| Column | Content |
|---|---|
| `file_id` | Drive file id |
| `category` | **exactly** one of the six names below |
| `confidence` | a number from 0 to 1 |
| `rank` | 1 for the best category, 2 and 3 for the others |
| `basis` | `text` (decided from the document's text) or `title` (only title, folder and file name) |

The six categories (received from Tomas Samuel on 30 November 2026,
`data/books/QUEST-book-categories.md`), spelled exactly like this:

1. `Discipleship`
2. `Biblical Theology`
3. `Systematic Theology and Church History`
4. `Mission & Religions`
5. `Counseling & Pastoral Care`
6. `Leadership & Management`

Rules:

- **A document may have one, two or three categories** (Tomas's decision, 18 December 2026): one
  row each, ranked. Most documents should have one.
- No other names, no translations, no new categories. If none of the six fits, give the document no
  row in `categories.csv` and say why in `documents.csv` → `note`.
- `kind = other` (and duplicates) need no categories.
- These are suggestions. Library admins review and correct them on the review page; an admin's
  choice is never overwritten by a later run.

## 5. Deliverable C: the text of each document

One Markdown file per document, `<file_id>.md`, in the same format as the 7,688 files that already
exist in `data/book-text/quest/book-to-text/output/` (made by `book2text`, converter version 2): YAML
front matter between `---` lines, then the text as Markdown.

```
---
file_id: 1VMu4s4viaC6fqPemsE-Z3Tini4jmFvoX
title: أعطيكم فما وحكمة: طرق مبتكرة لدرس الكتاب المقدس
original_filename: أعطيكم فما وحكمة طرق مبتكرة لدرس الكتاب المقدس - انطونيوس كمال.pdf
drive_path: <folder>/<file name>
language: ar
pages: 203
chars: 124929
quality_score: 98
ocr_word_accuracy: 0.83
warnings:
  - OCR'd 199 image-only pages
converter_version: 3
---
```

- Keep the existing fields and names. `title` should be the real title (today it is often the
  `file_id`).
- **New field `ocr_word_accuracy`** (0 to 1) for any document with OCR'd pages: measured on a
  sample of pages, not estimated. The current `quality_score` is 98 even where about 17 words in 100
  are wrong, so it does not show OCR quality (see `library/docs/e4-scanned-pdf-check.md`).
- **OCR quality matters most for Bible references** (book, chapter and verse numbers), which the
  current OCR gets mostly wrong. Use a stronger Arabic and Persian OCR than the current one
  (rapidocr, CPU, 200 dpi) where possible.
- **Already extracted:** 7,688 files (6,973 of them match a catalogue PDF). Redo one only if the new
  OCR is clearly better; keep the same file name.
- Word files: plain text extraction, no OCR; `pages` may be empty.

## 6. Rules

- **The text stays on Imperial Tech's own machines and storage.** Do not send book text to public
  online services or public AI services, and do not upload it to the library server. The library
  stores only summaries, topics and categories, never the original text (rule F4). OCR and
  categorisation run on Imperial Tech's own equipment.
- Quest's files and data are confidential. No copies outside Imperial Tech's storage.
- No passwords, keys or tokens in any delivered file or log.
- Do not change the Drive files themselves.

## 7. Each batch also includes `batch-report.md`

- How many documents were done, skipped (and why: not a document, copy, unreadable) and failed.
- Average `ocr_word_accuracy`, and the documents below 0.8.
- How many documents got 1, 2 or 3 categories, and how many none.

## 8. What happens when a batch arrives (ImpireX side)

- The library checks every row: known `file_id`, exact category names, confidence in range, at most
  three categories. A bad row is reported back, not loaded.
- Categories load as agent suggestions (not admin choices). Books an admin has reviewed keep the
  admin's categories.
- The first batch is compared with the 50-book pilot, which was categorised separately by Claude, and
  with the 357 titles categorised so far (`data/books/QUEST-books-categoriesed.csv`). Large
  differences are discussed before loading the rest.
- The text files feed the summary pipeline, which makes the "Inside the book" search possible.
