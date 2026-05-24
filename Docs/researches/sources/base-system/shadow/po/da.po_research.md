# Research: sources/base-system/shadow/po/da.po

Source group: `group-004515-4d8adaa2f0ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/po/cs.po`

**Purpose**
- Czech gettext catalog for `shadow`/`shadow-utils` CLI and library messages.
- Localizes user/admin-facing text for account, password, group, login, SELinux, chroot, subuid/subgid, and maintenance flows.

**Important symbols/configuration**
- PO header metadata: `Project-Id-Version: shadow 4.2`, `POT-Creation-Date: 2025-12-30`, old `PO-Revision-Date: 2014-08-24`.
- Plural logic: `Plural-Forms: nplurals=3; ...` (Czech has 3 plural forms).
- Uses `#, c-format` heavily; placeholders like `%s`, `%ld`, `%lu`, `%jd`, `%ju` must stay format-compatible.
- Contains `#, fuzzy` entries and some empty `msgstr ""` for newer msgids.
- Contains many `#~` obsolete entries (historical strings kept for translator context).

**Dependencies**
- GNU gettext PO/MO toolchain.
- Upstream `shadow` source msgids (C programs, PAM/SELinux/login tooling).
- Runtime locale resolution (`LANG=cs*`) and installed locale catalogs.

**Integration role**
- Provides Czech output across many binaries (`passwd`, `login`, `su`, `useradd`, `usermod`, `groupadd`, `grpck`, `pwck`, etc.).
- Bridges newly added upstream features (SELinux MLS range, BTRFS home handling, subordinate ID mapping) into localized UX.

**Risks**
- Translation age mismatch vs 2025 POT suggests partial drift.
- Fuzzy/untranslated entries can cause mixed-language UX.
- High density of `c-format` strings increases risk of placeholder mismatch regressions.
- Security-sensitive prompts/errors (auth, password policy, lockouts) must be semantically exact; mistranslation can mislead operators.

**Study notes**
- Prioritize auditing `fuzzy` and blank `msgstr` entries first.
- Verify `%j*` vs `%l*` width transitions are translated safely.
- Spot-check critical command help/options for newer flags (`--stdin`, `--prefix`, `--badname`, subuid/subgid, BTRFS, SELinux range).

---

## FILE: `sources/base-system/shadow/po/da.po`

**Purpose**
- Danish gettext catalog for `shadow` messages used by account/password/group administration tools.
- Localizes both interactive prompts and error/help text.

**Important symbols/configuration**
- Header shows `POT-Creation-Date: 2025-12-30` but `PO-Revision-Date: 2012-01-26` (very old translation baseline).
- Plural logic: `Plural-Forms: nplurals=2; plural=(n != 1);`.
- Includes translator convention notes (audit/entry/locktime/etc.), useful for consistency.
- Many `#, c-format` strings; also `#, fuzzy` and empty `msgstr` for newer upstream strings.
- Obsolete entries retained via `#~`.

**Dependencies**
- Same gettext build/install pipeline as other locales.
- Tight coupling to upstream msgid churn in `shadow` utilities.
- Runtime locale selection (`LANG=da*`) for activation.

**Integration role**
- Supplies Danish CLI text for core admin workflows and diagnostics.
- Covers modern domains too (SELinux, subordinate IDs, BTRFS, setgroups restrictions), though coverage appears partially lagging.

**Risks**
- Significant staleness relative to POT increases untranslated/fuzzy surface.
- Potential placeholder/grammar issues in updated diagnostics due to format evolution.
- Incomplete localization leads to mixed Danish/English output, especially in less common failure paths.
- Admin guidance strings (usage/help) may lag feature semantics, affecting operational correctness.

**Study notes**
- Treat this catalog as high-priority for refresh due to 2012 revision date.
- Run strict `msgfmt` checks and placeholder validation before release.
- Review security and account-lifecycle messages first (PAM, passwd, su, useradd/usermod flags).

