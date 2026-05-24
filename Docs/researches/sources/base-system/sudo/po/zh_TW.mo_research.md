# Research: sources/base-system/sudo/po/zh_TW.mo

Source group: `group-008392-b735da849282`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/po/vi.mo`
- **Purpose:** Compiled GNU gettext catalog (`.mo`) for Vietnamese runtime localization of `sudo`.
- **Important symbols/config:** Contains translated runtime strings and metadata (`Project-Id-Version: sudo 1.9.14b1`, `Language: vi`, `Plural-Forms: nplurals=1; plural=0;`), plus many `c-format`-style placeholders (`%s`, `%d`, `%zu`, etc.).
- **Dependencies:** Loaded by libc/gettext (`libintl`) at runtime; generated from a `.po` source via `msgfmt`.
- **Integration role:** Provides Vietnamese UI/error/help text for modules like argument parsing, plugin loading, SELinux/AppArmor, sudoedit, and exec paths.
- **Risks:** Placeholder/order mismatches can break formatted output; stale catalog version can miss newer upstream strings and fall back to English.
- **Study notes:** Binary content confirms broad string coverage and metadata alignment with the provided `vi.po`.

### `sources/base-system/sudo/po/vi.po`
- **Purpose:** Editable Vietnamese translation source for `sudo` messages.
- **Important symbols/config:** Standard PO header (`POT-Creation-Date: 2023-06-07`, `PO-Revision-Date: 2023-06-10`, `Language: vi`, `Plural-Forms: nplurals=1; plural=0;`), many `#, c-format` entries, and source references (`#:`) into `lib/util/*` and `src/*`.
- **Dependencies:** Upstream POT template and gettext tooling (`msgfmt`, `msgmerge`); tied to sudo source message IDs.
- **Integration role:** Single source of truth for Vietnamese text before compilation into `vi.mo`.
- **Risks:** Translation quality drift/terminology inconsistencies; formatting-token correctness is critical; older baseline (1.9.14b1-era) may lag current sudo message set.
- **Study notes:** Coverage is broad and includes plugin/policy/intercept/security paths; has historical obsolete entries (`#~`) useful for migration context.

### `sources/base-system/sudo/po/yue.mo`
- **Purpose:** Compiled gettext catalog for Cantonese (`yue`) runtime localization.
- **Important symbols/config:** Metadata shows `Project-Id-Version: sudo 1.9.13b2`, `PO-Revision-Date: 2025-03-12`, `Language: yue`, `Plural-Forms: nplurals=1; plural=0;`.
- **Dependencies:** Runtime gettext loader; produced from `yue.po`.
- **Integration role:** Supplies Cantonese strings for CLI help/errors across sudo subsystems.
- **Risks:** Version skew vs newer upstream sudo can leave untranslated/new messages in English; placeholder integrity still critical.
- **Study notes:** Extract shows strong coverage of modern plugin/intercept/SELinux paths despite older project version tag.

### `sources/base-system/sudo/po/yue.po`
- **Purpose:** Editable Cantonese translation source for sudo.
- **Important symbols/config:** Header includes `POT-Creation-Date: 2025-03-12`, `Language: yue`, `X-Generator: Poedit 3.2.2`; extensive `c-format` usage and positional placeholders (`%1$s` etc.).
- **Dependencies:** gettext toolchain and sudo POT updates.
- **Integration role:** Canonical Cantonese text source compiled into `yue.mo`.
- **Risks:** Must preserve format placeholders exactly; locale-specific phrasing consistency across security-critical prompts is important.
- **Study notes:** Newer than `vi.po`; references many current source locations, indicating relatively fresh sync at that date.

### `sources/base-system/sudo/po/zh_CN.mo`
- **Purpose:** Compiled Simplified Chinese runtime catalog for sudo.
- **Important symbols/config:** Metadata indicates `Project-Id-Version: sudo-1.9.17rc1`, `PO-Revision-Date: 2025-06-10`, `Language: zh_CN`; includes two related password-terminal messages (ssh `-t` and `-S` variants).
- **Dependencies:** gettext runtime; generated from `zh_CN.po`.
- **Integration role:** Delivers zh_CN localized output for command parsing, auth prompts, plugins, security context handling, and edit/session flows.
- **Risks:** If binary/source drift occurs, debugging translation issues becomes harder; placeholder mistakes can surface as malformed runtime errors.
- **Study notes:** Catalog appears fairly up-to-date and wide in scope; includes newer prompt variants not seen in older locale files.

### `sources/base-system/sudo/po/zh_CN.po`
- **Purpose:** Editable Simplified Chinese translation source for sudo.
- **Important symbols/config:** Header: `POT-Creation-Date: 2025-06-08`, `PO-Revision-Date: 2025-06-10`, `charset=utf-8`; large `c-format` surface and rich source mapping comments.
- **Dependencies:** sudo POT template, gettext compile/merge tools.
- **Integration role:** Primary zh_CN localization source compiled into `zh_CN.mo`.
- **Risks:** High churn area due frequent upstream updates; minor wording issues in auth/help text can impact operator clarity; strict format-token matching required.
- **Study notes:** Contains active plus obsolete entries, useful for tracking message evolution; generally aligned with modern sudo code paths.

### `sources/base-system/sudo/po/zh_TW.mo`
- **Purpose:** Compiled Traditional Chinese runtime catalog for sudo.
- **Important symbols/config:** Metadata shows `Project-Id-Version: sudo 1.9.18b1`, `PO-Revision-Date: 2025-11-12`, `Language: zh_TW`, `Plural-Forms: nplurals=1; plural=0;`; includes message about future removal of `-R` option.
- **Dependencies:** gettext runtime loader; expected to be built from a `zh_TW.po` source (not included in this work item).
- **Integration role:** Provides zh_TW localized UX/errors at runtime.
- **Risks:** Without paired `.po`, reviewability/maintainability is reduced; cross-locale/version skew is visible (this one is newer than zh_CN/yue/vi).
- **Study notes:** Appears to track a newer sudo message set than other locales in this group, indicating asynchronous localization updates.



