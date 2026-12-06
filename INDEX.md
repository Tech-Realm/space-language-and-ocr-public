<!-- lp:generated:start -->
# Language & OCR (public packs): pack index

Space `language-and-ocr-public` · category documents-research · visibility public-approved · owner waleed

## documents-research

### focus-reader 1.0.0

ADHD-friendly local book reader: bionic bold, line focus, pace mode, highlights + notes, from a PDF or text file.

Goal: Turn a book into one offline HTML page that keeps attention on one line at a time and saves highlights.

- path: `focus-reader/`
- keys: none
- tools: python3, pdftotext
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via local · reliability 7/7

### translation 1.0.0

Translate UI strings, documents and forms: agent on our plan first, our own ML endpoint next, then MT APIs; placeholder/glossary checker.

Goal: Correct translations that keep placeholders, product terms and right-to-left layout intact, without paying per call when a plan or our hardware can do it.

- path: `translation/`
- keys: ML_SERVER_URL
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via agent-plan · reliability 7/7
<!-- lp:generated:end -->
