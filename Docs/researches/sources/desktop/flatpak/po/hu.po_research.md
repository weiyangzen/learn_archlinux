# Research: sources/desktop/flatpak/po/hu.po

Source group: `group-009686-03aece39e39d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/flatpak/po/hu.po`

- **Purpose**
  - Hungarian GNU gettext catalog for Flatpak CLI/core messages.
  - Maps `msgid` (English source strings) to Hungarian `msgstr` across commands (`install`, `update`, `remote-*`, `build-*`, `run`, portal/polkit prompts, error paths).

- **Important symbols/configuration**
  - Header metadata:
    - `Project-Id-Version: flatpak master`
    - `POT-Creation-Date: 2026-04-29`
    - `PO-Revision-Date: 2018-03-10`
    - `Language: hu`, `charset=UTF-8`
    - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - Many entries carry `#, fuzzy` (needs review) and some new `msgid` have empty `msgstr` (untranslated).
  - Source references (`#: app/...`, `common/...`, `portal/...`, `system-helper/...`) show extraction origin and help trace behavior.

- **Dependencies**
  - Standard gettext toolchain (`msgfmt`, `xgettext`, merge/update tooling).
  - Runtime localization depends on Flatpak calling gettext domains and loading compiled `.mo` from this `.po`.
  - String correctness depends on C format placeholders (`%s`, `%d`, `%u`, etc.) matching source.

- **Integration role**
  - This file is the Hungarian UX layer for most user-visible Flatpak operations, including:
    - transactional output,
    - policy/auth prompts,
    - install/update/remove lifecycle,
    - repo/remote metadata and diagnostics.
  - Directly affects CLI usability and trust for Hungarian users, especially in security-sensitive prompts.

- **Risks**
  - **Staleness risk:** POT is 2026, PO revision is 2018; likely significant drift.
  - **Coverage risk:** many fuzzy/untranslated strings mean mixed Hungarian/English runtime output.
  - **Semantic risk:** newly added security, auth, OCI, sideload, parental-control strings may be partially translated or outdated.
  - **Formatting risk:** placeholder mismatches in translated strings could cause runtime formatting errors or confusing output.

- **Study notes**
  - Prioritize reviewing `fuzzy` and empty `msgstr` entries first (especially auth/policy/error flows).
  - Run validation with format checks (`msgfmt --check`) before shipping.
  - Generate focused backlog via gettext utilities (`untranslated`, `fuzzy`, and changed-since-last-POT categories).
  - Keep terminology consistent across recurring concepts (`ref`, `runtime`, `branch`, `commit`, `remote`, `collection ID`).

