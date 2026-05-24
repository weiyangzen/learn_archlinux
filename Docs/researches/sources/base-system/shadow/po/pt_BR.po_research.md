# Research: sources/base-system/shadow/po/pt_BR.po

Source group: `group-004529-f4389d7ad85d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/po/pt.po` (Portuguese, Portugal)

- **Purpose**
  - GNU gettext catalog for `shadow` user/group/account-management tools (`login`, `passwd`, `useradd`, `usermod`, `group*`, `su`, `vipw`, etc.) in European Portuguese.
  - Maps English `msgid` runtime strings to Portuguese `msgstr`.

- **Important symbols/configuration**
  - Header metadata shows very old localization state vs template: `PO-Revision-Date: 2012-01-14` and `POT-Creation-Date: 2025-12-30`.
  - `Plural-Forms: nplurals=2; plural=(n != 1);` controls plural selection.
  - Extensive `#, c-format` entries: format placeholders (`%s`, `%ld`, `%lu`, `%jd`, `%ju`) must stay type/order compatible.
  - Contains `#, fuzzy` markers and several empty `msgstr ""` entries, indicating untranslated or uncertain updates.
  - Contains many obsolete entries (`#~ msgid`), useful as historical context but not active.

- **Dependencies**
  - Gettext toolchain (`msgfmt`, `xgettext`, `msgmerge`) and shadow’s i18n extraction flow.
  - Runtime locale resolution through libc (`LANG=pt_PT`, etc.).
  - Upstream source strings from shadow utilities; catalog validity depends on msgid stability.

- **Integration role**
  - User-facing localization layer for authentication/account lifecycle paths, including PAM/SELinux/chroot/subuid-subgid flows and CLI help text.

- **Risks**
  - **Staleness risk:** long gap since last revision likely leaves many new options/messages untranslated or fuzzy.
  - **Quality risk:** mixed terminology/spelling style (e.g., older orthography variants), and some awkward/incomplete translations.
  - **Safety/usability risk:** critical auth/security messages (password lockout, SELinux denial, shadow-file failures) may be unclear or fallback to English.
  - **Format risk:** `c-format` placeholder drift can break runtime formatting if not validated.

- **Study notes**
  - Prioritize auditing: all `fuzzy`, empty `msgstr`, and security-critical messages first.
  - Run strict checks: `msgfmt --check --check-format`.
  - Review newer numeric format migrations (`%d`→`%jd`, `%lu`→`%ju`) for placeholder correctness.
  - Normalize terminology consistency across account/group/password/subordinate-ID vocabulary.

---

### `sources/base-system/shadow/po/pt_BR.po` (Portuguese, Brazil)

- **Purpose**
  - Brazilian Portuguese gettext catalog for the same `shadow` command suite and runtime diagnostics.
  - Provides localized prompts, errors, and help output for account/group/password administration.

- **Important symbols/configuration**
  - Header is also old against current POT: `PO-Revision-Date: 2011-11-25` vs `POT-Creation-Date: 2025-12-30`.
  - `Plural-Forms: nplurals=2; plural=(n > 1);` (Brazilian Portuguese rule).
  - Heavy `c-format` coverage; placeholder correctness is critical.
  - Many `fuzzy` entries and multiple untranslated strings (`msgstr ""`), especially around newer features/options.
  - Includes obsolete `#~` legacy strings from older shadow versions.

- **Dependencies**
  - Same gettext/shadow localization pipeline.
  - Locale activation via `pt_BR` environment in libc.
  - Tight coupling to upstream msgids and command option text.

- **Integration role**
  - Primary localized UX for Brazilian users in login/auth/account-management workflows, including failures, prompts, and policy warnings.

- **Risks**
  - **Translation age gap:** likely incomplete support for modern shadow features (subids, BTRFS, newer SELinux/chroot/help flags).
  - **Linguistic quality risk:** visible typos/grammar inconsistencies and style variance can reduce clarity in critical flows.
  - **Operational risk:** fuzzy/untranslated security messages may degrade operator response during incidents.
  - **Format risk:** `%`-specifier mismatch potential in updated entries.

- **Study notes**
  - Triage by impact: auth/password/SELinux/chroot/subid messages, then CLI help coverage.
  - Run `msgfmt --check --check-format` and compare failures against fuzzy sections.
  - Cross-review against `pt.po` where one locale has complete translations and the other is missing.
  - Consider terminology/style pass to improve consistency (`usuário`, `senha`, `diretório`, privilege wording).

