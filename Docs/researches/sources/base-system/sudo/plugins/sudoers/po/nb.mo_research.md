# Research: sources/base-system/sudo/plugins/sudoers/po/nb.mo

Source group: `group-008347-62f05fe9d118`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/plugins/sudoers/po/ko.po`
- **Purpose:** Korean gettext catalog (`.po`) for sudoers/logsrvd/sudoreplay/visudo/sendlog user-facing strings; appears current for sudoers `1.9.18b1` (POT date `2025-10-05`, PO revision `2025-10-13`).
- **Important symbols/config:** Standard PO header fields (`Project-Id-Version`, `Language: ko`, `Plural-Forms: nplurals=1; plural=0;`), extensive `#, c-format` entries, and many `%` placeholders (`%s`, `%d`, `%zu`, `%p`, etc.) that must stay format-compatible.
- **Dependencies:** GNU gettext toolchain (`xgettext/msgmerge/msgfmt`), upstream sudo source msgids across `plugins/sudoers/*`, `logsrvd/*`, `lib/eventlog/*`, `toke.l`, `gram.y`.
- **Integration role:** Source localization artifact compiled into `ko.mo`; loaded at runtime when locale is Korean to translate auth prompts, policy denials, parser errors, logging, and TLS/relay diagnostics.
- **Risks:** Placeholder drift can break runtime formatting; security-sensitive wording (password prompts, denial/report messages) must be precise; some translations show possible format/text anomalies and should be format-checked.
- **Study notes:** Run `msgfmt --check-format`; compare against latest POT for missing/fuzzy entries; prioritize review of auth/logging/TLS strings and deprecated/obsolete tail entries (`#~`).

### `sources/base-system/sudo/plugins/sudoers/po/lt.mo`
- **Purpose:** Compiled Lithuanian message catalog (`.mo`) for sudoers runtime localization.
- **Important symbols/config:** Binary GNU MO structure; embedded metadata indicates old base (`sudoers 1.8.4rc1`, PO revision `2012-02-25`, `Plural-Forms: nplurals=3...`).
- **Dependencies:** Consumed directly by gettext runtime; produced from a matching Lithuanian `.po` via `msgfmt`.
- **Integration role:** Runtime translation payload for `lt` locale without needing PO parsing.
- **Risks:** Very old catalog and limited string set relative to modern sudoers; likely incomplete translation coverage and stale terminology for newer features.
- **Study notes:** Treat as legacy artifact; regenerate from an updated `.po` if modern coverage is required; verify it matches current source msgids before shipping.

### `sources/base-system/sudo/plugins/sudoers/po/lt.po`
- **Purpose:** Lithuanian source translation catalog for sudoers (editable PO form).
- **Important symbols/config:** Header is old (`POT-Creation-Date: 2012-02-06`), `Plural-Forms` for Lithuanian (3 forms), many `#, c-format` entries; large number of `msgstr ""` empty translations.
- **Dependencies:** gettext workflow and historical sudoers source tree references (`plugins/sudoers/*`, auth backends, parse/toke files).
- **Integration role:** Intended source for compiling `lt.mo`; also acts as translator-maintained reference for Lithuanian localization.
- **Risks:** High incompleteness (many untranslated strings), likely fallback to English at runtime; old msgids/paths suggest divergence from current sudo codebase.
- **Study notes:** Needs `msgmerge` against current POT, then translation completion pass; run format checks to ensure `%` arguments remain valid after filling missing strings.

### `sources/base-system/sudo/plugins/sudoers/po/nb.mo`
- **Purpose:** Compiled Norwegian Bokmål gettext catalog for sudoers family tools.
- **Important symbols/config:** Binary MO with extensive message inventory; embedded metadata shows `sudoers-1.8.29rc1`, PO revision `2020-02-02`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
- **Dependencies:** gettext runtime loader; generated from a corresponding `nb.po`.
- **Integration role:** Provides production runtime localization for Norwegian Bokmål across sudo command policy, logs, replay, conversion utilities, and auth/TLS messaging.
- **Risks:** Binary-only review is hard; potential drift vs latest msgids and possible translation QA issues (terminology/typos/format placeholders) are difficult to detect post-compilation.
- **Study notes:** Prefer auditing the source `nb.po`; regenerate `nb.mo` reproducibly in build; run `msgfmt --check-format` and compare against current POT for stale/removed entries.

