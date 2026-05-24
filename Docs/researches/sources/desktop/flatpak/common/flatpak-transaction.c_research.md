# Research: sources/desktop/flatpak/common/flatpak-transaction.c

Source group: `group-009662-e8db8b0687cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/flatpak/common/flatpak-transaction.c`

- **Purpose:** Core implementation of `FlatpakTransaction`; builds, resolves, orders, authenticates, and executes batched install/update/uninstall operations (plus bundle/image/flatpakref inputs).
- **Important symbols/configuration:**  
  - Internal state: `_FlatpakTransactionPrivate`, `_FlatpakTransactionOperation`, `_FlatpakTransactionProgress`.  
  - Internal op kind `FLATPAK_TRANSACTION_OPERATION_INSTALL_OR_UPDATE` (normalized later to install/update).  
  - Main pipeline: `flatpak_transaction_real_run()` → metadata refresh → auto-add refs → resolve refs/bundles/images → `resolve_all_ops()` → add deps/related → normalize/sort → pre-auth/ready signals → execute ops.  
  - Behavior flags: `no_pull`, `no_deploy`, `disable_prune`, `disable_deps`, `disable_related`, `disable_static_deltas`, `disable_auto_pin`, `reinstall`, `force_uninstall`, `include_unused_uninstall_ops`, `auto_install_sdk`, `auto_install_debug`, `no-interaction`.
- **Dependencies:** Heavy use of internal Flatpak subsystems (`FlatpakDir`, `FlatpakRemoteState`, deploy data, repo helpers, auth/webflow/basic-auth, image source/collection, URI helpers) plus GLib/GObject signal/property infrastructure.
- **Integration role:** Runtime orchestrator between public API and storage/network/auth backends; emits lifecycle signals (`new-operation`, `operation-done`, `operation-error`, `ready-pre-auth`, `ready`, auth/webflow signals) for CLI/GUI policy decisions.
- **Risks:**  
  - Not ACID transactional: partial success is visible; no rollback.  
  - Complex skip/normalize/dependency graph can create subtle ordering behavior; loop detection only warns.  
  - Auth flow is synchronous/event-loop-driven and thread-affine; UI handlers must cooperate correctly.  
  - Remote metadata/network failures have mixed fatal/non-fatal paths (can mask stale/offline states).  
  - Many mode interactions (`no_deploy`, EOL rebase, token retries) increase edge-case surface.
- **Study notes:** Trace `flatpak_transaction_add_ref()`, `resolve_ops()`, `request_required_tokens()`, `flatpak_transaction_normalize_ops()`, and `_run_op_kind()` first; those encode most correctness and policy decisions.

---

## `sources/desktop/flatpak/common/flatpak-transaction.h`

- **Purpose:** Public libflatpak API contract for transactions, operation/progress objects, enums, signals/vfuncs, and transaction mutators.
- **Important symbols/configuration:**  
  - Enums: `FlatpakTransactionOperationType`, `FlatpakTransactionErrorDetails`, `FlatpakTransactionResult`, `FlatpakTransactionRemoteReason`.  
  - Types: final `FlatpakTransactionOperation`/`FlatpakTransactionProgress`, derivable `FlatpakTransaction`.  
  - Class vfunc surface mirrors signal hooks and execution (`ready`, `ready_pre_auth`, `operation_error`, `choose_remote_for_ref`, `run`, auth hooks).
  - Public setters/getters expose execution policy flags mirrored in `.c`.
- **Dependencies:** `gio/gio.h` and `flatpak-installation.h`; all interaction is synchronous C/GObject style with `GError` and `GCancellable`.
- **Integration role:** Stable boundary consumed by Flatpak frontends; defines how callers queue operations, receive progress/errors, participate in remote/auth decisions, and run the transaction.
- **Risks:**  
  - Blocking `run()` + signal callbacks requires careful threading in GUI apps.  
  - Multiple operations per ref/remote can cause ambiguity (handled by explicit error in `get_operation_for_ref`).  
  - ABI evolution relies on class padding and enum extension discipline.
- **Study notes:** Map each public method to implementation in `flatpak-transaction.c`; especially `ready-pre-auth` + `get_requires_authentication()` for modern auth UX.

---

## `sources/desktop/flatpak/common/flatpak-uri-private.h`

- **Purpose:** Private URI utility/backport layer; provides HTTP/date/header helpers and GLib `GUri` compatibility for older GLib versions.
- **Important symbols/configuration:**  
  - `FLATPAK_HTTP_URI_FLAGS` macro varies by GLib version (notably `G_URI_FLAGS_SCHEME_NORMALIZE` handling).  
  - Helper APIs: query arg encoding, HTTP header param parsing, HTTP date parse/format.  
  - For `< 2.66`, defines `GUriFlags`, `GUriHideFlags`, `GUri` API shims, and macro-remaps `g_uri_*` calls to `flatpak_g_uri_*`.
- **Dependencies:** `flatpak-utils-private.h`, GLib version macros, and string utilities.
- **Integration role:** Compatibility glue used by internals (including transaction code paths handling repo/auth URLs) to keep one codepath across GLib versions.
- **Risks:**  
  - Macro remapping of `g_uri_*` can be surprising during debugging/static analysis.  
  - Version-conditional behavior may differ subtly in URI normalization/encoding.
- **Study notes:** When debugging URI issues, always confirm effective GLib version and resulting `FLATPAK_HTTP_URI_FLAGS`/macro mapping first.

