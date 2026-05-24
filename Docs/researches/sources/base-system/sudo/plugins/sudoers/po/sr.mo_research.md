# Research: sources/base-system/sudo/plugins/sudoers/po/sr.mo

Source group: `group-008355-bdcffe27405b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/plugins/sudoers/po/sl.po`

### Purpose
Slovenian gettext source catalog (`.po`) for `sudoers` plugin messages. It localizes authentication prompts, policy/parse errors, `visudo`, `sudoreplay`, LDAP/PAM/audit diagnostics, and Defaults help text.

### Important Symbols / Configuration
- Gettext header metadata:
  - `Project-Id-Version: sudoers 1.8.7b1`
  - `Language: sl`, UTF-8 encoding
  - `Plural-Forms: nplurals=4; ...` (Slovenian plural logic)
- Contains many `#, c-format` entries with runtime placeholders (`%s`, `%u`, `%d`, `%o`, `%m`, etc.).
- Includes source references (e.g., `plugins/sudoers/*.c`, `toke.l`) that map strings back to code locations.

### Dependencies
- GNU gettext toolchain (`msgfmt`, `msgmerge`, PO parsing).
- Loaded at runtime by sudo/sudoers i18n via locale environment and message domain setup.
- Indirect dependency on exact English `msgid` set from the sudo version used to generate the POT.

### Integration Role
Acts as the editable localization source; gets compiled into locale binaries used by sudo/sudoers when `sl` locale is active.

### Risks
- Version skew: header indicates old sudoers baseline (`1.8.7b1`), likely missing newer strings.
- Placeholder safety risk if translator edits `%` tokens incorrectly (format/runtime issues).
- Quality/terminology drift across security-critical prompts can confuse users.
- Minor translation/grammar inconsistencies visible in some entries may reduce clarity.

### Study Notes
- Treat this as canonical editable input; do not edit generated `.mo` directly.
- Validate with `msgfmt --check-format` and compare against current POT for coverage gaps.
- Focus review on high-impact strings: password prompts, denial reasons, audit/log warnings, and `visudo` safety prompts.


## FILE: `sources/base-system/sudo/plugins/sudoers/po/sr.mo`

### Purpose
Serbian compiled gettext catalog (`.mo`) for sudo/sudoers messages. This is machine-generated binary data consumed directly at runtime.

### Important Symbols / Configuration
- Embedded metadata (from dump):
  - `Project-Id-Version: sudoers-1.9.18b1`
  - `Language: sr`
  - `PO-Revision-Date: 2025-11-01`
  - `Plural-Forms: nplurals=3; ...` (Serbian plural logic)
- Contains a large set of msgids/msgstrs, including newer feature strings (log server, TLS, intercept/subcommands, JSON/LDIF/cvtsudoers options), indicating newer sudo message coverage than `sl.po`.

### Dependencies
- Produced by gettext `msgfmt` from a Serbian `.po`.
- Runtime dependency of sudo localization loader for Serbian locale.
- Tied to exact msgid hashing/layout expected by gettext runtime.

### Integration Role
Runtime artifact for localization delivery; sudo reads this binary to render Serbian UI/errors/help text.

### Risks
- Binary file is not review-friendly; diffs are opaque and can hide unintended changes.
- Editing `.mo` directly is unsafe/non-repeatable; source-of-truth must remain `.po`.
- Placeholder mismatches can still exist if generated from flawed PO input.
- Potential locale inconsistency with other languages if only Serbian is updated to newer msgid set.

### Study Notes
- Audit/update should happen in corresponding `sr.po`, then regenerate `.mo`.
- Keep `.mo` generation reproducible in build/release pipeline.
- For repo-wide research, note cross-locale version drift: `sr.mo` appears much newer than `sl.po`, which may signal uneven translation maintenance.

