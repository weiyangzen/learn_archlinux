# Research: sources/base-system/shadow/po/es.po

Source group: `group-004519-d5642db72ff8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/po/es.po`

- **Purpose**: Spanish gettext catalog for the `shadow` suite (login/account/group/password tooling), mapping upstream English `msgid` strings to Spanish `msgstr`.
- **Important symbols/config**:
  - Header metadata: `POT-Creation-Date: 2025-12-30`, but `PO-Revision-Date: 2011-11-23` (very old translation base).
  - `Plural-Forms: nplurals=2; plural=(n != 1);` and many `msgid_plural` entries.
  - Flags like `#, c-format` (format-string safety critical) and `#, fuzzy` (needs review).
  - Numerous untranslated entries (`msgstr ""`) and many obsolete `#~` historical strings.
- **Dependencies**:
  - GNU gettext toolchain (`msgfmt`, runtime locale loading).
  - Exact coupling to `shadow` source strings; placeholder compatibility with libc formatting (`%s`, `%ld`, `%ju`, etc.).
- **Integration role**:
  - Provides CLI/diagnostic/help text localization across many binaries (`login`, `passwd`, `useradd`, `usermod`, `group*`, `vipw`, etc.).
  - Affects UX, operator comprehension, and potentially scripting when users parse localized output.
- **Risks**:
  - Staleness drift from modern `shadow` strings (new options/features not translated).
  - `fuzzy` and empty translations can degrade quality or fallback inconsistently to English.
  - `c-format` mismatches can cause runtime formatting issues if placeholders diverge.
- **Study notes**:
  - Prioritize auditing `fuzzy` + empty entries first, especially security/account-management paths.
  - Validate format placeholders and plural forms with `msgfmt --check`.
  - Track high-impact option/help strings (`--prefix`, subordinate ID ranges, SELinux/BTRFS messages) for accuracy.

## `sources/base-system/shadow/po/eu.po`

- **Purpose**: Basque (`eu`) gettext catalog for the same `shadow` command set and diagnostics.
- **Important symbols/config**:
  - Header also shows `POT-Creation-Date: 2025-12-30` vs `PO-Revision-Date: 2011-11-26` (similarly stale).
  - `Plural-Forms: nplurals=2; plural=(n != 1);`, `c-format`, `fuzzy`, and legacy `#~` entries present.
  - Higher visible density of untranslated/partially translated modern strings compared with `es.po`.
- **Dependencies**:
  - Same gettext/runtime localization path and strict dependence on upstream message IDs.
  - Formatting and plural correctness required for safe runtime interpolation.
- **Integration role**:
  - Localizes operational/admin-facing text in authentication/account lifecycle utilities.
  - Impacts usability for Basque-speaking admins/users across password policy, account expiry, and group management flows.
- **Risks**:
  - Translation lag likely larger for newer features (subuid/subgid, SELinux, BTRFS, newer option sets).
  - Some fuzzy entries appear semantically weak or inherited from unrelated older strings.
  - Potential confusion from partially translated help output and mixed-language runtime messages.
- **Study notes**:
  - Triage by command criticality (`passwd`, `login`, `useradd/usermod`) and by `fuzzy`/blank status.
  - Run consistency checks for option descriptions and ensure placeholders match exactly.
  - Consider a refresh workflow from current POT, then targeted human review of security-sensitive messages.

