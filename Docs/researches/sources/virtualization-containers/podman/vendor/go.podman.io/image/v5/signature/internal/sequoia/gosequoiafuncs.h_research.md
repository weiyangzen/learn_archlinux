# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/internal/sequoia/gosequoiafuncs.h

Source group: `group-035722-1e414a170c65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/internal/sequoia/gosequoia.c`
- **Purpose:** C shim that enables runtime loading (`dlopen`) of Sequoia C API symbols and exposes `go_*` wrapper functions for cgo callers.
- **Important symbols/configuration:** `GO_SEQUOIA_ENABLE_DLOPEN`, optional `SEQUOIA_SONAME`, optional `GO_SEQUOIA_ENABLE_PTHREAD`; global `go_sequoia_dlhandle`; generated function-pointer table via `gosequoiafuncs.h`; lifecycle APIs `go_sequoia_ensure_library`, `go_sequoia_unload_library`, `go_sequoia_is_usable`.
- **Dependencies:** `dlfcn.h` (`dlopen/dlsym/dlclose`), `errno.h` (`-EINVAL`), `assert.h`, optional `pthread_once`; generated header `gosequoiafuncs.h`.
- **Integration role:** Core indirection layer between Go code and actual `libpodman_sequoia` symbols, allowing delayed load and explicit unload instead of hard link.
- **Risks:** Thread-safety is partial; wrappers can race with unload; `assert(go_sequoia_sym_*)` can abort process if initialization contract is violated; errors are collapsed to `-EINVAL` (loss of detail); unload resets pointers globally.
- **Study notes:** Macro-driven code generation keeps wrapper list synchronized with API list; when `GO_SEQUOIA_ENABLE_DLOPEN` is off, this file becomes mostly no-op stubs and assumes link-time availability.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/internal/sequoia/gosequoia.h`
- **Purpose:** Public header for the shim layer, defining how callers reference Sequoia functions with or without dynamic loading.
- **Important symbols/configuration:** `GO_SEQUOIA_FUNC(name)` maps to `go_name` when dlopen mode is enabled, otherwise direct `name`; declares `go_sequoia_ensure_library`, `go_sequoia_unload_library`, `go_sequoia_is_usable`.
- **Dependencies:** Includes upstream `sequoia.h`; includes generated `gosequoiafuncs.h` when dlopen mode is active.
- **Integration role:** Compile-time bridge that lets calling code stay uniform across static-link and runtime-load configurations.
- **Risks:** Header explicitly documents non-thread-safe lifecycle APIs; misuse in multithreaded callers can cause races.
- **Study notes:** This header is the contract boundary; threading guarantees are intentionally left to higher layers.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/internal/sequoia/gosequoiafuncs.h`
- **Purpose:** Auto-generated canonical list of Sequoia API functions used by the shim/wrappers.
- **Important symbols/configuration:** `FUNC`/`VOID_FUNC` macro invocations encode signatures for error handling, mechanism creation, sign/verify, key import, logging callback registration.
- **Dependencies:** Generated from `sequoia.h`; consumed by both declaration and definition macro passes in C/C headers.
- **Integration role:** Single source of truth for wrapper generation, minimizing manual drift across declarations, symbol pointers, and trampoline bodies.
- **Risks:** Regeneration mismatch with actual `sequoia.h` would break ABI at compile/run time; macro misuse can hide type errors on older compilers.
- **Study notes:** Pattern is X-macro style; understanding this file explains why wrapper code is duplicated safely across multiple contexts.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/internal/sequoia/sequoia.go`
- **Purpose:** Go cgo binding layer used by Podman image-signature code to initialize Sequoia library, sign/verify payloads, import keys, and forward logs.
- **Important symbols/configuration:** Build tag `containers_image_sequoia`; cgo flag `-DGO_SEQUOIA_ENABLE_DLOPEN=1`; runtime SONAME selection in `initOnce`; configurable `sequoiaLibraryDir` via `-ldflags -X`; exported callback `sequoia_logrus_logger`; concurrency-safe `Init = sync.OnceValue(initOnce)`.
- **Dependencies:** C shim (`gosequoia.h`), libc (`dlfcn`, `limits`), Go packages `runtime`, `filepath`, `sync`, `unsafe`, `logrus`; Sequoia C structs/functions.
- **Integration role:** High-level API (`SigningMechanism`) wrapping raw C handles and memory management, plus one-time dynamic library + logger initialization for the wider signature subsystem.
- **Risks:** Requires explicit `Init()` before API use (wrappers assert if not initialized); C string/error lifetimes must remain correct; overflow checks only guard `INT_MAX` conversion path; global logger callback and global dlhandle make test isolation and re-init tricky.
- **Study notes:** Error model is C error struct to Go `error` via `cerr.message`; passphrase empty string maps to NULL; comments mark intentionally hard-to-test branches.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/internal/sequoia/sequoia.h`
- **Purpose:** C ABI header for `libpodman_sequoia` (types, enums, and function prototypes).
- **Important symbols/configuration:** Opaque handle types (`SequoiaMechanism`, `SequoiaSignature`, `SequoiaVerificationResult`, `SequoiaImportResult`); enums `SequoiaErrorKind`, `SequoiaLogLevel`; `SequoiaError {kind,message}`; API surface for mechanism lifecycle, sign/verify, import, logger consumer.
- **Dependencies:** Standard C headers (`stdint.h`, `stddef` via `stdlib.h`, etc.).
- **Integration role:** ABI contract consumed by the generated function list and cgo shim; all higher-level wrappers depend on this signature stability.
- **Risks:** ABI/enum changes upstream can silently desynchronize generated wrapper list if not regenerated; caller must honor ownership/freeing rules for returned objects/errors.
- **Study notes:** Function set is intentionally small and object-oriented via opaque pointers, which simplifies Go binding but centralizes correctness in lifecycle management.

