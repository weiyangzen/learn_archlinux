# Research: sources/desktop/gtk/po/tt.po

Source group: `group-010706-587d09c2b312`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/po/tt.po` (Tatar)
- **Purpose:** GTK+ gettext catalog for locale `tt`; localizes UI strings across GDK, GTK widgets/dialogs, printing backends, input methods, and tooling messages.
- **Important symbols/configuration:**
  - PO header includes `Language: tt`, `charset=UTF-8`, and `Plural-Forms: nplurals=1; plural=0;`.
  - Uses `msgctxt` heavily (`keyboard label`, `Stock label`, `print operation status`, etc.) to disambiguate identical English msgids.
  - Contains `#, fuzzy` flags and many empty `msgstr ""` entries.
  - Includes many obsolete historical entries prefixed with `#~`.
- **Dependencies:** GNU gettext PO toolchain (`xgettext/msgmerge/msgfmt`), GTK runtime locale loading (`LC_MESSAGES`), and source references in GTK/GDK modules.
- **Integration role:** Feeds compiled `.mo` catalogs used by GTK apps at runtime; broad coverage means this file affects most core desktop interaction paths (file chooser, print dialogs, about dialog, keyboard labels, error reporting).
- **Risks:**
  - Very old translation metadata vs POT date indicates likely drift/staleness.
  - `fuzzy` and empty translations can cause fallback to English or semantically wrong UI text.
  - `c-format` entries require placeholder parity; any mismatch can break formatting at runtime.
  - `nplurals=1` with pluralized messages is a potential grammatical/logic mismatch for plural handling.
- **Study notes:** Prioritize validation of plural rules, `c-format` safety, and high-visibility contexts (`gtkstock`, file chooser, print flow). Audit fuzzy entries first because several appear semantically off.

### `sources/desktop/gtk/po/ur.po` (Urdu)
- **Purpose:** GTK+ gettext catalog for locale `ur`; intended to localize the same GTK/GDK/UI surface for Urdu users.
- **Important symbols/configuration:**
  - Header has `Language: ur`, UTF-8 metadata, and `default:RTL` translation (`gtkmain.c`) indicating right-to-left UI direction intent.
  - Large portion of entries are untranslated (`msgstr ""`), with only a small subset localized.
  - Uses contextual translations (`msgctxt`) and plural entries (`msgid_plural` with `msgstr[0]/msgstr[1]`).
  - Contains some `#, fuzzy` entries and old-style/obsolete leftovers.
- **Dependencies:** Same gettext/GTK localization pipeline as above; correctness also depends on RTL rendering and bidi handling in GTK.
- **Integration role:** Determines Urdu UX quality in core dialogs and controls; especially important for navigation labels, printing, file chooser, and stock actions.
- **Risks:**
  - Missing/partial translations create mixed-language UI.
  - No explicit `Plural-Forms` header despite pluralized entries; may rely on defaults/tool behavior and is fragile.
  - Fuzzy labels can map to wrong meanings in critical actions (delete/navigation/status).
  - RTL is declared, but many untranslated strings reduce effective localization quality.
- **Study notes:** Add/verify `Plural-Forms` policy for Urdu, then focus on completing high-frequency UI domains (file chooser, print dialogs, stock actions) and cleaning fuzzy entries with RTL-aware review.

