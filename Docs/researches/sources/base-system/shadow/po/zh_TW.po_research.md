# Research: sources/base-system/shadow/po/zh_TW.po

Source group: `group-004537-c20f2cec93c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/po/zh_TW.po`

**Purpose**
- Traditional Chinese (`zh_TW`) gettext catalog for the `shadow` suite (login/account/password/group management tools).
- Localizes user-facing CLI prompts, errors, warnings, and help text for commands like `login`, `passwd`, `su`, `useradd`, `usermod`, `groupadd`, `chage`, `faillog`, `lastlog`, etc.

**Important symbols / configuration**
- Header metadata: `Project-Id-Version`, `POT-Creation-Date: 2025-12-30`, `PO-Revision-Date: 2022-07-27`, translator/team fields.
- `Plural-Forms: nplurals=1; plural=0;` (Chinese plural handling).
- Many `#, c-format` entries with strict format placeholders (`%s`, `%lu`, `%jd`, positional `%1$s`/`%2$s`).
- State markers:
  - `#, fuzzy` indicates uncertain/outdated translations.
  - Empty `msgstr ""` indicates untranslated strings.
  - `#~` entries are obsolete historical translations retained by gettext tooling.

**Dependencies**
- GNU gettext toolchain and runtime locale loading.
- Upstream `shadow` message IDs must remain stable; msgid changes require catalog refresh.
- Tight coupling to libc format semantics due to extensive `c-format` usage.

**Integration role**
- Part of repo-localized source set under `sources/base-system/shadow/po/`.
- Impacts UX and operability for zh_TW users in security/account flows; bad localization here directly affects admin actions and error diagnosis.

**Risks**
- Large drift risk: POT is from 2025 while revision is 2022, and many `fuzzy`/empty translations remain.
- Placeholder mismatch risk in `c-format` strings can cause runtime formatting issues or misleading output.
- Inconsistent terminology/style across old/new strings (mixed punctuation/wording) may reduce clarity in critical prompts.
- Security-context messages (PAM/SELinux/chroot/subuid/subgid) need especially accurate translation.

**Study notes**
- Prioritize auditing all `fuzzy` and empty `msgstr` entries first.
- Validate every `c-format` placeholder count/order/type against `msgid` (especially `%jd` migrations and positional args).
- Run gettext QA (`msgfmt --check-format --check`) and diff against latest POT to quantify untranslated/obsolete coverage.

