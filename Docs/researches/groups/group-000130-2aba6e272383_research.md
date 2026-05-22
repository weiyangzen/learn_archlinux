# Group Research Trace: `group-000130-2aba6e272383`

## Scope Summary
This group covers Archiso man-page documentation inputs for `mkarchiso`: one main man-page source and one substitution-variable include file. Together they define user-facing CLI semantics and documented default values.

## Files Reviewed
- `sources/arch-packaging/archiso/man/mkarchiso.1.rst`
- `sources/arch-packaging/archiso/man/variables.rst`

## Per-file Research Docs Written
- `Docs/researches/sources/arch-packaging/archiso/man/mkarchiso.1.rst_research.md`
- `Docs/researches/sources/arch-packaging/archiso/man/variables.rst_research.md`

## Group-level Notes
- Documentation structure uses `.. include:: variables.rst` to centralize defaults and references.
- Accuracy depends on synchronization between these docs and `mkarchiso` runtime defaults/flag behavior.
- No binary/unreadable files were present in this group.
