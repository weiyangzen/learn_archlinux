# Research: sources/base-system/sudo/plugins/sudoers/po/sk.mo

Source group: `group-008354-973d40f9cae0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/plugins/sudoers/po/ru.po`
- **Purpose:** Russian gettext catalog for `sudoers` plugin and related tools (`visudo`, `sudoreplay`, `cvtsudoers`, `logsrvd`, TLS/log client paths).
- **Important symbols/config:** Header shows modern sync point: `Project-Id-Version: sudoers 1.9.18b1`, `POT-Creation-Date: 2025-10-05`, `PO-Revision-Date: 2025-10-08`; `Plural-Forms` for Russian (`nplurals=3`); broad use of `c-format` strings and positional placeholders (`%s`, `%d`, `%zu`, `%lld`, `%p`, etc.).
- **Dependencies:** gettext toolchain (`msgfmt`), runtime `libintl` locale loading, and source msgids generated from many sudo components (parser, auth backends, LDAP, log server, TLS).
- **Integration role:** Primary human-editable localization source for `ru`; used to build `ru.mo` consumed at runtime when locale is Russian.
- **Risks:** Placeholder mismatch risk is high due many formatted strings; semantic drift risk in security-sensitive messages; at least one suspicious mapping (`"too many levels of includes"` appears translated as `"ошибка синтаксиса"`), which may reduce diagnostic precision.
- **Study notes:** Treat as authoritative and relatively current; if touching sudoers parser/logging behavior, verify msgids here and run format-placeholder validation before merging.

### `sources/base-system/sudo/plugins/sudoers/po/sk.mo`
- **Purpose:** Compiled Slovak message catalog (`.mo`) for runtime use.
- **Important symbols/config:** Embedded metadata indicates old base: `sudoers 1.8.15b1`, `PO-Revision-Date: 2015-10-05`; plural rule `nplurals=3` for Slovak.
- **Dependencies:** Generated from `.po` via `msgfmt`; loaded by gettext at runtime.
- **Integration role:** Binary artifact actually used by deployed sudoers localization for `sk`.
- **Risks:** Strong version skew vs modern sudo sources (many new msgids likely absent); visible typos in strings suggest translation quality issues; binary file is not review-friendly and can drift from source `.po`.
- **Study notes:** Do not edit manually; regenerate from updated `sk.po` after translation refresh and verify fallback behavior for missing msgids.

### `sources/base-system/sudo/plugins/sudoers/po/sk.po`
- **Purpose:** Slovak source translation file for sudoers plugin.
- **Important symbols/config:** Header ties it to 2015-era template (`1.8.15b1`); many entries remain untranslated (`msgstr ""`); includes plural definition for Slovak and legacy option/help text.
- **Dependencies:** gettext PO workflow, source references in older sudo code layout (`alias.c`, `parse.c`, older `visudo`/`sudoreplay` options).
- **Integration role:** Upstream-editable translation source that should produce `sk.mo`.
- **Risks:** Incomplete localization coverage; outdated msgids/reference paths imply weak compatibility with newer sudo trees; untranslated security/auth/log messages degrade UX consistency.
- **Study notes:** Requires merge with current POT before quality work; prioritize security/auth prompts and all `c-format` strings first, then CLI/help text.

### `sources/base-system/sudo/plugins/sudoers/po/sl.mo`
- **Purpose:** Compiled Slovenian runtime catalog (`.mo`) for sudoers/plugin messages.
- **Important symbols/config:** Metadata indicates older lineage (`sudoers 1.8.7b1`, `PO-Revision-Date: 2013-04-06`); Slovenian plural rule present (`nplurals=4`).
- **Dependencies:** gettext runtime + `msgfmt`-generated binary catalog.
- **Integration role:** Runtime localization artifact for `sl`, covering core sudoers, auth, LDAP, visudo/sudoreplay strings from that era.
- **Risks:** Very stale against current sudo feature set; likely missing modern msgids (logsrvd/TLS/new policy options); binary-only review makes regressions hard to spot.
- **Study notes:** If this repo is expected to track modern sudo, `sl` localization likely needs full POT rebase plus new `.mo` rebuild and plural-form regression checks.

