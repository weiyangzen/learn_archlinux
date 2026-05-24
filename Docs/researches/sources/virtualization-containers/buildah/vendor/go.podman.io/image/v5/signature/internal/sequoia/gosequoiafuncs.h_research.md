# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/internal/sequoia/gosequoiafuncs.h

Source group: `group-027996-5787433e84ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `gosequoia.c`
- **Purpose**: Runtime loader/shim for Sequoia C API. When `GO_SEQUOIA_ENABLE_DLOPEN=1`, it `dlopen`s the library, resolves symbols listed in `gosequoiafuncs.h`, and exposes `go_*` wrapper functions. Otherwise it becomes a no-op compatibility layer.
- **Important symbols/config**
  - `GO_SEQUOIA_ENABLE_DLOPEN`, `SEQUOIA_SONAME`, `GO_SEQUOIA_ENABLE_PTHREAD` drive behavior.
  - Global state: `static void *go_sequoia_dlhandle;` and per-function pointers `go_sequoia_sym_*`.
  - API: `go_sequoia_ensure_library`, `go_sequoia_unload_library`, `go_sequoia_is_usable`.
  - `ENSURE_LIBRARY` optionally does one-time auto-load (with `pthread_once` if enabled).
- **Dependencies**: `dlfcn.h` (`dlopen`, `dlsym`, `dlclose`), `assert.h`, optional `pthread.h`, generated `gosequoiafuncs.h`.
- **Integration role**: Isolates dynamic linking concerns from Go code; Go calls `go_*` symbols regardless of static/dynamic mode.
- **Risks**
  - Thread-safety caveats: global mutable state; header explicitly says ensure/unload/is_usable are not thread-safe.
  - Wrappers `assert` symbol pointers; in release builds with `NDEBUG`, failed resolution could crash differently if misuse occurs.
  - On symbol resolution failure it closes handle and resets only handle immediately; full pointer reset occurs in unload path.
- **Study notes**: Macro-driven generation avoids manual drift with Sequoia API, but understanding requires reading `gosequoiafuncs.h` expansion mentally.

## `gosequoia.h`
- **Purpose**: Public shim header for C/CGO callers.
- **Important symbols/config**
  - If dlopen mode: declares `go_*` wrappers for all Sequoia functions via `gosequoiafuncs.h` and maps usage through `GO_SEQUOIA_FUNC(name) -> go_name`.
  - If not dlopen mode: `GO_SEQUOIA_FUNC(name) -> name` (direct link path).
  - Declares lifecycle helpers (`go_sequoia_ensure_library`, `go_sequoia_unload_library`, `go_sequoia_is_usable`) with thread-safety notes.
- **Dependencies**: `sequoia.h` ABI header, `gosequoiafuncs.h`.
- **Integration role**: Single include point that hides whether calls are direct or redirected.
- **Risks**: Consumers must honor locking requirements around ensure/unload/is_usable in multithreaded use.
- **Study notes**: `GO_SEQUOIA_FUNC` enables call-site portability, though `sequoia.go` directly calls `go_*` functions.

## `gosequoiafuncs.h`
- **Purpose**: Auto-generated function list from `sequoia.h`, used as X-macro input.
- **Important symbols/config**: `FUNC`/`VOID_FUNC` entries define the exact exported Sequoia operations used (mechanism lifecycle, sign/verify/import, logger setup, error free).
- **Dependencies**: Must stay synchronized with upstream `sequoia.h` signatures.
- **Integration role**: Shared source of truth for:
  - function-pointer declarations,
  - wrapper definitions,
  - symbol-resolution checks.
- **Risks**
  - Signature mismatch with actual library ABI would cause runtime corruption/crashes.
  - Regeneration process is implicit; drift risk if `sequoia.h` changes without regenerating.
- **Study notes**: This file is the quickest map of all Sequoia API surface actually consumed by this package.

## `sequoia.go`
- **Purpose**: Go CGO binding implementing signing/verification/key import over `libpodman_sequoia`.
- **Important symbols/config**
  - Build tag: `//go:build containers_image_sequoia`.
  - CGO flags: `-I. -DGO_SEQUOIA_ENABLE_DLOPEN=1`.
  - `sequoiaLibraryDir` is link-time overridable via `-ldflags -X ...`.
  - `SigningMechanism` wraps `*C.SequoiaMechanism`.
  - `Init = sync.OnceValue(initOnce)` makes initialization goroutine-safe and one-time.
  - `initOnce` chooses SONAME by OS (`linux`/`darwin`), calls `go_sequoia_ensure_library(RTLD_NOW|RTLD_GLOBAL)`, then registers log callback.
- **Dependencies**: CGO/C runtime (`C.CString`, `C.free`, `unsafe`), `runtime`, `filepath`, `sync`, `logrus`, shim C API (`gosequoia.h`).
- **Integration role**: High-level Go interface for signatures and key management used by container image signature flows.
- **Risks**
  - Memory/lifetime correctness depends on strict C allocation/free pairing.
  - `unsafe.SliceData` is passed even for possibly empty slices; relies on C API tolerating null/unused pointers for zero lengths.
  - Overflow guards only cover `size > INT_MAX`; other ABI assumptions remain.
  - Dynamic load failure is runtime-only and environment-sensitive (library path/SONAME).
- **Study notes**: Error handling consistently converts `SequoiaError.message` to Go errors and frees error objects; good pattern to replicate for new bindings.

## `sequoia.h`
- **Purpose**: C ABI header for the Sequoia-backed library (`libpodman_sequoia`) consumed via CGO.
- **Important symbols/config**
  - Core opaque types: `SequoiaMechanism`, `SequoiaSignature`, `SequoiaVerificationResult`, `SequoiaImportResult`.
  - Error/log enums: `SequoiaErrorKind`, `SequoiaLogLevel`.
  - API groups: mechanism creation/free, sign/verify, import results, logger consumer registration, error free.
- **Dependencies**: Standard C headers (`stdint.h`, `stdlib.h`, etc.); implementation is external shared library.
- **Integration role**: Contract boundary between Go/C shim and Rust-backed Sequoia implementation.
- **Risks**
  - ABI compatibility is critical; any binary-incompatible change affects runtime linking/calls.
  - `message` ownership semantics in `SequoiaError` must be respected via `sequoia_error_free`.
- **Study notes**: This header is the canonical source for generating `gosequoiafuncs.h`; treat it as API authority.

