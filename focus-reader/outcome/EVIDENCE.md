# Evidence: focus-reader

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check focus-reader`.

## Checks

```yaml
checks:
  - name: build
    run: "mkdir -p outcome/out && python3 code/build_reader.py outcome/fixtures/book.txt outcome/out/reader.html --title 'Test Book'"
    expect_stdout: "3 chapters"
  - name: page-valid
    run: "grep -q 'localStorage' outcome/out/reader.html && ! grep -q 'https://' outcome/out/reader.html && echo ok"
    expect_stdout: "ok"
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T10:14:05 | local | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T17:59:12 | local | default | darwin-a8f040c2 | PASS | 1.1 |
| 2026-12-04T17:59:13 | local | default | darwin-a8f040c2 | PASS | 0.79 |
| 2026-12-04T17:59:13 | local | default | darwin-a8f040c2 | PASS | 0.37 |
| 2026-12-04T18:11:14 | local | default | darwin-a8f040c2 | PASS | 0.27 |
| 2026-12-04T18:11:14 | local | default | darwin-a8f040c2 | PASS | 0.24 |
| 2026-12-04T18:11:15 | local | default | darwin-a8f040c2 | PASS | 0.32 |

## Inputs (fixtures)

- `outcome/fixtures/book.txt`

