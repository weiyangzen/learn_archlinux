## File: `sources/base-system/networkmanager/po/ro.po` (chunk `25a5bf337f2c-00002-of-00002`)

**Purpose**
- Romanian (`ro`) gettext catalog for NetworkManager user-facing strings.
- This chunk is mostly nmcli/nmtui CLI/TUI help text, errors, status labels, and setting descriptions (especially `settings-docs.h.in` property docs).

**Important symbols/configuration**
- `msgid` / `msgstr`: source English and Romanian translation.
- Source mapping via `#:` to C files and line numbers (for example `src/nmcli/connections.c`, `src/nmtui/...`).
- Format/translation control markers present here:
- `#, c-format` (must preserve `%s`, `%d`, `%u`, `%lld`, etc.).
- `msgctxt` (context-specific translations, e.g. Wi-Fi labels).
- `msgid_plural` + `msgstr[0..2]` (Romanian plural forms).
- `#, fuzzy` flags and many empty `msgstr ""` indicate unfinished or uncertain translations.
- `#~` obsolete entries at end are retained historical translations.

**Dependencies**
- Gettext tooling/runtime (`.po` consumption to `.mo`).
- Upstream NetworkManager strings from:
- `src/libnmc-setting/settings-docs.h.in` (property docs),
- `src/nmcli/*.c` (CLI usage/errors),
- `src/nmtui/*.c` (TUI labels/workflows).

**Integration role**
- Drives localized output for nmcli and nmtui in Romanian locales.
- Includes strings that users and scripts may parse; one embedded source comment explicitly warns about output stability.

**Risks observed in this chunk**
- Large untranslated surface (`msgstr ""`) for many help/error/property-doc strings.
- `fuzzy` entries may ship incorrect/low-confidence wording.
- Format-string mismatch risk if placeholders/order are altered in translation.
- Visible quality issues in some translated lines (for example malformed spacing/line-join around the main menu text), which can hurt readability or script expectations.
- Security/network setting docs are dense; mistranslation can cause configuration mistakes (Wi-Fi security, WireGuard routing, VLAN/SR-IOV, etc.).

**Study notes**
- This chunk is the “operator-facing behavior” layer: command syntax, prompts, and failure messages.
- It also captures advanced settings vocabulary (team/bond/bridge, VXLAN, WireGuard, Wi-Fi security modes, routing policy).
- Priority review targets: `c-format`, plural forms, `fuzzy` lines, and untranslated nmcli help blocks.
