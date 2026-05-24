# Research: sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_opt_allow_uri_authority.go

Source group: `group-037333-133e61c97203`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/.codecov.yml`
- **Purpose:** Disables Codecov status checks (`project` and `patch` both `off`).
- **Important config:** `coverage.status.project: off`, `coverage.status.patch: off`.
- **Dependencies/integration:** CI metadata only; no runtime effect in vendored use.
- **Risks/study notes:** Coverage regressions won’t block upstream PRs; irrelevant for runtime behavior.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/.gitignore`
- **Purpose:** Ignores generated DBs/binaries/objects, VSCode metadata, and local `upgrade/` artifacts.
- **Important config:** `*.db`, `*.exe`, `*.dll`, `*.o`, `.vscode`, `upgrade/*.c`, `upgrade/*.h`, `upgrade/upgrade`.
- **Dependencies/integration:** Dev workflow hygiene only.
- **Risks/study notes:** Hiding `upgrade/*.c/.h` changes can mask local vendored SQLite updates if not reviewed carefully.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/LICENSE`
- **Purpose:** MIT license for go-sqlite3 wrapper code.
- **Important symbols/config:** Standard MIT permission + warranty disclaimer.
- **Dependencies/integration:** Governs redistribution inside vendored tree.
- **Risks/study notes:** README separately notes SQLite amalgamation files follow SQLite’s own license terms.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/README.md`
- **Purpose:** Primary upstream usage/build/reference doc for go-sqlite3.
- **Important symbols/config:** DSN options (`_busy_timeout`, `_journal_mode`, `_loc`, `_stmt_cache_size`, etc.), build tags (e.g., `sqlite_fts5`, `sqlite_icu`, `libsqlite3`), CGO requirements.
- **Dependencies/integration:** Documents C toolchain dependence (`CGO_ENABLED=1`, `gcc`) and platform-specific build steps.
- **Risks/study notes:** Contains deprecated user-auth docs while code marks it unsupported; treat README userauth guidance as historical unless confirmed against current code paths.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/SECURITY.md`
- **Purpose:** Security support and disclosure policy.
- **Important symbols/config:** Only latest `v1.14.x` line supported; directs SQLite-core vulns upstream.
- **Dependencies/integration:** Clarifies boundary between Go binding issues vs SQLite amalgamation issues.
- **Risks/study notes:** File appears truncated at end (`public d...`), so disclosure timing details may be incomplete in this snapshot.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/backup.go`
- **Purpose:** Wraps SQLite online backup API (`sqlite3_backup_*`) for Go.
- **Important symbols/config:** `SQLiteBackup`, `SQLiteConn.Backup`, `Step`, `Remaining`, `PageCount`, `Close/Finish`; finalizer auto-calls `Finish`.
- **Dependencies/integration:** Depends on `SQLiteConn`/`lastError` and SQLite C API through cgo.
- **Risks/study notes:** `Step` treats `BUSY/LOCKED` as non-fatal retry states; caller must loop correctly and always `Close` to avoid resource leaks.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/callback.go`
- **Purpose:** Core trampoline/adapter layer for Go callbacks registered into SQLite (functions, aggregates, hooks).
- **Important symbols/config:** exported trampolines (`callbackTrampoline`, `stepTrampoline`, hook trampolines), handle registry (`newHandle`, `lookupHandle`, `deleteHandles`), arg/return converters (`callbackArg*`, `callbackRet*`).
- **Dependencies/integration:** Heavy reflection + unsafe + cgo; used by registration methods in `sqlite3.go`.
- **Risks/study notes:** Central safety boundary for Go<->C pointer rules; wrong converter assumptions lead to runtime errors/panics. Handle map lifecycle is critical to avoid leaks/dangling callbacks.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/convert.go`
- **Purpose:** Scan-time value conversion helper (derived from `database/sql`) for driver internals.
- **Important symbols/config:** `convertAssign`, `cloneBytes`, `asString`, `asBytes`, `errNilPtr`.
- **Dependencies/integration:** Used by preupdate hook row decoding and general type assignment logic.
- **Risks/study notes:** Conversions can silently coerce via string intermediates; review behavior for precision/format edge cases.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/doc.go`
- **Purpose:** Package-level godoc with type mapping and extension/custom-function examples.
- **Important symbols/config:** Describes `ConnectHook`, `RegisterFunc`, extension loading patterns.
- **Dependencies/integration:** Documentation-only, but reflects public API usage expectations.
- **Risks/study notes:** Example snippets are conceptual; verify against current API behavior/build tags before copying.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/error.go`
- **Purpose:** Defines typed SQLite error model and code constants.
- **Important symbols/config:** `ErrNo`, `ErrNoExtended`, `Error{Code, ExtendedCode, SystemErrno, err}`, many base/extended constants.
- **Dependencies/integration:** Used broadly by `lastError()` and call sites returning driver errors.
- **Risks/study notes:** Preserving extended codes is important for actionable diagnosis (e.g., IOERR variants).

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3.go`
- **Purpose:** Main driver implementation: connection open/DSN parsing, exec/query/prepare, statement/rows handling, hook/function registration.
- **Important symbols/config:** `SQLiteDriver`, `SQLiteConn`, `SQLiteStmt`, `SQLiteRows`, `SQLiteResult`; DSN parsing for pragmas/options; statement cache (`_stmt_cache_size`); cgo wrappers for reduced call crossings (`_sqlite3_exec_no_args`, `_sqlite3_reset_clear`).
- **Dependencies/integration:** Central integration hub with C SQLite API, helper files (`callback.go`, `error.go`, auth/load-extension/trace/serialize options), and `database/sql/driver` interfaces.
- **Risks/study notes:** Large concurrency/memory-sensitive surface (finalizers, stmt cache, context cancellation via `sqlite3_interrupt`, cgo pointer handling). DSN misconfiguration can alter durability/locking semantics.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_context.go`
- **Purpose:** Go wrapper around `sqlite3_context` result setters for custom functions/vtables.
- **Important symbols/config:** `SQLiteContext` methods: `ResultBool/Blob/Double/Int/Int64/Null/Text/Zeroblob`; transient-wrapper C helpers.
- **Dependencies/integration:** Used by user-defined function and vtable cursor implementations.
- **Risks/study notes:** Must respect size limits (`ResultBlob` checks `math.MaxInt32` on 64-bit) and memory lifetime rules.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_func_crypt.go`
- **Purpose:** Alternative `sqlite_crypt` hash encoders (SHA1/256/384/512 + salted variants).
- **Important symbols/config:** `CryptEncoder*` functions; salted variants return closures.
- **Dependencies/integration:** Registered in `Open()` when `_auth_crypt` DSN option is set.
- **Risks/study notes:** Uses fast hashes without work factor (not password-hardening like bcrypt/argon2); relevant given userauth deprecation.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_libsqlite3.go`
- **Purpose:** Build-tag switch to link system `libsqlite3` instead of bundled amalgamation.
- **Important symbols/config:** `//go:build libsqlite3`; per-OS `#cgo LDFLAGS/CFLAGS`.
- **Dependencies/integration:** Alters ABI/provider boundary at link time.
- **Risks/study notes:** Behavior/security depend on host SQLite version/package policies when this tag is used.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_load_extension.go`
- **Purpose:** Runtime extension loading support when not omitted.
- **Important symbols/config:** `loadExtensions`, `LoadExtension`, `loadExtension`; temporary `sqlite3_enable_load_extension(1)` around load calls.
- **Dependencies/integration:** Used by `SQLiteDriver.Extensions` and explicit `LoadExtension`.
- **Risks/study notes:** Extension loading increases attack surface; ensure trusted extension paths/inputs only.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_load_extension_omit.go`
- **Purpose:** Compile-time disablement path for extension loading.
- **Important symbols/config:** `//go:build sqlite_omit_load_extension`; methods return fixed errors.
- **Dependencies/integration:** Paired alternative to `sqlite3_load_extension.go`.
- **Risks/study notes:** Safer static profile; callers must handle feature-unavailable errors.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_opt_allow_uri_authority.go`
- **Purpose:** Enables SQLite URI authority handling compile option.
- **Important symbols/config:** build tag `sqlite_allow_uri_authority`; `-DSQLITE_ALLOW_URI_AUTHORITY`.
- **Dependencies/integration:** Build-time feature flag only.
- **Risks/study notes:** Can reinterpret URI authorities as UNC paths; review path-handling implications.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_opt_app_armor.go`
- **Purpose:** Enables SQLite API armor checks (non-Windows).
- **Important symbols/config:** build tag `!windows && sqlite_app_armor`; `-DSQLITE_ENABLE_API_ARMOR`.
- **Dependencies/integration:** Build-time hardening toggle.
- **Risks/study notes:** Extra misuse checks may catch API bugs earlier, with slight performance/build variance.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_opt_column_metadata.go`
- **Purpose:** Adds column-origin metadata API exposure.
- **Important symbols/config:** build tag `sqlite_column_metadata`; method `ColumnTableName`.
- **Dependencies/integration:** Requires `-DSQLITE_ENABLE_COLUMN_METADATA`.
- **Risks/study notes:** Optional API; callers must gate expectations on build tags.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_opt_foreign_keys.go`
- **Purpose:** Compile-time default foreign-key enforcement on.
- **Important symbols/config:** build tag `sqlite_foreign_keys`; `-DSQLITE_DEFAULT_FOREIGN_KEYS=1`.
- **Dependencies/integration:** Affects default connection behavior unless PRAGMA overrides.
- **Risks/study notes:** Can change app behavior if code assumed FK checks off by default.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_opt_fts5.go`
- **Purpose:** Enables FTS5 support.
- **Important symbols/config:** build tags `sqlite_fts5` or `fts5`; `-DSQLITE_ENABLE_FTS5`.
- **Dependencies/integration:** Build-time full-text feature inclusion.
- **Risks/study notes:** Adds feature surface and binary size; query semantics/features differ from FTS3/4.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_opt_icu.go`
- **Purpose:** Enables ICU-backed Unicode collation/tokenization.
- **Important symbols/config:** tags `sqlite_icu`/`icu`; links `-licuuc -licui18n`; defines `SQLITE_ENABLE_ICU`.
- **Dependencies/integration:** Requires ICU libs and platform include/lib paths.
- **Risks/study notes:** Build portability risk if ICU toolchain paths differ.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_opt_introspect.go`
- **Purpose:** Enables introspection PRAGMAs.
- **Important symbols/config:** tag `sqlite_introspect`; `-DSQLITE_INTROSPECTION_PRAGMAS`.
- **Dependencies/integration:** Build-time opt-in only.
- **Risks/study notes:** Useful for diagnostics; minor surface increase.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_opt_math_functions.go`
- **Purpose:** Enables built-in SQL math functions.
- **Important symbols/config:** tag `sqlite_math_functions`; `-DSQLITE_ENABLE_MATH_FUNCTIONS`.
- **Dependencies/integration:** Build-time feature inclusion.
- **Risks/study notes:** Query behavior/function availability becomes build-dependent.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_opt_os_trace.go`
- **Purpose:** Enables SQLite OS trace debug logging.
- **Important symbols/config:** tag `sqlite_os_trace`; `-DSQLITE_FORCE_OS_TRACE=1`, `-DSQLITE_DEBUG_OS_TRACE=1`.
- **Dependencies/integration:** Debug-only compile mode.
- **Risks/study notes:** Very verbose; avoid in production binaries.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_opt_percentile.go`
- **Purpose:** Enables SQLite percentile extension support.
- **Important symbols/config:** tag `sqlite_percentile`; `-DSQLITE_ENABLE_PERCENTILE`.
- **Dependencies/integration:** Build-time extension flag.
- **Risks/study notes:** Availability varies by build profile.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_opt_preupdate.go`
- **Purpose:** Defines `SQLitePreUpdateData` struct used by preupdate hooks.
- **Important symbols/config:** fields `Conn`, `Op`, `DatabaseName`, `TableName`, `OldRowID`, `NewRowID`.
- **Dependencies/integration:** Shared data object for `RegisterPreUpdateHook` path.
- **Risks/study notes:** Type exists even if hook support is omitted (API compatibility).

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_opt_preupdate_hook.go`
- **Purpose:** Full preupdate hook implementation when enabled.
- **Important symbols/config:** tag `sqlite_preupdate_hook`; methods `RegisterPreUpdateHook`, `Depth`, `Count`, `Old`, `New`.
- **Dependencies/integration:** Uses SQLite preupdate C APIs + `convertAssign` for row materialization.
- **Risks/study notes:** Row conversion errors propagate from hook callbacks; only meaningful for UPDATE/INSERT/DELETE-appropriate paths.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_opt_preupdate_omit.go`
- **Purpose:** No-op preupdate hook implementation when feature tag absent.
- **Important symbols/config:** `RegisterPreUpdateHook` intentionally does nothing.
- **Dependencies/integration:** Keeps API shape stable across builds.
- **Risks/study notes:** Silent no-op may surprise callers expecting callbacks; build-tag awareness required.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_opt_secure_delete.go`
- **Purpose:** Compile-time secure delete default ON.
- **Important symbols/config:** tag `sqlite_secure_delete`; `-DSQLITE_SECURE_DELETE=1`.
- **Dependencies/integration:** Affects default PRAGMA secure_delete behavior.
- **Risks/study notes:** Security gain with write-performance overhead.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_opt_secure_delete_fast.go`
- **Purpose:** Compile-time secure delete `FAST` mode default.
- **Important symbols/config:** tag `sqlite_secure_delete_fast`; `-DSQLITE_SECURE_DELETE=FAST`.
- **Dependencies/integration:** Build-time default variant of secure delete.
- **Risks/study notes:** Tradeoff mode (some protection, less overhead than full).

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_opt_serialize.go`
- **Purpose:** Enables `Serialize`/`Deserialize` connection methods when supported.
- **Important symbols/config:** build condition `!libsqlite3 || sqlite_serialize`; methods allocate/copy via SQLite APIs.
- **Dependencies/integration:** Depends on `sqlite3_serialize`/`sqlite3_deserialize` availability.
- **Risks/study notes:** Large DB buffers can be memory-heavy; code checks `math.MaxInt` boundary for serialize size.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_opt_serialize_omit.go`
- **Purpose:** Explicit error stubs when `libsqlite3` is used without `sqlite_serialize`.
- **Important symbols/config:** returns descriptive errors for `Serialize`/`Deserialize`.
- **Dependencies/integration:** Guards feature mismatch at runtime.
- **Risks/study notes:** Caller must detect and handle unsupported feature paths.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_opt_stat4.go`
- **Purpose:** Enables SQLite STAT4 query planner histograms.
- **Important symbols/config:** tag `sqlite_stat4`; `-DSQLITE_ENABLE_STAT4`.
- **Dependencies/integration:** Build-time planner behavior change.
- **Risks/study notes:** Can improve plans but reduce planner stability/predictability.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_opt_unlock_notify.c`
- **Purpose:** C helpers implementing blocking retry loops for `SQLITE_LOCKED_SHAREDCACHE`.
- **Important symbols/config:** `_sqlite3_step_blocking`, `_sqlite3_step_row_blocking`, `_sqlite3_prepare_v2_blocking`.
- **Dependencies/integration:** Used only when `SQLITE_ENABLE_UNLOCK_NOTIFY`; called from `sqlite3.go`.
- **Risks/study notes:** Correct lock-wait semantics rely on paired Go callback/wait plumbing.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_opt_unlock_notify.go`
- **Purpose:** Go side of unlock-notify synchronization.
- **Important symbols/config:** global `unlock_notify_table` map/channels; exported cgo callbacks `unlock_notify_callback`, `unlock_notify_wait`.
- **Dependencies/integration:** Cooperates with C unlock-notify wrappers and SQLite shared-cache locking behavior.
- **Risks/study notes:** Global state + channel signaling correctness is critical; typo in panic text (`unlcok`) is cosmetic.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_opt_userauth.go`
- **Purpose:** `sqlite_userauth` build-tag implementation, now intentionally unsupported.
- **Important symbols/config:** returns `errUserAuthNoLongerSupported` for auth APIs; constants/errors retained.
- **Dependencies/integration:** Open path still calls auth-related APIs; with this tag it fails fast.
- **Risks/study notes:** Major compatibility trap if old deployments expect userauth feature to work.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_opt_userauth_omit.go`
- **Purpose:** No-op auth implementation when `sqlite_userauth` tag is absent.
- **Important symbols/config:** `Authenticate/AuthUser*` return success/no-op; `AuthEnabled` false.
- **Dependencies/integration:** Lets main driver call auth hooks unconditionally without breaking non-userauth builds.
- **Risks/study notes:** DSN `_auth*` parameters effectively inert in this mode; can create false security assumptions.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_opt_vacuum_full.go`
- **Purpose:** Sets compile-time default auto-vacuum FULL.
- **Important symbols/config:** tag `sqlite_vacuum_full`; `-DSQLITE_DEFAULT_AUTOVACUUM=1`.
- **Dependencies/integration:** Build-default pragma behavior.
- **Risks/study notes:** Impacts file growth/reclaim behavior and write characteristics.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_opt_vacuum_incr.go`
- **Purpose:** Sets compile-time default auto-vacuum incremental.
- **Important symbols/config:** tag `sqlite_vacuum_incr`; `-DSQLITE_DEFAULT_AUTOVACUUM=2`.
- **Dependencies/integration:** Build-default pragma behavior alternative.
- **Risks/study notes:** Requires operational vacuum management to reclaim space.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_opt_vtable.go`
- **Purpose:** Full Go<->SQLite virtual table module bridge.
- **Important symbols/config:** C shims for `sqlite3_module` callbacks; Go interfaces `Module`, `VTab`, `VTabCursor`, `VTabUpdater`; exports `CreateModule`, `DeclareVTab`; index planning structs (`InfoConstraint`, `IndexResult`).
- **Dependencies/integration:** Deeply tied to callback/handle machinery and `SQLiteContext`; activated with `sqlite_vtable`/`vtable`.
- **Risks/study notes:** High complexity unsafe/reflection boundary; ownership/lifetime of handles and C-allocated strings must remain consistent to avoid leaks/crashes.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_other.go`
- **Purpose:** Non-Windows platform cgo link flags.
- **Important symbols/config:** links `-ldl` on Linux and `-lpthread` for specific PPC arches.
- **Dependencies/integration:** Platform toolchain/link integration.
- **Risks/study notes:** Architecture-specific linker flags can affect portability in constrained build environments.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_solaris.go`
- **Purpose:** Solaris-specific compile/link adjustments.
- **Important symbols/config:** `-D__EXTENSIONS__=1`, link `-lc`.
- **Dependencies/integration:** OS portability shim.
- **Risks/study notes:** Relevant only for Solaris targets.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_sql.go`
- **Purpose:** Implements context-aware `database/sql/driver` optional interfaces.
- **Important symbols/config:** `Ping`, `QueryContext`, `ExecContext`, `PrepareContext`, `BeginTx` on conn/stmts.
- **Dependencies/integration:** Thin pass-through into main logic in `sqlite3.go`.
- **Risks/study notes:** `BeginTx` currently ignores `TxOptions` details (delegates to existing begin behavior).

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_trace.go`
- **Purpose:** Optional trace-v2 support exposing statement/profile/row/close events to Go callbacks.
- **Important symbols/config:** `TraceConfig`, `TraceInfo`, constants `TraceStmt/Profile/Row/Close`, `SetTrace`, connection-handle trace map.
- **Dependencies/integration:** Uses SQLite `sqlite3_trace_v2`, global map with mutex, callback trampoline.
- **Risks/study notes:** Trace callback correctness/perf impact matters; expanded SQL collection can be expensive.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_type.go`
- **Purpose:** Implements column metadata/scan-type inference for `database/sql`.
- **Important symbols/config:** `ColumnTypeDatabaseTypeName`, `ColumnTypeNullable`, `ColumnTypeScanType`, `scanType`, `databaseTypeConvSqlite`.
- **Dependencies/integration:** Used by rows metadata interfaces.
- **Risks/study notes:** SQLite’s flexible typing means decltype-based inference may not match runtime value types.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_usleep_windows.go`
- **Purpose:** Provides Windows `usleep` shim for microsecond sleeps used by SQLite logic.
- **Important symbols/config:** WaitableTimer-based C implementation.
- **Dependencies/integration:** Windows-only cgo helper for timing behavior.
- **Risks/study notes:** Timer API behavior can influence lock retry latency on Windows.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3_windows.go`
- **Purpose:** Windows-specific cgo compile flags.
- **Important symbols/config:** disables some stack protections/checks; 32-bit time flag on `windows/386`.
- **Dependencies/integration:** Build portability/performance tweaks.
- **Risks/study notes:** Security-hardening tradeoffs may be affected by disabled stack flags.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3ext.h`
- **Purpose:** Vendored SQLite extension API header (massive `sqlite3_api_routines` table + macro remapping).
- **Important symbols/config:** `SQLITE_EXTENSION_INIT*` macros, conditional no-op when `USE_LIBSQLITE3`, compatibility notes about append-only struct evolution.
- **Dependencies/integration:** Required for loadable-extension and virtual table integration with bundled SQLite headers.
- **Risks/study notes:** Upstream-generated/large surface; manual edits are risky and should track SQLite upstream exactly.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/static_mock.go`
- **Purpose:** Stub driver for `!cgo` builds.
- **Important symbols/config:** registers `"sqlite3"` driver that always returns explicit cgo-disabled error; no-op hook registrars.
- **Dependencies/integration:** Ensures build succeeds without cgo while failing fast at runtime.
- **Risks/study notes:** Prevents silent behavior, but any consumer expecting SQLite functionality must enforce `CGO_ENABLED=1`.

