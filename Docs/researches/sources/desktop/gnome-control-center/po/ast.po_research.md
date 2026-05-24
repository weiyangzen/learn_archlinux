# Research: sources/desktop/gnome-control-center/po/ast.po

Source group: `group-010157-cd1e67f95c04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/po/ast.po`

**Purpose**
- Asturian (`Language: ast`) GNU gettext PO catalog for `gnome-control-center`.
- Maps English UI/source strings (`msgid`) to Asturian translations (`msgstr`) across many control-center panels (background, bluetooth, network, power, users, etc.).

**Important symbols / configuration**
- PO header defines localization metadata and behavior:
  - `Project-Id-Version`, translator/team fields, charset UTF-8.
  - `Plural-Forms: nplurals=2; plural=n != 1;` (critical for plural selection).
- Uses:
  - `msgctxt` for context-sensitive duplicates (e.g., `"Power"`, `"printer state"`).
  - `msgid_plural` + `msgstr[0/1]` for pluralized strings.
  - Source refs (`#:`) to C/UI files for traceability.
- Large `#~` block contains obsolete translations retained for history, not active at runtime.

**Dependencies**
- GNU gettext toolchain (`msgfmt`, intl runtime).
- Upstream extracted strings from GNOME sources (`*.c`, `*.ui.h`, `*.desktop.in.in.h`, XML shortcut files).
- GNOME control-center build/install process that compiles PO to MO and loads locale catalogs.

**Integration role**
- Supplies Asturian UI text for the entire control-center surface.
- Improves search/discoverability via translated desktop keywords.
- Affects user-visible wording, error prompts, settings labels, and accessibility descriptions.

**Risks**
- Timestamp/version indicates old snapshot (2011), likely incomplete versus newer source strings.
- Terminology consistency risk across hundreds of entries (same concept translated multiple ways).
- Keyword translation quality directly impacts panel search hits.
- Obsolete `#~` volume can increase maintenance noise.
- Potential formatting/punctuation drift (ellipsis style, spacing, quote styles) can reduce UX consistency.

**Study notes**
- For maintenance, focus first on high-impact panels (`network`, `user-accounts`, `power`, `universal-access`).
- Validate plural forms and context-tagged strings before bulk edits.
- Run `msgfmt --check` and compare against latest POT to identify missing/outdated entries.
- Review translated desktop keyword lists carefully, since they drive Settings search behavior.

