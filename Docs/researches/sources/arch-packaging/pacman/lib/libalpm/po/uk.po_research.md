# Research: sources/arch-packaging/pacman/lib/libalpm/po/uk.po

## Purpose
Ukrainian (`uk`) GNU gettext catalog for `libalpm` (pacman core library) user-facing diagnostics and transaction messages. It localizes runtime output spanning package add/remove/sync, dependency resolution, download, signature checks, hook execution, sandboxing, and generic ALPM errors.

## Important Symbols / Config
- Header metadata:
  - `Language: uk`
  - `Content-Type: text/plain; charset=UTF-8`
  - `Plural-Forms: nplurals=4; ...` (Ukrainian plural logic retained in header)
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
- Catalog shape observed:
  - `msgid` entries: 235
  - `msgstr` entries: 235
  - `#, fuzzy`: 0
  - `msgid_plural`: 0 in this catalog content
- Format-string integrity: `msgfmt --check-format` passes.

## Dependencies
- Consumed by gettext/libintl tooling in pacman build/runtime localization pipeline.
- Message references target `lib/libalpm/*.c` modules (e.g., `add.c`, `be_local.c`, `dload.c`, `error.c`, `sandbox_fs.c`, `sandbox_syscalls.c`, `sync.c`, `util.c`).
- Operationally coupled to source `msgid` stability; upstream message text churn requires catalog refresh/merge.

## Integration Role
- Provides localized CLI/library feedback for Ukrainian users in all key transaction phases.
- Includes modern security/sandbox domain strings (Landlock/seccomp), meaning it participates in newer pacman execution-path observability, not only legacy package operations.
- Impacts troubleshooting quality directly because these messages are often the only user-visible error surface for libalpm failures.

## Risks
- Coverage gap: 25 entries have empty `msgstr` (fall back to English at runtime). Notable areas include unknown-key database diagnostics, fatal download errors, multiple sandbox/Landlock/seccomp lines, and temporary download-user/directory setup failures.
- Terminology consistency risk across older/newer strings (mixed style and some older phrasing) may reduce clarity for incident debugging.
- Header `PO-Revision-Date` remains very old, so metadata recency does not reflect current string coverage.

## Study Notes
- Translation spans all major ALPM subsystems; not a partial domain file.
- Placeholder ordering is mostly source-order `%s` style (less explicit positional `%1$s` use than Chinese catalogs), but format check succeeds.
- For maintainers, highest-value follow-up is filling untranslated security/sandbox and download-user related strings to avoid mixed-language error output.
