# Research: `base.po`

## Source
- Path: `sources/arch-packaging/archinstall/archinstall/locales/he/LC_MESSAGES/base.po`
- Type: GNU gettext PO text catalog (UTF-8)
- Size: 67,459 bytes
- Lines: 2,294
- SHA-256: `18eba2297156e9a7c33501d3833ee267441f66e9e04cd321840b8b1ef362cac7`
- Mtime: `2026-05-22 11:16:33` (local workspace time)

## Purpose
Primary Hebrew localization source for `archinstall`. Translators edit this file; build tooling compiles accepted translations into `base.mo`.

## Important Symbols / Config
- PO header fields:
  - `Language: he`
  - `Content-Type: text/plain; charset=UTF-8`
  - `X-Generator: Poedit 3.5`
  - `Last-Translator: Yaron Shahrabani <sh.yaron@gmail.com>`
- Translation status (`msgfmt --statistics`):
  - `454 translated`
  - `95 fuzzy`
  - `125 untranslated`
- Quick quality indicators:
  - Fuzzy marker count: `95`
  - Empty `msgstr ""` occurrences: `154` (includes untranslated entries and header pattern)
  - `msgfmt --check --check-format` produced no format-check errors.
- Uses python formatting semantics in many entries (`#, python-brace-format`, `{}` placeholders), requiring placeholder-safe translations.

## Dependencies
- GNU gettext toolchain (`msgfmt`, `msgattrib`, runtime gettext).
- Upstream `archinstall` msgid inventory (installer menus/prompts/errors).
- Translator workflow/tooling (Poedit metadata present).

## Integration Role
- Canonical Hebrew language source in `archinstall/locales/he/LC_MESSAGES`.
- Feeds runtime UX across major installer surfaces:
  - Storage/partitioning (including BTRFS, LUKS, LVM, HSM/FIDO2)
  - Network setup (interfaces, DHCP/static, mirrors)
  - Profile/desktop/server selection
  - Bootloader, kernel, locale, and post-install flow prompts

## Risks
- Non-trivial localization debt remains (95 fuzzy + 125 untranslated), so mixed Hebrew/English UX is expected.
- Some strings appear partially untranslated or with terminology drift (e.g., mixed wording for similar actions), increasing cognitive friction.
- RTL text plus embedded technical tokens (`/boot`, `CTRL+C`, `{}`) can introduce rendering/readability issues in TUI contexts.
- Newer feature areas (help keymap, Wi-Fi onboarding, credential encryption, removable bootloader flows) show many untranslated/fuzzy entries, indicating probable gaps for recent functionality.

## Study Notes
- Catalog scope is broad and operationally central: this file affects nearly every interactive decision screen during install.
- Compiled sibling `base.mo` currently reflects translated subset only (as expected for gettext compilation behavior).
- High-value follow-up for maintainers: prioritize fuzzy/untranslated strings tied to security/network/boot flows to reduce user error risk.
