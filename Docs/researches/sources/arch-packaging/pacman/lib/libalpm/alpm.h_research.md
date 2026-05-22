# Research: sources/arch-packaging/pacman/lib/libalpm/alpm.h

## Purpose
Primary public API contract for libalpm (handle, DB, package, dependency, callback/event/question/progress, options, transactions, misc utilities).

## Important Symbols / Config
- Opaque core types: `alpm_handle_t`, `alpm_db_t`, `alpm_pkg_t`.
- Error model: `alpm_errno_t` and `alpm_strerror`.
- Signature model: `alpm_siglevel_t`, `alpm_sigstatus_t`, `alpm_sigvalidity_t`, `alpm_siglist_t`.
- Dependency/conflict model: `alpm_depend_t`, `alpm_depmissing_t`, `alpm_conflict_t`, `alpm_fileconflict_t`.
- Callback API: event/question/progress/download/fetch callback typedefs and union payloads.
- DB API: register/unregister/update/query/search/server/usage functions.
- Options API: roots, dbpath, cachedirs, hookdirs, ignore lists, signature levels, sandbox, parallel downloads, callbacks.
- Package API: load/free/query metadata/changelog/mtree/check signatures.
- Transaction API: init/prepare/commit/release, flags (`ALPM_TRANS_FLAG_*`), add/remove/sysupgrade.
- Misc API: hashing, unlock, capabilities, sandbox setup.

## Dependencies
- Public dependency on `archive.h`, `archive_entry.h`, and `alpm_list.h`.
- Represents façade over many internal modules (`db`, deps, package, download, signatures, transaction engine).

## Integration Role
- Defines all frontend-facing ABI expectations.
- Governs event-driven integration style (callbacks + typed unions) and controls operational policy through options.

## Risks
- Very broad header surface; accidental ABI/API breakage risk is high.
- Many functions return internal pointers: frontend misuse can cause lifetime bugs.
- Bitmask-heavy interfaces (siglevels, flags, usage) are easy to misconfigure if caller logic is loose.

## Study Notes
- Includes rich inline docs; effectively a specification for frontend behavior and sequencing.
- Transaction workflow is explicitly documented and matches `add.c`/backend behavior.
