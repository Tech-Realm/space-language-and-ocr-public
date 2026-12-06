# Evidence: translation

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check translation`.

## Checks

```yaml
checks:
  - name: good-passes
    run: "python3 code/i18n_check.py outcome/fixtures/en.json outcome/fixtures/es-good.json --glossary outcome/fixtures/glossary.json --allow-same appTitle"
    expect_stdout: "0 error"
  - name: bad-fails
    run: "python3 code/i18n_check.py outcome/fixtures/en.json outcome/fixtures/es-bad.json --glossary outcome/fixtures/glossary.json --allow-same appTitle"
    expect_exit: 1
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T10:14:05 | agent-plan | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T17:59:12 | agent-plan | default | darwin-a8f040c2 | PASS | 0.39 |
| 2026-12-04T17:59:12 | agent-plan | default | darwin-a8f040c2 | PASS | 0.39 |
| 2026-12-04T17:59:13 | agent-plan | default | darwin-a8f040c2 | PASS | 0.51 |
| 2026-12-04T18:11:15 | agent-plan | default | darwin-a8f040c2 | PASS | 0.2 |
| 2026-12-04T18:11:16 | agent-plan | default | darwin-a8f040c2 | PASS | 0.52 |
| 2026-12-04T18:11:16 | agent-plan | default | darwin-a8f040c2 | PASS | 0.23 |

## Inputs (fixtures)

- `outcome/fixtures/en.json`
- `outcome/fixtures/es-bad.json`
- `outcome/fixtures/es-good.json`
- `outcome/fixtures/glossary.json`

