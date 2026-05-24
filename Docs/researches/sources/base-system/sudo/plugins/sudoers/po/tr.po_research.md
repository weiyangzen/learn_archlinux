# Research: sources/base-system/sudo/plugins/sudoers/po/tr.po

Source group: `group-008358-fa10e504bc5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/plugins/sudoers/po/sv.po`
- **Purpose:** Swedish gettext catalog for `sudoers`/`logsrvd` user-facing messages, errors, help text, and policy diagnostics.
- **Important symbols/config:** Standard PO header is current for a newer tree (`Project-Id-Version: sudoers 1.9.15b1`, `POT-Creation-Date: 2023-10-19`), `Language: sv`, `Plural-Forms: nplurals=2; plural=(n != 1);`. Extensive `msgid`/`msgstr` set includes `%` format placeholders (`%s`, `%d`, `%zu`, `%h`, `%p`) and plural entries (`msgid_plural` + `msgstr[0/1]`).
- **Dependencies:** GNU gettext toolchain/runtime; tied to message keys emitted by many sudo source units (`gram.y`, `toke.l`, `plugins/sudoers/*`, `logsrvd/*`, `lib/eventlog/*`, etc.).
- **Integration role:** Locale data used at runtime when `LANG/LC_MESSAGES=sv*`; impacts CLI prompts, policy denials, audit/logging errors, visudo/sudoreplay UX.
- **Risks:** High churn surface (thousands of strings across parser/log server/auth paths) increases drift risk when upstream msgids change; format-placeholder mismatches would be runtime-critical; legacy `#~` entries indicate historical churn but are safely inactive.
- **Study notes:** Treat as a near-current reference catalog for sudo 1.9-era features (log server, TLS, intercept, subcommand logging). For validation, run `msgfmt --check-format` and compare against latest POT during upgrades.

## `sources/base-system/sudo/plugins/sudoers/po/tr.mo`
- **Purpose:** Compiled binary gettext catalog (`.mo`) for Turkish translations consumed directly at runtime.
- **Important symbols/config:** Binary string table contains embedded metadata showing it was built from an older PO baseline (`sudoers 1.8.7b2`, 2013). Includes both English originals and Turkish translations.
- **Dependencies:** Generated from `tr.po` via `msgfmt`; loaded by libc/gettext based on Turkish locale selection.
- **Integration role:** Production artifact used by installed sudo binaries for `tr` localization; no source editing here (must edit `.po` then rebuild).
- **Risks:** Version skew versus modern sudo msgids likely causes untranslated/fallback English for newer features; binary opacity makes review difficult and can hide stale output if not rebuilt after PO updates.
- **Study notes:** Prefer treating as derived output. Rebuild from updated `tr.po` after syncing with current POT; verify with `msgunfmt`/`msgfmt --check`.

## `sources/base-system/sudo/plugins/sudoers/po/tr.po`
- **Purpose:** Turkish source translation catalog for sudoers messages.
- **Important symbols/config:** Header indicates older snapshot (`Project-Id-Version: sudoers 1.8.7b2`, `POT-Creation-Date: 2013-04-17`), `Language: tr`, plural rule `nplurals=2`. Many entries are translated, but many later/technical strings remain empty `msgstr ""`.
- **Dependencies:** gettext PO workflow; mapped to older source paths/symbols (`alias.c`, `parse.c`, `sudo_nss.c`, older line mappings) from pre-1.9 sudo tree.
- **Integration role:** Authoritative editable Turkish catalog; source for generating `tr.mo`.
- **Risks:** Substantial staleness and partial coverage versus modern sudoers/logsrvd feature set; empty translations degrade UX consistency; potential format-string safety issues if future manual edits don’t preserve placeholders exactly.
- **Study notes:** Needs rebase to current POT before relying on full localization. Prioritize filling empty `msgstr`, rechecking placeholders/plurals, then regenerate `tr.mo` and test runtime paths (auth failures, sudoers parse errors, visudo/sudoreplay help).

