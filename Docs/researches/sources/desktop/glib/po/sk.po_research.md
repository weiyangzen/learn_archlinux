# Research: sources/desktop/glib/po/sk.po

Source group: `group-009979-ceeaacd0ffff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/po/sk.po`

### Purpose
- Slovak (`sk`) gettext catalog for GLib/GIO user-facing strings: runtime errors, CLI help text, diagnostics, and tool usage output.
- Maps English `msgid` from GLib/GIO sources to Slovak `msgstr`, including plural and context-aware variants.

### Important Symbols / Configuration
- PO header metadata:
  - `Project-Id-Version: glib`
  - `POT-Creation-Date: 2023-04-14`
  - `PO-Revision-Date: 2023-06-14`
  - `Language: sk`
- Plural logic is explicitly defined:
  - `Plural-Forms: nplurals=3; plural=(n==1) ? 1 : (n>=2 && n<=4) ? 2 : 0;`
- Uses standard PO constructs:
  - `msgid` / `msgstr`
  - `msgid_plural` with indexed `msgstr[0..2]`
  - `msgctxt` (for date/time and unit formatting contexts)
  - `#, c-format` for printf-style placeholders
  - `#, fuzzy` markers for potentially outdated or unverified translations
  - `#~` obsolete entries retained for history/reference.

### Dependencies
- Gettext tooling and PO/MO compilation pipeline.
- GLib/GIO source string extraction (`xgettext`/POT updates) from many modules (`gio/*`, `glib/*`), visible via `#:` source references.
- Runtime locale loading by applications using GLib/GIO translation domains.

### Integration Role
- Central Slovak localization layer for low-level libraries used by many desktop apps.
- Affects UX across:
  - CLI tools (`gio`, `gsettings`, `gdbus`, `gresource`, schema/resource compilers)
  - Core I/O/network/IPC/TLS error paths
  - Date/time/month/day and size/unit formatting strings.
- Because GLib is foundational, translation quality here propagates ecosystem-wide.

### Risks
- Multiple `fuzzy` entries indicate review debt; these can ship semantically stale text.
- Some `msgstr` are empty for active `msgid` entries, causing fallback to English in Slovak locale.
- Placeholder safety risk in `c-format` strings (`%s`, `%d`, `%u`, `%lu`, etc.): any mismatch can cause runtime formatting issues.
- Terminology consistency risk across very broad domains (D-Bus, sockets, filesystems, TLS, regex, URI parsing).
- Obsolete (`#~`) entries can confuse maintenance if not clearly separated during updates.

### Study Notes
- Prioritize audit of:
  - `fuzzy` + security/error-critical messages (auth, TLS, D-Bus, spawn/process, filesystem failures).
  - All `c-format` entries for placeholder parity/order with source.
  - Plural-sensitive messages (`msgid_plural`) to ensure Slovak forms remain grammatically and numerically correct.
- Validate style consistency for quoted identifiers (`“…”`, `'…'`) and technical nouns.
- Useful maintenance workflow: refresh from latest POT, clear/confirm fuzzy entries, run `msgfmt --check-format`, then smoke-test key CLI outputs under `LANG=sk_SK.UTF-8`.

