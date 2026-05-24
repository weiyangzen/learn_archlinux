# Research: sources/base-system/shadow/po/ro.po

Source group: `group-004530-d706d1f34633`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/po/ro.po`

- **Purpose**
  - Romanian (`Language: ro`) gettext catalog for the `shadow` suite (login/account/group/password tools).
  - Maps English `msgid` runtime/UI strings to Romanian `msgstr` for CLI help, prompts, warnings, and error paths.

- **Important symbols/configuration**
  - PO header fields define catalog behavior and provenance:
    - `Project-Id-Version: shadow 4.16.0`
    - `POT-Creation-Date: 2025-12-30`
    - `PO-Revision-Date: 2024-08-29`
    - `Plural-Forms: nplurals=3; ...`
    - `X-Generator: Poedit 3.4.3`
  - `#, c-format` markers indicate format-string entries requiring placeholder parity (`%s`, `%ld`, `%ju`, etc.).
  - `msgid_plural` + `msgstr[0..2]` implement Romanian pluralization.
  - `#, fuzzy` flags indicate translations needing review/confirmation.
  - `#~` entries are obsolete historical translations retained for reference.

- **Dependencies**
  - GNU gettext toolchain (`xgettext/msgfmt`) and locale runtime loading.
  - Shadow command sources that reference these exact `msgid` strings.
  - Correct libc `printf`-style formatting compatibility for `c-format` entries.

- **Integration role**
  - Provides Romanian localization across many shadow utilities (`login`, `passwd`, `useradd/usermod/userdel`, `groupadd/groupmod/groupdel`, `su`, `newgrp`, `vipw`, `faillog`, `lastlog`, etc.).
  - Affects both interactive UX (prompts/help) and diagnostics in admin/security workflows.

- **Risks**
  - **Catalog freshness mismatch:** template date (`2025-12-30`) is newer than PO revision (`2024-08-29`), so untranslated/changed strings are likely.
  - **Fuzzy entries present:** may ship partially validated wording.
  - **Format-string safety:** any placeholder mismatch in `c-format` messages can cause runtime formatting errors or broken output.
  - **Quality inconsistencies visible in excerpt:** typos/grammar artifacts and occasional malformed punctuation/newline text suggest need for QA pass.
  - Security-relevant prompts/errors must remain semantically precise; mistranslation can mislead operators.

- **Study notes**
  - Prioritize review of all `#, fuzzy` and recently changed `%jd/%ju`-style entries (format-width migrations are visible).
  - Run `msgfmt --check --check-format ro.po` to catch format/plural issues.
  - Diff against current POT and clear stale/obsolete items after merge.
  - Spot-check high-impact flows (`passwd`, `login`, `su`, `useradd/usermod`) for terminology consistency and operator clarity.

