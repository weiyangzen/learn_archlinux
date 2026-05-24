### `sources/desktop/flatpak/po/ka.po` (chunk `chunk-4c6b9e0ff2ce-00002-of-00002`)

- **Purpose**
  - Georgian (`ka`) localization entries for Flatpak polkit actions, mainly authentication prompts and action titles from `system-helper/org.freedesktop.Flatpak.policy.in`.
  - This chunk is heavily focused on **security-sensitive policy UX**: install/uninstall/configure/update permissions and parental-controls overrides.

- **Important symbols/configuration in this chunk**
  - Gettext units: `msgid` (source), `msgstr` (Georgian translation), source refs like `#: ...policy.in:287`.
  - Translator state flags: `#, fuzzy` on parental-controls strings indicates potentially unverified translations.
  - Obsolete entries prefixed with `#~` (legacy strings retained in PO history, not active in runtime catalogs).
  - Security policy semantics are documented in translator comments (`#. SECURITY:`), including `yes` vs `auth_admin`, wheel-group behavior, and unattended update requirements.

- **Dependencies**
  - GNU gettext PO processing (`msgfmt`/catalog compilation path implied).
  - Flatpak system helper polkit policy template: `org.freedesktop.Flatpak.policy.in`.
  - Polkit authentication agent UI (where these strings are shown).
  - Malcontent parental-controls policy model (`is-user-installation-allowed`, `is-system-installation-allowed`) referenced in comments.

- **Integration role**
  - Provides user-facing localized text for privileged operations in Flatpak system management.
  - Directly affects clarity and trust in auth dialogs for installs, updates, remote/repo configuration, and parental-controls exceptions.

- **Risks / quality concerns**
  - Placeholder integrity risk:
    - `msgid`: `$(path)` vs `msgstr`: `%{path}`.
    - `msgid`: `$(ref)` vs `msgstr`: `${ref}`.
    - If Flatpak/polkit expects exact token syntax, substitutions may fail or display literal placeholders.
  - `fuzzy` parental-controls translations may be semantically stale or inaccurate.
  - One update-related auth string appears install-oriented in Georgian (`...დასაყენებლად...`), suggesting possible meaning drift between install/update prompts.
  - Security comments indicate behavior-critical defaults (unattended updates); mistranslation here can confuse admin decisions.

- **Study notes**
  - Treat this PO area as **security UX surface**, not just language polish.
  - Validate placeholders with i18n QA/linting before release.
  - Review all `fuzzy` and nearby parental-controls strings together to ensure install/update distinctions are preserved.
  - Obsolete `#~` entries can be ignored for runtime behavior but are useful for migration/history checks.
