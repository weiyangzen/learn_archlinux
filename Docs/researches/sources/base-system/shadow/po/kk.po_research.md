# Research: sources/base-system/shadow/po/kk.po

Source group: `group-004524-a9f776e32e74`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/po/kk.po`

**Purpose**
- Kazakh (`kk`) gettext translation catalog for `shadow`/`shadow-utils` CLI tools (e.g., `login`, `passwd`, `useradd`, `usermod`, `group*`, `chage`).
- Localizes user-facing prompts, errors, warnings, and usage/help text for account/authentication management flows.

**Important Symbols / Configuration**
- PO metadata header defines catalog behavior:
  - `Project-Id-Version: shadowutils`
  - `POT-Creation-Date: 2025-12-30`
  - `PO-Revision-Date: 2017-02-07` (translation age gap vs template)
  - `Language: kk`, `Content-Type: utf-8`
  - `Plural-Forms: nplurals=1; plural=0;`
- Entry flags affect quality/state:
  - `#, c-format` means format placeholders must stay compatible (`%s`, `%ld`, `%ju`, etc.).
  - `#, fuzzy` marks uncertain/outdated translations needing review.
  - Empty `msgstr ""` appears for some newer strings (currently untranslated).
  - `#~` obsolete entries are retained historical translations not used at runtime.

**Dependencies**
- GNU gettext toolchain and PO/MO workflow (`msgmerge`, `msgfmt`, runtime `.mo` loading).
- Upstream shadow source `msgid` strings; this file tracks that template.
- Locale runtime integration in system i18n stack (language selection to `kk`).

**Integration Role**
- Part of `shadow/po` localization set; compiled to a binary catalog used by shadow executables.
- Impacts admin/operator UX in security-sensitive operations (password changes, lock/unlock, account expiry, SELinux/PAM error reporting, chroot/path validation).

**Risks**
- **Staleness risk:** template date (2025) vs revision date (2017) indicates likely drift.
- **Coverage risk:** fuzzy and untranslated entries can cause fallback to English, mixed-language UX.
- **Safety/clarity risk:** many security-critical messages and help flags are present; mistranslation can mislead operators.
- **Format-string risk:** fuzzy updates around `%d`→`%jd`/`%ju` transitions may break if placeholders diverge from source.

**Study Notes**
- Run strict validation: `msgfmt --check --check-format --statistics`.
- Prioritize triage of:
  - Empty `msgstr` entries.
  - All `fuzzy` entries.
  - `c-format` entries with integer-width changes (`%ld/%lu/%jd/%ju`).
- Re-sync with current POT using `msgmerge`, then do targeted review of high-impact command families (`passwd`, `useradd/usermod`, `su/login`, `group*`).
- Confirm plural rule setting against current Kazakh localization policy before finalizing.

