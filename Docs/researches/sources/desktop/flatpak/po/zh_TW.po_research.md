# Research: sources/desktop/flatpak/po/zh_TW.po

Source group: `group-009703-b39562fc4bc9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/flatpak/po/zh_TW.po`

- **Purpose**
  - Traditional Chinese (`zh_TW`) gettext catalog for Flatpak UI/CLI/portal/polkit text.
  - Maps English `msgid` strings from many C sources to localized `msgstr` output.

- **Important symbols / configuration**
  - PO header defines locale and catalog behavior:
    - `Language: zh_TW`
    - `Plural-Forms: nplurals=1; plural=0;`
    - `POT-Creation-Date: 2026-04-29`
    - `PO-Revision-Date: 2020-05-17`
  - Translation entry mechanics:
    - `msgid` / `msgstr` pairs.
    - `#, fuzzy` marks uncertain/stale translations needing review.
    - Empty `msgstr ""` indicates untranslated strings.
    - `#~` marks obsolete/removed historical entries retained for reference.
  - Source references (`#: app/...`, `common/...`, `portal/...`, `system-helper/...`) tie each string to producing code paths.

- **Dependencies**
  - Depends on gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and Flatpak build/i18n integration.
  - Depends on exact placeholder/format usage from C (`%s`, `%d`, `%u`, positional formats like `%2$s`).

- **Integration role**
  - Provides localized text across:
    - Core CLI commands (install/update/run/remote/repo/build).
    - Runtime and transaction warnings/errors.
    - Portal prompts and policy/authentication dialogs.
    - System helper/polkit policy action descriptions.
  - Directly affects user-facing safety/consent wording during installs, updates, auth, and permission flows.

- **Risks**
  - **Staleness risk:** PO revision (2020) is much older than POT creation (2026), suggesting drift.
  - **Quality risk:** many `fuzzy` and some empty translations can cause unclear or fallback-English UX.
  - **Format-string risk:** any mismatch in `%` placeholders can break runtime formatting.
  - **Policy wording risk:** mistranslations in auth/security prompts could mislead users on privileged actions.

- **Study notes**
  - Prioritize review of entries marked `fuzzy` and empty `msgstr`.
  - Validate placeholders with `msgfmt --check-format`.
  - Focus QA on high-impact domains first: auth/polkit, install/update failures, sandbox/permission strings.
  - Track terminology consistency for key concepts: `runtime`, `ref`, `remote`, `collection ID`, `sideload`, `end-of-life`.

