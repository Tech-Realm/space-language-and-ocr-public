# focus-reader

## Goal

Turn a book into one offline HTML page that keeps attention on one line at a time and saves highlights.

## Steps

1. `python3 code/build_reader.py book.pdf reader.html --title 'Book'` (PDF via pdftotext -layout).
2. Check chapters were detected; else pass `--chapter-regex` for that book's heading style.
4. Export highlights as markdown from the toolbar.

## Edge cases

- Two-column PDFs interleave lines with -layout; try without -layout.
- Highlights live in the browser's localStorage for that file path.

## Don'ts

- Don't put copyrighted books into any shared repo; build readers locally.
