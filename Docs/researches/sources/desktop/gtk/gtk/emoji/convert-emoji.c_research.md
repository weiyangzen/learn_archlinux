# Research: sources/desktop/gtk/gtk/emoji/convert-emoji.c

Source group: `group-010583-aba9a1a63fa0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/emoji/README.md`

**Purpose**
- Documents GTK’s emoji-data pipeline: source datasets, conversion step, and installation layout.

**Important symbols / configuration**
- Upstream data source: `emojibase` JSON from `https://github.com/milesj/emojibase.git`.
- Conversion tool invocation example: `convert-emoji .../de/data.raw.json de.data`.
- Runtime resource paths:
  - In-resource path: `/org/gtk/libgtk/emoji/de.data`
  - Installed bundle path: `/usr/share/gtk-4.0/emoji/de.gresource`

**Dependencies**
- Unicode + CLDR data (via emojibase JSON exports).
- GTK resource system (`.gresource`) and GVariant payloads.

**Integration role**
- Defines how localized emoji metadata becomes GTK-loadable resources consumed by GTK emoji UI/features.

**Risks**
- Operational/documentation drift: README example shows one-input conversion, while current converter source takes English + locale inputs.
- Tight coupling to external emojibase schema/version.

**Study notes**
- Treat README as packaging contract (resource path + install location), not full converter API reference.
- Verify build scripts against converter’s actual CLI before automation.


## `sources/desktop/gtk/gtk/emoji/convert-emoji.c`

**Purpose**
- CLI tool that transforms emojibase JSON into GTK emoji data encoded as GVariant (or optional JSON for inspection).

**Important symbols / configuration**
- Core output type: `a(aussasasu)`:
  - `au`: Unicode codepoint sequence (with special handling for `FE0F` and skin-tone placeholders).
  - `s`: English label.
  - `s`: Locale label.
  - `as`: English tags.
  - `as`: Locale tags.
  - `u`: group id (0–9 categories).
- `parse_code(...)`: parses `hexcode` sequences, injects/adjusts presentation selector logic.
- `main(...)` expects **3 args** after executable: `INPUT1(en) INPUT2(locale) OUTPUT`.
- Output mode:
  - If output suffix is `.json`: `json_gvariant_serialize(...)`.
  - Else: raw GVariant bytes via `g_variant_get_data_as_bytes(...)`.

**Dependencies**
- `json-glib` + GLib types/utilities (`JsonParser`, `JsonArray`, `GVariantBuilder`, `g_file_set_contents`, etc.).
- emojibase field contract (`group`, `label`, `hexcode`, `skins`, `tags`, `text`, `type`).

**Integration role**
- Bridge between raw locale/English emoji metadata and packaged GTK resource payloads used at runtime.

**Risks**
- Assumes English and locale arrays are index-aligned; no robust cross-key matching.
- Minimal validation for schema drift (missing/changed JSON fields could hard-fail).
- Early `g_error()` paths terminate process abruptly.
- Some unused variables suggest legacy/maintenance debt.

**Study notes**
- If upgrading emojibase, first validate field compatibility and ordering assumptions.
- For reliability, future hardening could key-match by `hexcode`/id instead of positional index.


## `sources/desktop/gtk/gtk/emoji/da.data`

**Purpose**
- Compiled Danish emoji dataset payload consumed by GTK (not source-editable text).

**Important symbols / configuration**
- Appears to be serialized GVariant bytes matching converter’s tuple schema (emoji codepoints, English/localized labels, tags, group).
- Contains visible UTF-8 Danish strings and many NUL-delimited/binary sections, consistent with packed resource data.

**Dependencies**
- Produced by `convert-emoji` from English + Danish emojibase JSON.
- Intended to be wrapped into a `.gresource` at the path described in README.

**Integration role**
- Locale-specific runtime data for emoji search/display (Danish labels/keywords plus canonical metadata).

**Risks**
- Binary artifact is hard to diff/review manually; corruption is easy to miss without decode tooling.
- Regeneration must stay in sync with converter version and emojibase revision to avoid subtle lookup mismatches.

**Study notes**
- Treat as generated artifact; analyze via decoder/tooling rather than manual inspection.
- For research/debugging, emit `.json` from converter to inspect logical content before shipping binary.

