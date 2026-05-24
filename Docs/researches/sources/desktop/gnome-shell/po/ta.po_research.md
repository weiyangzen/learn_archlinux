# Research: sources/desktop/gnome-shell/po/ta.po

Source group: `group-010292-972c1f881230`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-shell/po/ta.po`
- **Purpose**: Tamil (`Language: ta`) gettext catalog for GNOME Shell UI, settings descriptions, auth/network prompts, session/power dialogs, accessibility labels, and system component strings.
- **Important symbols/configuration**:
  - PO header metadata includes `POT-Creation-Date: 2014-09-13`, `PO-Revision-Date: 2014-09-13`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Uses `msgctxt` for disambiguation (e.g., button/title/event-time contexts).
  - Includes pluralized entries via `msgid_plural` + `msgstr[0/1]`.
  - Contains many obsolete translations marked `#~` (historical/dead strings).
- **Dependencies**:
  - GNOME i18n pipeline (`gettext/msgfmt`) and extracted strings from `.js`, `.c`, `.desktop`, `.gschema`, and XML files.
  - Runtime consumers are GNOME Shell/GDM/polkit/network UI components referenced by source comments (`#:`).
- **Integration role**:
  - Supplies localized Tamil text at runtime for shell chrome, dialogs, notifications, and settings descriptions.
  - Works as one locale unit in the broader `po/` translation set.
- **Risks**:
  - Catalog is old (2014), so likely coverage drift vs newer upstream strings.
  - Mixed punctuation/quoting styles and occasional wording awkwardness may reduce UX consistency.
  - Large `#~` block increases maintenance noise during merges/rebases.
- **Study notes**:
  - Audit high-impact flows first: login/auth (`gdm`, `polkit`), network prompts, power/session dialogs.
  - Verify plural/format placeholders and contextual entries (`msgctxt`) before reuse or sync updates.
  - Compare with current POT to identify missing/fuzzy/new keys.

### `sources/desktop/gnome-shell/po/te.po`
- **Purpose**: Telugu (`Language: te`) gettext catalog for GNOME Shell with near-complete UI coverage similar to `ta.po`.
- **Important symbols/configuration**:
  - Header shows `POT-Creation-Date: 2014-09-23`, `PO-Revision-Date: 2014-09-23`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Uses `msgctxt`, plural forms, and `javascript-format`/`c-format` entries.
  - Contains obsolete `#~` entries for removed features/strings.
- **Dependencies**:
  - Same gettext toolchain and GNOME source extraction inputs (`js/ui/*`, `src/*`, `.desktop`, schema/docs).
  - Formatting placeholders (`%s`, `%d`, `%H∶%M`) depend on strict preservation in translations.
- **Integration role**:
  - Provides Telugu strings for shell runtime, including status menus, notifications, lock screen, network, and session management.
  - Acts as locale-specific resource in GNOME Shell build/install localization flow.
- **Risks**:
  - Also dated (2014), with likely mismatch against modern GNOME Shell string set.
  - Some semantic polarity issues are visible (e.g., translations for “Turn Off”/“Turn On” appear inconsistent in places), which can invert UI intent.
  - Legacy obsolete entries may obscure active translation quality during review.
- **Study notes**:
  - Prioritize QA on toggle/action verbs (on/off, enable/disable) and security/auth prompts.
  - Run placeholder/format validation (`msgfmt --check`) and context review for ambiguous short labels.
  - Reconcile against latest template to separate active gaps from historical leftovers.

