# handle.c Research

## Purpose
Implements handle lifecycle, db lock manageImplements handle lifecyettImplements haface (callbacks, paths, lists, siglevels, download behavior, sandbox toggles).

## Important Symbols And Config
- Lifecycle/locking: `_alpm_handle_new`, `_alpm_handle_free`, `_alpm_handle_lock`, `_alpm_handle_unlock`, `alpm_unlock`.
- Callback option APIs for log/download/fetch/event/question/progress plus ctx pointers.
- Path/list options: root/dbpath/logfile/gpgdir/sandboxuser/cache/hook dirs, ignore/noextract/noupgrade/overwrite, architectures.
- Signature config: default/local/remote siglevel set/get with compile-time capability checks.
- Download/sandbox config: parallel downloads, timeout toggle, sandbox disable flags.

## Dependencies
- Internal modules: db/trans/deps/log/util/list.
- System: file locking, syslog, pwd lookup, optional curl/gpg cleanup.

## Integration Role
- Central mutable runtime state container for all libalpm operations.
- Exposes tuning knobs consumed by resolver, downloader, hook runner, and transaction logic.

## Risks
- Very large API surface can accumulate inconsistent validation or memory-handling regressions.
- Lockfile behavior is filesystem-dependent; stale/missing lock cases require robust caller handling.
- Feature-gated behavior differs significantly by build configuration.

## Study Notes
- Directory options normalize to trailing slash.
- String-list option helpers reduce duplication and centralize ownership behavior.
- `assumeinstalled` list stores copied dependency objects with normalized hashes.
