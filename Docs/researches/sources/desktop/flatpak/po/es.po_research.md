# Research: sources/desktop/flatpak/po/es.po

Source group: `group-009681-d7b8da0a72d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/flatpak/po/es.po`

**Purpose**
- Spanish (`es`) gettext catalog for Flatpak CLI/core messages.
- Localizes user-facing text across install/update/runtime management, remotes, permissions, OCI, portal prompts, and policy/auth flows.

**Important symbols/configuration**
- Header metadata:
  - `POT-Creation-Date: 2026-04-29`
  - `PO-Revision-Date: 2023-02-12` (translation is older than template)
  - `Language: es`, `Plural-Forms: nplurals=2; plural=(n != 1);`
- `#, fuzzy` marks uncertain translations needing review.
- `#~` obsolete entries retained from older templates.
- Heavy use of format placeholders (`%s`, `%d`, `%u`, `%.10s`) that must stay exact.

**Dependencies**
- GNU gettext toolchain (`xgettext`/`msgmerge`/`msgfmt`) and Flatpak i18n loading.
- Source references span many modules (`app/`, `common/`, `portal/`, `oci-authenticator/`, `system-helper/`), so string changes in C sources feed directly here.
- Edited with Poedit (`X-Generator: Poedit 3.2.2`).

**Integration role**
- Central locale asset for Spanish UX in terminal output, warnings/errors, interactive prompts, and policy authorization dialogs.
- Impacts both normal operations and high-sensitivity paths (authentication, parental controls, install/update permissions).

**Risks**
- Drift risk: template is newer than translation, so newer strings are untranslated or stale.
- Quality risk from `fuzzy` entries and some clearly mismatched translations (wrong semantic carryover in a few security/auth messages).
- Consistency risk: mixed terminology for “runtime”, “commit”, and related concepts can confuse users.
- Safety/usability risk if mistranslated auth/policy prompts cause incorrect user decisions.

**Study notes**
- Prioritize review of:
  - blank `msgstr` entries,
  - all `fuzzy` strings,
  - security/auth/policy text,
  - placeholder fidelity in `c-format` strings.
- Run `msgfmt --check` and targeted linguistic QA for high-impact command families (`install`, `update`, `remote-*`, `run`, `policy`).

