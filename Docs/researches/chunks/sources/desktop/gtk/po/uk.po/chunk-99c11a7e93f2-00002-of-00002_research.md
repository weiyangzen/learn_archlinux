### CHUNK Notes: `sources/desktop/gtk/po/uk.po` (bytes 262144–272140)

**Purpose**
- Ukrainian gettext catalog content for GTK UI strings, specifically a tail section dominated by **obsolete entries** (`#~`) for script names, graphics/runtime errors, status labels, color names, and a config-related diagnostic.

**Important symbols / configuration**
- `msgid` / `msgstr`: source string to Ukrainian translation mapping.
- `msgctxt "Script"` and `msgctxt "Color name"`: disambiguation contexts for identical/ambiguous source terms.
- `#~` prefix: marks deprecated/removed translations kept for reference by gettext tooling.
- Format placeholders in messages like `Can't parse “%s”: %s\n` must preserve `%s` order/count and newline behavior.
- Mnemonic markers in strings like `C_redits`, `_License` use underscore-based accelerator semantics.
- Mentions runtime/config terms: `OpenGL`, `EGL`, `RGBA`, and `GTK_TEST_TOUCHSCREEN` (hardcoded-setting diagnostic text).

**Dependencies**
- GNU gettext PO workflow (`xgettext/msgmerge/msgfmt`) and GTK i18n loading at runtime.
- Upstream GTK message templates (`.pot`) determine which entries are active vs obsolete.

**Integration role**
- Provides localized text for Ukrainian desktop GTK environments; this chunk appears to be mostly historical fallback/reference entries rather than currently shipped active strings due to `#~`.

**Risks**
- Obsolete entries can hide drift from current upstream terminology if later reintroduced.
- Placeholder/mnemonic corruption risk during edits (`%s`, `_`) can cause runtime formatting/UI shortcut issues.
- Terminology consistency risk (script/transliteration/capitalization variants) across locale files.

**Study notes**
- Treat this chunk as a **partial, archival-heavy segment** of one PO file, not a full active translation surface.
- If reactivating any entry, remove `#~` and validate with `msgfmt -c` plus UI mnemonic collision checks.
