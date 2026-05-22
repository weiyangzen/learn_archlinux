# Group Research Trace: `group-000542-9a39e1c1d75f`

## Scope summary
Reviewed three pacman script localization catalogs under `sources/arch-packaging/pacman/scripts/po/`:
- `de.po` (German)
- `el.po` (Greek)
- `en_GB.po` (English UK)

All three files were read end-to-end and analyzed for:
- gettext header/config metadata,
- reference integration surface (`#:` source mappings),
- format-sensitive flags (`sh-printf-format`),
- translation completeness via `msgfmt --statistics`,
- untranslated entry concentration/risk.

## Cross-file findings
- Structural parity is high across all three catalogs: 378 `msgid`, 380 `msgstr`, 2 plural entries, 202 `sh-printf-format` flags.
- Integration concentration is consistent across locales: `makepkg.sh.in`, `pacman-key.sh.in`, and `repo-add.sh.in` dominate references.
- Completeness differs:
  - `de`: 372 translated / 5 untranslated
  - `el`: 358 translated / 19 untranslated
  - `en_GB`: 376 translated / 1 untranslated
- Highest operational risk is untranslated diagnostics in `el` (signature/lint/lock and advanced build validation paths).

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/pacman/scripts/po/de.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/po/el.po_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/po/en_GB.po_research.md`

## Notes
- No non-text/binary files in this group; no provenance-only reports required.
