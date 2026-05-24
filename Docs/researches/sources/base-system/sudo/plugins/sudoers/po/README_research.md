# Research: sources/base-system/sudo/plugins/sudoers/po/README

Source group: `group-008331-e780ad1a9756`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/plugins/sudoers/po/README`
- **Purpose**: Maintainer note for sudo NLS workflow. States translations are coordinated via the Translation Project, not by direct ad-hoc `.po` submission.
- **Important configuration/model**:
  - Translation domains are split into `sudo` and `sudoers`.
  - `sudoers` domain covers sudoers policy/I/O logging plugins plus `visudo` and `sudoreplay`.
- **Dependencies**: Human/process dependency on Translation Project team workflow.
- **Integration role**: Governs how locale assets in this directory should be contributed/updated.
- **Risks**:
  - Bypassing TP flow can create duplicate/out-of-sync translations.
  - Domain confusion (`sudo` vs `sudoers`) can place strings in wrong catalog.
- **Study notes**:
  - Treat this as policy/process documentation for localization contributions.
  - Use it to validate expected ownership and contribution path before editing language files.

### `sources/base-system/sudo/plugins/sudoers/po/ast.mo`
- **Purpose**: Compiled gettext catalog (`.mo`) for Asturian (`ast`) in the `sudoers` domain.
- **Important symbols/configuration**:
  - Embedded metadata shows `Project-Id-Version: sudoers 1.8.28b1`, `Language: ast`, `Plural-Forms: nplurals=2; plural=n != 1;`.
  - Contains runtime-visible strings for auth, policy, logging, `visudo`, `sudoreplay`, LDAP, PAM, etc.
- **Dependencies**:
  - Runtime: gettext/libintl message lookup.
  - Build pipeline: generated from `ast.po` via `msgfmt`.
- **Integration role**: Loaded at runtime to localize sudoers plugin and related tools for Asturian users.
- **Risks**:
  - Binary format is hard to review directly; correctness issues can hide until runtime.
  - Version appears older than newer catalogs in this group, so coverage likely lags newer features/messages.
  - Placeholder correctness (`%s`, `%d`, `%p`, plural entries) is critical; mismatch can break output.
- **Study notes**:
  - Prefer reviewing/editing `ast.po`, not `.mo`.
  - Regenerate/decompile with gettext tools (`msgfmt`/`msgunfmt`) when auditing.

### `sources/base-system/sudo/plugins/sudoers/po/ast.po`
- **Purpose**: Source translation catalog for Asturian in `sudoers` domain.
- **Important symbols/configuration**:
  - Header metadata: `sudoers 1.8.28b1`, Asturian locale, plural rule `n != 1`.
  - Extensive `msgid` references into sudoers code paths (`policy.c`, `defaults.c`, `ldap.c`, `visudo.c`, `sudoreplay.c`, auth backends).
  - Contains `#, fuzzy` markers and multiple empty `msgstr` entries (untranslated items).
- **Dependencies**:
  - Upstream POT extraction from sudoers sources.
  - Translation tooling/editor (`Lokalize` noted in header).
  - Compiles to `ast.mo`.
- **Integration role**: Canonical editable source for Asturian localization consumed by sudoers runtime after compilation.
- **Risks**:
  - Untranslated/fuzzy strings degrade UX and can mix languages.
  - Format-specifier drift risk in translated strings.
  - Old catalog baseline (1.8-era) suggests missing newer sudoers/logging/log-server features.
- **Study notes**:
  - Prioritize fuzzy/empty entries and format-string validation (`msgfmt --check-format`).
  - Compare against current POT/version to quantify missing message coverage.

### `sources/base-system/sudo/plugins/sudoers/po/ca.mo`
- **Purpose**: Compiled gettext catalog for Catalan (`ca`) in `sudoers` domain.
- **Important symbols/configuration**:
  - Metadata indicates newer baseline: `Project-Id-Version: sudoers 1.9.17rc1`, `PO-Revision-Date: 2025-10-05`.
  - Includes many newer message families (intercept mode, remote log server, TLS/protobuf/log relay, extended visudo/sudoreplay options).
- **Dependencies**:
  - gettext runtime lookup and `.po`→`.mo` compilation path.
- **Integration role**: Runtime localization for Catalan users across newer sudoers feature surface.
- **Risks**:
  - Binary-only review difficulty.
  - Potential quality issues visible in some strings (typos/inconsistencies) can ship directly to users.
  - Cross-locale/version skew vs older catalogs (e.g., Asturian) can cause uneven feature translation coverage.
- **Study notes**:
  - Use `msgunfmt` for inspectable diffing and QA.
  - Validate placeholder/plural integrity and consistency with current POT before release.

