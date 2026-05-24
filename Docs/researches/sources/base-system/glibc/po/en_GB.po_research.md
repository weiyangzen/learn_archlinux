# Research: sources/base-system/glibc/po/en_GB.po

Source group: `group-002518-57e96f43a59e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/po/el.po`

### Purpose
Greek (`el`) gettext catalog for glibc user-facing strings: CLI help, diagnostics, `errno`/resolver text, NIS/RPC errors, locale tooling messages, timezone compiler errors, etc.

### Important Symbols / Configuration
- PO header fields are critical runtime/build metadata:
  - `Language: el`, `Content-Type: ... charset=UTF-8`, `POT-Creation-Date: 2026-01-19`.
  - Very old translator revision metadata (`PO-Revision-Date: 2001`) despite newer POT date.
- Core PO constructs:
  - `msgid` (source string) -> `msgstr` (Greek translation).
  - `#, c-format` entries require exact format placeholder compatibility.
  - `#:` source references map each string to glibc subsystems (`argp`, `iconv`, `nscd`, `sunrpc`, `timezone`, etc.).

### Dependencies
- Built/validated through gettext tooling (`msgfmt`, `msgmerge`) in glibc i18n flow.
- Consumed at runtime via locale environment (`LANG`, `LC_MESSAGES`) and glibc message lookup.

### Integration Role
- Provides broad localization coverage across many glibc utilities/libraries, not just one module.
- Acts as centralized Greek translation layer for diagnostics/help text emitted by base-system components.

### Risks
- Metadata age mismatch (new POT vs very old translator revision) suggests stale translations likely.
- `c-format` strings are high risk for specifier drift (`%s`, `%d`, `%zd`/legacy variants), which can break formatting or fail checks.
- Terminology consistency may vary due long-term accretion from many subsystems/translators.

### Study Notes
- Run strict format validation: `msgfmt --check --check-format`.
- Diff against current POT with `msgmerge` to identify obsolete/missing entries.
- Prioritize auditing high-impact paths: error handling (`errlist`, networking, locale compilation failures).

---

## `sources/base-system/glibc/po/en_GB.po`

### Purpose
British English locale catalog for glibc strings; mostly a variant layer over default English, mainly for spelling/style differences.

### Important Symbols / Configuration
- Header indicates an older snapshot:
  - `Project-Id-Version: libc 2.1.90`, `POT-Creation-Date: 2000-02-16`, `charset=US-ASCII`.
- Large number of entries have empty `msgstr` (fallback effectively stays source English).
- Non-empty entries mostly normalize UK spelling/style:
  - e.g. `unrecognised`, `catalogue`, `cancelled`, `serialisation`, `synchronised`.

### Dependencies
- Same gettext/glibc localization pipeline as other `.po` files.
- Depends on source `msgid` stability; if msgids change, variant overrides are lost until merged.

### Integration Role
- Lightweight localization: preserves default English semantics while selectively applying UK orthography.
- Spans same cross-cutting subsystems (locale tools, RPC/NIS, linker tools, timezone, errors).

### Risks
- Very old catalog likely lags current upstream strings significantly.
- Empty `msgstr` is fine functionally, but coverage drift is easy to miss without merge/coverage checks.
- Legacy source refs/wording may no longer match current glibc code paths, reducing practical effect.

### Study Notes
- Treat as variant-maintenance catalog, not full translation set.
- Use `msgmerge` regularly to keep UK-specific overrides attached to current msgids.
- Validate only non-empty overrides for correctness and style consistency; empties can intentionally inherit base English.

