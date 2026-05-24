# Research: sources/base-system/sudo/po/zh_TW.po

Source group: `group-008393-fa1a624ff926`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/po/zh_TW.po`

**Purpose**
- Traditional Chinese (`zh_TW`) localization catalog for `sudo` user-facing text.
- Translates runtime errors, policy/plugin messages, security-context diagnostics, and CLI help/option descriptions.

**Important symbols / configuration**
- PO metadata defines translation contract:
  - `Project-Id-Version: sudo 1.9.18b1`
  - `POT-Creation-Date: 2025-10-05`
  - `PO-Revision-Date: 2025-11-12`
  - `Language: zh_TW`, `charset=UTF-8`
  - `Plural-Forms: nplurals=1; plural=0;` (Chinese has one plural form here).
- Extensive use of `#, c-format` strings; many require strict placeholder preservation.
- Some entries use positional specifiers (example style: `%2$s`, `%1$s`) to support Chinese word order safely.
- Contains obsolete entries (`#~ msgid ...`) retained for history/reference but not active at runtime.

**Dependencies**
- GNU gettext toolchain (`msgfmt`, `xgettext`, PO/MO compilation).
- Sudo source `msgid`s from many modules (`src/*`, `lib/util/*`), especially:
  - policy/plugin loading
  - exec/pty/intercept paths
  - SELinux/AppArmor handling
  - `sudoedit` and argument parsing.
- Runtime locale resolution in system/libc + sudo’s i18n loading behavior.

**Integration role**
- Critical UX layer: maps low-level security and execution failures to localized operator-facing messages.
- Cross-cuts nearly all sudo subsystems, so translation quality directly affects troubleshooting and policy/admin correctness.
- CLI help translations shape usability for `sudo` and `sudoedit` options.

**Risks**
- `c-format` mismatch risk (missing/reordered `%` tokens) can cause malformed output or runtime format issues.
- Security-sensitive phrasing drift (policy rejection vs plugin error vs approval error) can mislead incident response.
- Staleness risk when upstream `msgid`s change between POT creation and release.
- Inconsistency risk across similar terms (policy/plugin/context/privilege) due to multi-contributor history.

**Study notes**
- Validate with `msgfmt --check --check-format` as a baseline gate.
- Prioritize review of high-impact strings: auth prompts, policy rejection, SELinux/AppArmor, and `sudoedit` safety warnings.
- Use source references (`#: src/...`) to trace message origin and understand subsystem behavior quickly.
- Compare with current upstream POT/English catalog to detect untranslated or obsolete drift before packaging.

