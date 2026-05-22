# Group Research Trace: group-000205-ad70611bd1e9

## Scope Summary
Worker slot `49` reviewed two utility scripts in `sources/arch-packaging/aurweb/util`.
- `fix-coverage`: Python utility that copies and rewrites `.coverage` SQLite file paths from container-root `/aurweb` to configured local `aurwebdir`.
- `sendmail`: Bash test mail sink that stores stdin email payloads as serially numbered files, keyed by `PYTEST_CURRENT_TEST` when available.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/aurweb/util/fix-coverage_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/util/sendmail_research.md`

## Notes
Both files are plain text/executable scripts and were fully readable; no binary/unreadable metadata-only reports were required for this group.
