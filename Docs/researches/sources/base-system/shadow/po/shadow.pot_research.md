# Research: sources/base-system/shadow/po/shadow.pot

Source group: `group-004531-823376d46abb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/po/ru.po`

- **Purpose**: Russian localization catalog for Shadow utilities (`login`, `passwd`, `useradd`, `usermod`, `group*`, `su`, `vipw`, etc.), mapping `msgid` (English source strings) to `msgstr` (Russian UI/CLI output).
- **Important symbols/configuration**:
  - Header metadata: `Project-Id-Version: shadow 4.1.5.1-1`, `POT-Creation-Date: 2025-12-30`, `PO-Revision-Date: 2017-03-05`.
  - Russian plural rule: `Plural-Forms: nplurals=3; ...` (critical for `msgid_plural` correctness).
  - Format-sensitive entries marked `#, c-format` with placeholders like `%s`, `%ld`, `%lu`, `%jd`.
  - Workflow markers: `#, fuzzy` (needs review), and `#~` obsolete translations retained for history.
- **Dependencies**:
  - GNU gettext PO toolchain (`msgfmt`, `msgmerge`) and runtime locale loading.
  - Must stay synchronized with upstream `shadow.pot`.
- **Integration role**:
  - Compiled into Russian `.mo` catalogs used at runtime when locale is `ru`, directly affecting operator-facing security/account-management messages.
- **Risks**:
  - **Staleness**: PO revision is much older than template generation date; newer strings are untranslated or fuzzy.
  - **Safety/operability**: incorrect or missing translations for security-critical prompts/options can mislead admins.
  - **Format breakage**: placeholder mismatches (`%jd` vs `%d`, ordering) can produce malformed output or runtime format issues.
- **Study notes**:
  - Prioritize clearing `fuzzy` and empty `msgstr` entries introduced by newer features (`SUB_UID/GID`, `--prefix`, BTRFS, SELinux, `--stdin`, `%ju/%jd` width updates).
  - Validate pluralized login-failure messages against Russian grammar and placeholder alignment.
  - Compare with `shadow.pot` via `msgmerge` and run format checks before release.

## FILE: `sources/base-system/shadow/po/shadow.pot`

- **Purpose**: Canonical gettext template for Shadow’s translatable strings; source of truth for all locale `.po` files.
- **Important symbols/configuration**:
  - Header shows `Project-Id-Version: shadow 4.19.0`, `POT-Creation-Date: 2025-12-30 14:17+0100`.
  - Contains untranslated `msgid` entries only (plus plural forms with indexed `msgstr[]` placeholders).
  - Includes broad option/help and error surface: PAM, SELinux, subordinate IDs, BTRFS home handling, chroot/prefix behavior, passwd/group/user lifecycle.
- **Dependencies**:
  - Generated from source code by gettext extraction tools; consumed by translators via `msgmerge`.
  - Downstream `.po` files depend on this for string keys and message evolution.
- **Integration role**:
  - Defines the i18n contract between C source and translations; updates here drive all localization deltas repo-wide.
- **Risks**:
  - Any `msgid` churn invalidates existing translations and can increase fuzzy/untranslated backlog.
  - Placeholder/type changes (`%lu`→`%ju`, `%d`→`%jd`) require strict translator updates to avoid formatting defects.
  - Duplicate/near-duplicate help strings increase translator inconsistency risk.
- **Study notes**:
  - Treat `.pot` as generated artifact: avoid manual ad-hoc edits unless extraction pipeline requires it.
  - Track compatibility between template version (`4.19.0`) and older locale headers (e.g., `ru.po` at `4.1.5.1-1`) as a direct freshness signal.
  - Use this file to scope localization QA by subsystem (auth, account lifecycle, group management, maintenance tools).

