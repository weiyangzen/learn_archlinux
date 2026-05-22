# Research: `sources/base-system/bash/po/zh_TW.gmo`

## Purpose
`sources/base-system/bash/po/zh_TW.gmo` is the compiled GNU gettext message catalog for Bash Traditional Chinese (`zh_TW`). It provides localized runtime strings used by Bash for diagnostics, help text, prompts, and builtin messages.

## File Provenance and Metadata
- Path: `sources/base-system/bash/po/zh_TW.gmo`
- Type: GNU message catalog (`.gmo`/`.mo`), little endian
- Size: `118863` bytes
- Mode: `-rw-r--r--`
- Modified time: `May 22 2026 12:13:09`
- SHA-256: `5fa4abd414259909b2bd94a1a28d9034983c80f82119f5642096555262c75f3a`
- Catalog count (from `file`): `534 messages`

## Important Symbols / Config Signals
- Gettext header (decoded via `msgunfmt`) indicates:
  - `Project-Id-Version: bash 5.2-rc1`
  - `Language: zh_TW`
  - `Content-Type: text/plain; charset=UTF-8`
  - `Plural-Forms: nplurals=1; plural=0;`
  - `X-Generator: Poedit 3.2.2`
- Representative translated keys include core Bash runtime/error messages (e.g., timeout auto-logout, invalid option, builtin/function identification, assignment/expansion errors).

## Dependencies
- Build-time toolchain: GNU gettext utilities (notably `msgfmt`/`gmsgfmt`) to compile `.po` into `.gmo`.
- Source dependency: paired human-editable file `sources/base-system/bash/po/zh_TW.po`.
- Runtime dependency: Bash i18n lookup via locale selection (`LANG`/`LC_MESSAGES`) and gettext catalog loading.

## Integration Role in Repository
- This file is an artifact in `sources/base-system/bash/po/`, alongside many locale catalogs listed in `LINGUAS` (includes `zh_TW`).
- `Makefile.in.in` in the same directory defines `.po -> .gmo` generation rules using gettext message formatting.
- In packaging/build workflows, this catalog is installed with locale resources so Bash can emit Traditional Chinese output when the locale matches.

## Risks and Maintenance Notes
- Binary artifact drift risk: committed `.gmo` can diverge from `zh_TW.po` if recompilation is skipped or tool versions differ.
- Encoding/escape handling risk: `msgunfmt` emits warnings about escape sequences (`\a`, `\r`) in some messages; these should be intentional and reviewed during translation updates.
- Reproducibility risk: gettext/msgfmt version differences can change binary output (affects checksums and deterministic builds).

## Study Notes
- This is a readable-with-tool binary, not source text; direct line-based review is not meaningful without gettext utilities.
- For semantic translation review, use `zh_TW.po`; for packaging/runtime validation, verify this compiled catalog is regenerated from the current `.po` and installed into the correct locale path.
