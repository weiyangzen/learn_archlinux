# Research: sources/base-system/sudo/plugins/sudoers/po/sudoers.pot

Source group: `group-008357-6d2229145a2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/plugins/sudoers/po/sudoers.pot`

**Purpose**
- Master gettext template (`.pot`) for sudo/sudoers-facing strings, including policy, auth, logging, parsing, I/O logging, TLS/log server, and admin CLI help text.
- Acts as the canonical source translators sync against (`msgmerge` into language `.po` files).

**Important symbols/configuration**
- Header metadata: `Project-Id-Version: sudo 1.9.18`, bug URL, `POT-Creation-Date: 2025-10-05`.
- `msgid`/`msgstr` entries include:
  - User-facing prompts/errors (`[sudo] password for %p:`, policy denials, lecture text).
  - Protocol/TLS/logserver diagnostics.
  - Usage blocks for `visudo`, `cvtsudoers`, `sudoreplay`, `sendlog`.
- Heavy use of format-sensitive entries (`#, c-format`) with placeholders like `%s`, `%d`, `%zu`, `%lld`.
- Source references (`#: file:line`) map each string back to implementation sites.

**Dependencies**
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and runtime i18n (`setlocale`/`libintl` path).
- Coupled to many sudo components (`plugins/sudoers/*`, `logsrvd/*`, `lib/eventlog/*`, `lib/iolog/*`).

**Integration role**
- Central localization contract across sudoers policy plugin and related logging/relay utilities.
- Changes here propagate to all language packs and affect runtime operator/user messages.

**Risks**
- Placeholder mismatch in translations can break formatting or crash paths.
- Security/diagnostic wording drift if translators lag.
- Very broad blast radius: editing common messages can affect auth, audit, and network-log workflows.

**Study notes**
- Validate with `msgfmt --check --check-format`.
- Track translation completeness/fuzzies after template updates.
- Pay special attention to multiline usage/help blocks and plural forms.

---

## `sources/base-system/sudo/plugins/sudoers/po/sv.mo`

**Purpose**
- Compiled Swedish gettext catalog (`.mo`) consumed at runtime for localized sudoers/logsrvd messages.

**Important symbols/configuration**
- Binary MO structure (non-human-editable) with embedded catalog metadata and string tables.
- Embedded header indicates Swedish locale and translation metadata, including:
  - `Language: sv`
  - `PO-Revision-Date: 2023-10-23`
  - `Project-Id-Version: sudoers 1.9.15b1`
  - Swedish plural rule (`nplurals=2; plural=(n != 1);`)
- Contains compiled translations for the same domains seen in `sudoers.pot` (policy, visudo, sudoreplay, TLS/logging, etc.).

**Dependencies**
- Built from Swedish `.po` via `msgfmt`.
- Loaded by gettext at runtime when locale resolves to Swedish.

**Integration role**
- Runtime localization artifact; packaged/deployed with sudoers so Swedish users/admins get translated prompts/errors/help.

**Risks**
- Version skew vs template: this `.mo` metadata targets older project version than current `.pot`, so missing/new strings are likely.
- Binary file is hard to review in diffs; accidental corruption is easy to miss without `msgunfmt`/`msgfmt --check`.
- Format-string translation errors remain a runtime risk if not validated.

**Study notes**
- For review, decompile with `msgunfmt` and compare against current `sudoers.pot`.
- Rebuild from updated `sv.po` after `msgmerge`; then run format checks before shipping.


