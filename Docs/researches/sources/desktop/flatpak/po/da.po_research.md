# Research: sources/desktop/flatpak/po/da.po

Source group: `group-009677-4bba5bea54eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/flatpak/po/da.po`

### Purpose
- Danish (`da`) GNU gettext catalog for Flatpak user-facing strings across CLI, common libs, portal, and policy prompts.
- Maps English `msgid` strings from many C sources to Danish `msgstr` translations, including help text, errors, warnings, and interactive prompts.

### Important Symbols and Configuration
- Header metadata defines catalog behavior:
  - `Project-Id-Version: flatpak master`
  - `POT-Creation-Date: 2026-04-29`
  - `PO-Revision-Date: 2021-05-21` (older than template)
  - `Language: da`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Core PO constructs used heavily:
  - `msgid` / `msgstr`
  - Flags like `#, fuzzy` (needs review)
  - `#, c-format` (format placeholders must stay valid)
  - Obsolete entries prefixed by `#~`
  - Translator comments (`# scootergrisen: ...`) documenting terminology decisions and unresolved questions.

### Dependencies
- Depends on gettext toolchain and Flatpak i18n integration (`msgfmt`, locale loading at runtime).
- References source locations (e.g., `app/*.c`, `common/*.c`, `portal/*.c`) showing extraction from Flatpak code.
- Runtime behavior depends on locale selection and whether compiled `.mo` files include this catalog.

### Integration Role
- Provides Danish UX for nearly all command groups: install/update/uninstall, remotes, build flows, permissions, sandbox/run, repository maintenance, OCI/auth, and policy/portal messaging.
- Affects both CLI usability and sensitive confirmation/security prompts (authentication, parental controls, system changes).

### Risks
- High staleness risk: template is from 2026 while revision date is 2021.
- Many `fuzzy` and some empty `msgstr` entries indicate incomplete or uncertain translations.
- Terminology inconsistency risk (notably “remote”, “repository/depot”, “subset”, “FD”, “PATH/STI”) can confuse users.
- Formatting risk in `c-format` strings if placeholders, quoting, or `%` tokens diverge from `msgid`.
- Mixed legacy/obsolete strings may hide regressions if not cleaned during update.

### Study Notes
- Prioritize auditing all `#, fuzzy` and blank `msgstr` entries.
- Run placeholder checks (`msgfmt --check-format`) to catch format mismatches.
- Standardize glossary for repeated technical terms (`remote`, `ref`, `runtime`, `branch`, `commit`, `subset`, `FD`).
- Review translator TODO comments as explicit backlog items.
- Re-sync with latest POT and validate critical prompts (auth/policy/update/uninstall) for clarity and safety.

