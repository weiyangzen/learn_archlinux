# Research: sources/base-system/shadow/po/km.po

Source group: `group-004525-04916e6b9f89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/base-system/shadow/po/km.po](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/po/km.po)

- **Purpose**: Khmer (`km`) gettext catalog for the `shadow` suite (login/account/password/group management tools). It localizes CLI messages, prompts, usage text, and error output.
- **Important symbols/config**:
  - PO header metadata: `Project-Id-Version`, `POT-Creation-Date: 2025-12-30`, `PO-Revision-Date: 2006-06-28`, `Language: km`, `Plural-Forms: nplurals=2; plural=(n != 1)`.
  - `msgid`/`msgstr` pairs, including plural forms via `msgid_plural` + `msgstr[0..]`.
  - Flags: `#, fuzzy` (needs review), `#, c-format` (format placeholders must stay correct), and obsolete `#~` entries.
- **Dependencies**:
  - GNU gettext flow (`xgettext`/`msgmerge`/`msgfmt`) and runtime locale loading (`libintl`).
  - Shadow tools emitting these IDs (e.g., `login`, `passwd`, `useradd`, `usermod`, `group*`, `su`, `vipw`, etc.).
- **Integration role**:
  - This file is merged/compiled into locale binaries (typically `.mo`) and used when system locale is Khmer.
  - Broad coverage means it affects interactive UX and diagnostics across most account-management commands.
- **Risks**:
  - **Staleness**: revision date is 2006, but template date is 2025; many new strings are untranslated (`msgstr ""`) or marked `fuzzy`.
  - **Operational clarity risk**: security/account messages may appear mixed Khmer/English, reducing admin/user comprehension.
  - **Format-string risk**: many `%s/%ld/%lu/%jd` messages; translation edits must preserve placeholders and ordering.
  - **Quality inconsistencies**: visible newline/punctuation mismatches and occasional odd text (example: `"Maximum Password Age"` translation includes stray `"sword Age"`), which suggests merge/translation drift.
- **Study notes**:
  - Prioritize review of `fuzzy` and empty `msgstr` entries, especially auth/security-critical prompts and errors.
  - Validate with `msgfmt --check --check-format` to catch placeholder/newline issues.
  - Revisit plural rule suitability for Khmer and confirm against project locale policy before large-scale translation updates.
  - Obsolete `#~` messages are historical reference only; do not treat them as active runtime coverage.

