# Research: sources/arch-packaging/archinstall/archinstall/locales/hu/LC_MESSAGES/base.mo

## Purpose
Compiled GNU gettext catalog (`.mo`) for Hungarian (`hu`) UI strings used by `archinstall`. This is the runtime artifact loaded by gettext in production/installer execution.

## File Metadata / Provenance
- Path: `sources/arch-packaging/archinstall/archinstall/locales/hu/LC_MESSAGES/base.mo`
- Type: GNU message catalog (little endian), revision 0.0
- Size: 62,766 bytes
- Mode: `-rw-r--r--`
- Modified: 2026-05-22 11:16:33 (local)
- SHA-256: `f617161ef8729a4baed58e8ada1f37a5fc37c39a32be888dba5ddd71717142e5`
- Catalog index count (from `file`): 572 messages

## Important Symbols / Config Shape
- Binary gettext lookup table (msgid -> msgstr) for domain `base` semantics.
- Encodes installer prompts, menu labels, warnings, partitioning and encryption flow text, profile and networking text, plus recent UI features (HSM/FIDO2/U2F, LVM, UKI, removable bootloader path, parallel downloads, mirror/custom repo UI).
- No source-level symbols; operationally depends on matching msgids in Python code and locale domain wiring.

## Dependencies
- Built from sibling source catalog: `base.po`.
- Consumed by GNU gettext-compatible loaders (Python gettext at runtime in `archinstall`).
- Requires locale path/discovery to resolve `hu/LC_MESSAGES/base.mo`.

## Integration Role
- Final runtime localization payload for Hungarian users.
- Must stay synchronized with `base.po` and upstream msgids; stale compile output causes untranslated fallback to English or outdated strings.

## Risks
- Binary is opaque in code review; drift can occur if `.po` changes without recompilation.
- Placeholder-sensitive strings (e.g., `{}`, `{max_downloads}`) can break formatting if upstream msgids change and compiled catalog is stale.
- Duplicate/near-duplicate msgids in source catalog increase translator maintenance burden and chance of inconsistent UX if not reconciled upstream.

## Study Notes
- Directory context contains exactly `base.po` + `base.mo`, indicating a standard gettext pair for this locale/domain.
- For verification workflows, use `msgfmt -cv` against `base.po` and regenerate `.mo` as needed; treat this file as derived artifact rather than primary editing target.
