## `sources/desktop/glib/po/el.po` (CHUNK `00001-of-00002`)
**Scope note:** This chunk is a partial view of the Greek (`el`) localization catalog for GLib/GIO, covering header metadata plus a large set of runtime/CLI/error strings.

- **Purpose**
  - Provides Greek translations (`msgstr`) for translatable strings (`msgid`) emitted by GLib, GIO, D-Bus tooling, file/network/TLS stacks, schema/resource compilers, and utility CLIs.
  - Enables localized diagnostics, help text, and command usage output across GLib ecosystem binaries and libraries.

- **Important symbols/configuration**
  - PO header fields: `Project-Id-Version`, `POT-Creation-Date: 2026-02-13`, `PO-Revision-Date: 2020-09-21`, `Language: el`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Source references (`#: path:line`) tie each message to concrete C sources (e.g., `gio/gdbusaddress.c`, `glib/gregex.c`).
  - Flags and states visible in this chunk:
    - `#, c-format` for format-string interpolation safety.
    - `#, fuzzy` for uncertain/outdated translations needing review.
    - Plural entries via `msgid_plural` + indexed `msgstr[0|1]`.
    - Obsolete/deprecated translations marked `#~` near the end of chunk.

- **Dependencies**
  - Depends on gettext PO workflow and runtime message lookup.
  - Depends on stable `msgid` keys from GLib/GIO source; changes in upstream strings drive retranslation.
  - Formatting correctness depends on preserving placeholders (`%s`, `%d`, `%lu`, etc.) and plural structure.

- **Integration role**
  - Acts as locale data consumed by GLib/GIO at runtime for Greek-language environments.
  - Covers end-user surfaces from many modules: `gdbus`, `gio-tool*`, `glib-compile-schemas`, `glib-compile-resources`, filesystem/socket/proxy/TLS paths, regex/markup/keyfile parsing, etc.
  - Serves both developer tooling UX (help/usage) and runtime error reporting.

- **Risks observed in this chunk**
  - **Staleness risk:** POT date is 2026 while PO revision is 2020; likely lag against current upstream strings.
  - **Quality risk:** multiple `fuzzy` entries and several empty `msgstr` entries indicate incomplete or uncertain localization.
  - **Runtime risk:** any placeholder mismatch in `c-format` messages can cause incorrect output or formatting errors.
  - **Consistency risk:** terminology/style drift across broad subsystem coverage (D-Bus, networking, file ops, schema tools).

- **Study notes**
  - Prioritize review of `fuzzy` and empty translations first.
  - Validate pluralized entries against Greek grammar and placeholder ordering.
  - Spot-check high-frequency/error-path domains in this chunk:
    - D-Bus address/message parsing and CLI (`gdbus-tool`).
    - `gio` command suite help/usage text.
    - file/mount/trash operations and socket/network errors.
    - schema/resource compiler diagnostics.
  - Obsolete `#~` entries are historical context only; confirm what is still active in final compiled catalogs.
