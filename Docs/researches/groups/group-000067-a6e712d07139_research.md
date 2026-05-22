# Group Research: group-000067-a6e712d07139 (worker slot 13)

## Group Scope
Manifest includes Turkish locale assets for `archinstall` base messages:
- One compiled binary gettext catalog (`base.mo`)
- One editable gettext source catalog (`base.po`)

## Cross-File Summary
- `base.po` is the authoritative translation source; `base.mo` is the compiled runtime artifact consumed by gettext at install/runtime UI execution.
- Both files align on core metadata (Turkish language, plural form rules, Poedit generator, same revision date context).
- Catalog coverage is broad (installer prompts, partitioning, encryption, network, profiles, post-install actions), with fuzzy entries and minor consistency risks concentrated in `.po` quality rather than `.mo` structure.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/locales/tr/LC_MESSAGES/base.mo_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/locales/tr/LC_MESSAGES/base.po_research.md`

## Notes
- Output paths preserve source tree shape under `Docs/researches/<source_path>_research.md`.
- No non-research files were modified.
