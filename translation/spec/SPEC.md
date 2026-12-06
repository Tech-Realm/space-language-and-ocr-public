# translation

## Goal

Correct translations that keep placeholders, product terms and right-to-left layout intact, without paying per call when a plan or our hardware can do it.

## Steps

1. Extract strings into JSON/ARB (Flutter gen-l10n: one ARB per locale).
2. Translate with the agent on our Claude/Codex plan in batches of ~100 keys, giving the glossary (product names stay as is).
3. Or use our own ML server's `/translate` endpoint for bulk; MT APIs (Google/MyMemory) only as last fallback (slow 5-20 s, can fail on new strings).
4. `python3 code/i18n_check.py en.json es.json --glossary glossary.json` must pass (keys, placeholders, untranslated, glossary).
5. RTL locales (ar, ur): check layout in the app; mirror icons where needed.
6. Have a native speaker skim legal/medical text; mark machine-translated content where required.

## Edge cases

- Plurals and gender: ICU messages need care; keep the {count, plural, ...} structure.
- Merge conflicts in ARB files: resolve as an l10n key in all locales at once.
- UI that shows translations live should show 'Translating...' while waiting on slow MT.

## Don'ts

- Don't send documents with personal data (IDs, bank slips) to cloud OCR/translation when a local route works.
- Don't put keys in code; env NAMES only, values in the vault.
- Don't translate brand/product names (glossary).
- Don't ship a locale with failing i18n_check.
