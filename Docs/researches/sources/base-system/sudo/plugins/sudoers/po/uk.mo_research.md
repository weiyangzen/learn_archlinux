# Research: sources/base-system/sudo/plugins/sudoers/po/uk.mo

Source group: `group-008359-3e0c0c9c4c8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/plugins/sudoers/po/uk.mo`

**Purpose**
- Compiled GNU gettext catalog (`.mo`) for Ukrainian (`Language: uk`) translations used by sudo’s `sudoers` plugin/tooling.
- Provides localized runtime strings for `sudo`, `visudo`, `cvtsudoers`, `sudoreplay`, policy/audit/log/TLS/auth flows, and CLI help text.

**Important symbols/configuration**
- Gettext metadata present in catalog header:
  - `Project-Id-Version: sudoers 1.9.18b1`
  - `PO-Revision-Date: 2025-10-08 15:03+0300`
  - `Plural-Forms: nplurals=4; ...` (Ukrainian plural rules)
- High volume of format-string entries using `%s`, `%d`, `%u`, `%lld`, `%zu`, `%m`, etc.; these must stay placeholder-compatible with source msgids.
- Contains many policy/config-related strings reflecting sudoers Defaults/options (PAM, LDAP, TLS, I/O logging, intercept mode, environment handling, syslog, SELinux/AppArmor, timeout and path constraints).

**Dependencies**
- GNU gettext runtime (`libintl`) and locale environment selection.
- Sudo/sudoers source msgids and message domains (catalog keys must match exact English originals).
- Build-time generation path is typically `uk.po -> msgfmt -> uk.mo`.

**Integration role**
- Loaded at runtime when Ukrainian locale is active, replacing English UI/diagnostics while preserving sudo behavior.
- Cross-cuts almost all user-facing paths, including security warnings, permission denials, protocol/network errors, and parser diagnostics.

**Risks**
- Placeholder mismatch risk: any `%` specifier divergence can cause malformed output or runtime formatting issues.
- Translation quality/consistency risk: sample includes suspicious mixed fragments (e.g., partial English inside Ukrainian lines), which may indicate untranslated or corrupted entries.
- Version drift risk: header tied to `1.9.18b1`; upstream msgid changes can leave stale/fuzzy/missing coverage if not rebuilt.

**Study notes**
- For source-level tracing, inspect companion `uk.po` (human-editable) rather than this binary blob.
- Validate with gettext tools (`msgfmt --check-format`, `msgunfmt`) and compare against template (`.pot`) to catch missing/changed msgids.
- Prioritize audit of security-critical prompts/errors and all format-heavy entries.

