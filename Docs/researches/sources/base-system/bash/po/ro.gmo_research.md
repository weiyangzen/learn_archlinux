# Research: sources/base-system/bash/po/ro.gmo

## Purpose
Compiled GNU gettext message catalog (`.gmo`) for Romanian (`ro`) localization of Bash user-facing messages, diagnostics, and help text. This is a generated runtime artifact, not source code edited directly.

## Provenance and Metadata
- Source path: `sources/base-system/bash/po/ro.gmo`
- File type: `GNU message catalog (little endian), revision 0.0`
- Size: `197068` bytes
- Message count: `613` (from `file` catalog header)
- Project marker in header: `Project-Id-Version: bash 5.3-rc2`
- Locale metadata seen via `msgunfmt`: `Language: ro`, `PO-Revision-Date: 2025-06-03 19:37+0200`, `X-Generator: Poedit 3.5`
- MD5: `1f05c2ef13367a259a7f764717d4a6ce`
- SHA-256: `08a9e628435f2b94bab77270eef99fe4740d43a75171df3e177ff8433a7bb0a8`

## Important Symbols / Config
- Standard gettext MO index tables map `msgid` -> `msgstr` for Bash text domain content.
- Header includes Romanian plural rule: `nplurals=3; plural=(n==1 ? 0 : (n==0 || ((n%100) > 0 && (n%100) < 20)) ? 1 : 2);`.
- Catalog contains translated shell errors/options/help strings, including placeholders (`%s`, `%d`, `%lu`) that must remain format-safe.

## Dependencies
- Built from gettext tooling (`msgfmt`) using Bash PO/POT sources in `sources/base-system/bash/po/`.
- Loaded at runtime by gettext/libintl when Bash runs under Romanian locale settings.
- Coupled with neighboring i18n build files (`LINGUAS`, `Makevars`, `Makefile.in.in`) and Romanian PO source (`ro.po`).

## Integration Role
- Provides Romanian localization in the base-system Bash package without changing shell execution logic.
- Participates as a deployable binary asset in localization packaging; selection is locale-driven at runtime.

## Risks
- Binary is hard to review directly; stale compilation against newer message IDs can cause partial English fallback.
- Placeholder/order mismatches in translations can introduce runtime formatting issues in diagnostics.
- `msgunfmt` emitted warnings about control-character escapes (`\a`, `\r`) in messages; likely inherited from upstream strings but worth monitoring in localization QA.
- Drift risk between `ro.po` and `ro.gmo` if regeneration steps are skipped in release workflows.

## Study Notes
- For maintenance, prefer reviewing `ro.po` plus deterministic rebuild instead of editing `.gmo`.
- Quick integrity checks for this artifact: `file`, hash comparison, `msgunfmt` header sanity, and spot checks for critical Bash error strings.
- Directory context confirms this file is one of many locale catalogs in the Bash `po` tree, indicating standard gettext integration rather than project-specific custom format.
