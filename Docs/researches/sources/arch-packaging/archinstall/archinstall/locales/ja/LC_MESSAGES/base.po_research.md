# Research: sources/arch-packaging/archinstall/archinstall/locales/ja/LC_MESSAGES/base.po

## Purpose
Primary Japanese translation source for `archinstall` using GNU gettext `.po` format. It maps installer English UI/message keys (`msgid`) to Japanese strings (`msgstr`) and is the canonical source compiled into `base.mo`.

## Important Symbols and Config
- File header metadata (gettext):
  - `Language: ja`
  - `Content-Type: text/plain; charset=UTF-8`
  - `X-Generator: Poedit 3.8`
  - `Last-Translator: UTUMI Hirosi <utuhiro78@yahoo.co.jp>`
  - Several header fields are currently blank (`Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language-Team`).
- Structural counts from full-file scan:
  - `2399` lines total
  - `372` active `msgid` entries (includes header block)
  - `371 translated messages` reported by `msgfmt --statistics`
  - `363` obsolete entries (`#~ msgid ...`)
  - `55` active `python-brace-format` flags
  - No active `fuzzy` markers detected
  - No plural-form entries (`msgid_plural`/`msgstr[n]`) detected
- Content domains covered by active strings:
  - Installer navigation and confirmation UI
  - Disk partitioning, encryption (LUKS/LVM/HSM/FIDO2), Btrfs options
  - Bootloader/UKI and UEFI flows
  - Network setup (manual/IP/Wi-Fi/NetworkManager)
  - Package/profile/repository selection
  - Credential/password/U2F flows
  - Error/warning/reporting and log-upload messages

## Dependencies
- GNU gettext toolchain (`msgfmt`) for compile-time validation and `.mo` generation.
- `archinstall` runtime gettext lookup using locale directory convention: `locales/ja/LC_MESSAGES/base.*`.
- Placeholder-bearing strings rely on Python brace formatting contract (`{}` tokens).

## Integration Role
- This is the editable localization source that translators maintain.
- It is compiled into Japanese runtime catalog (`base.mo`) consumed by installer TUI/UI code.
- Works in parallel with peer locale catalogs for other languages in the same tree.

## Risks
- High obsolete-string volume (`#~`) increases maintenance noise and can hide stale terminology.
- Placeholder safety requires strict preservation of `{}` token count/order in `python-brace-format` entries; mistakes can cause runtime formatting failures.
- Blank header lifecycle fields reduce traceability of translation freshness.
- A few terms remain intentionally/unintentionally English (`Yes`, `No`, some product tokens), which can cause style inconsistency.

## Study Notes
- Validation command succeeded: `msgfmt --check-format --statistics ...` (no format errors, 371 translated messages).
- When editing, keep newline semantics and trailing prompt spaces where present (for example labels ending with `: `).
- Prefer periodic cleanup/pruning of obsolete entries during translation refresh cycles to keep review signal high.
