# Research: sources/desktop/glib/po/eo.po

Source group: `group-009932-40312b2e18b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/po/eo.po`

**Purpose**
- Esperanto (`eo`) GNU gettext PO catalog for GLib/GIO user-facing strings.
- Localizes CLI help text, diagnostics, and runtime errors across many subsystems (`gio`, `glib`, `girepository`, networking, D-Bus, file I/O, regex, schema tooling).

**Important symbols / configuration**
- PO header metadata defines translation behavior and provenance:
  - `Project-Id-Version: glib 2.3.0`
  - `POT-Creation-Date: 2025-09-10`
  - `PO-Revision-Date: 2025-09-16`
  - `Language: eo`
  - `Content-Type: text/plain; charset=UTF-8`
  - `Plural-Forms: nplurals=2; plural=(n != 1)`
- Core PO constructs heavily used:
  - `#: file:line` source references
  - `msgid` / `msgstr`
  - `msgctxt` for disambiguation (date/time month/weekday contexts)
  - `msgid_plural` + `msgstr[0..1]`
  - `#, c-format` for printf-style placeholder safety
  - `#~` obsolete/deprecated translations retained for history

**Dependencies**
- Depends on gettext/i18n toolchain and GLib build/install locale data flow.
- Coupled to upstream POT extraction from GLib source; line references map strings back to C files.
- Runtime dependency on locale selection (`eo`) and message domain loading.

**Integration role**
- Acts as the Esperanto language layer for GLib/GIO APIs and tools (`gio`, `gdbus`, `gsettings`, `glib-compile-*`, etc.).
- Influences end-user UX quality for errors/help output without changing program logic.

**Risks**
- `c-format` placeholder mismatches (`%s`, `%d`, `%u`, etc.) can cause runtime formatting issues.
- Plural-form mistakes can produce grammatically wrong output for counts.
- Terminology inconsistency across modules (e.g., “attribute/property”, “mount/volume”, “handler/proxy”) can confuse users.
- Stale or fuzzy translations when upstream msgids evolve; obsolete (`#~`) entries indicate churn areas.
- Some strings include protocol literals/identifiers (`D-Bus`, `GVariant`, env vars); incorrect translation of technical tokens can break clarity.

**Study notes**
- High-impact clusters for review: `gio/gdbus*`, `gio/gfile*`, `gio/gsettings-tool.c`, `glib/gregex.c`, `glib/gmarkup.c`, `glib/gspawn-*`.
- Prioritize QA on:
  - all `#, c-format` entries,
  - pluralized entries,
  - schema/compiler/tool usage text (user-facing command guidance),
  - date/time context strings (`msgctxt`) for locale correctness.
- The file is broad and mature (historical contributors + 2025 updates), so regression checks should focus on recently added/changed msgids rather than legacy stable strings.

