# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/internal/sequoia/gosequoiafuncs.h

Source group: `group-037530-807535e4e5f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/internal/sequoia/gosequoia.c`

- **Purpose:** C shim that optionally `dlopen`s the Sequoia C library and exposes `go_*` wrapper symbols for cgo callers.
- **Important symbols/config:**
  - Compile-time gates: `GO_SEQUOIA_ENABLE_DLOPEN`, `SEQUOIA_SONAME`, optional `GO_SEQUOIA_ENABLE_PTHREAD`.
  - Global state: `go_sequoia_dlhandle` plus per-function cached pointers `go_sequoia_sym_*` (generated via `gosequoiafuncs.h` macro expansion).
  - Lifecycle API: `go_sequoia_ensure_library`, `go_sequoia_unload_library`, `go_sequoia_is_usable`.
- **Dependencies:** `dlfcn` (`dlopen/dlsym/dlclose`), `errno` (`-EINVAL`), optional `pthread_once`, generated function list header.
- **Integration role:** Runtime binding layer between Go (`sequoia.go`) and the real `libpodman_sequoia` ABI (`sequoia.h`), allowing late loading and symbol validation.
- **Risks:**
  - Documented non-thread-safe lifecycle APIs; wrappers can race with unload/reload if caller does not serialize.
  - `ensure_library()` aborts process when `SEQUOIA_SONAME` auto-load fails.
  - `-EINVAL` collapses detailed loader/symbol errors.
  - `RTLD_*` behavior depends on platform linker semantics.
- **Study notes:** The macro-generated dual pass (declare function pointers, then emit wrappers) is central; `ENSURE_LIBRARY` behavior changes materially with `SEQUOIA_SONAME`/pthread settings.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/internal/sequoia/gosequoia.h`

- **Purpose:** Public shim header for cgo/C users, selecting direct call vs wrapper call mode.
- **Important symbols/config:**
  - `GO_SEQUOIA_FUNC(name)` maps to `go_##name` when dlopen mode is enabled, otherwise raw `name`.
  - Declares library lifecycle helpers and explicitly warns they are not thread-safe.
  - Includes `sequoia.h` for base ABI types/functions.
- **Dependencies:** `sequoia.h`, `gosequoiafuncs.h`, compile-time `GO_SEQUOIA_ENABLE_DLOPEN`.
- **Integration role:** Compile-time contract that keeps Go code independent of whether Sequoia is linked at build time or loaded dynamically.
- **Risks:** Misuse of lifecycle APIs in multi-threaded contexts can produce races; macro mode mismatch across translation units could cause call-path inconsistencies.
- **Study notes:** This header is the switch point for portability and test/build variants.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/internal/sequoia/gosequoiafuncs.h`

- **Purpose:** Auto-generated canonical function list used for macro expansion in both declarations and wrappers.
- **Important symbols/config:** `FUNC`/`VOID_FUNC` entries enumerate all Sequoia ABI calls used by the Go bridge (mechanism creation, sign/verify, key import, logger setup, frees/getters).
- **Dependencies:** Generated from `sequoia.h`; consumers must define `FUNC` and `VOID_FUNC` macros before include.
- **Integration role:** Single source of truth preventing drift between wrapper declarations, pointer tables, and forwarding functions.
- **Risks:** Regeneration mismatch with actual installed `sequoia.h`/library ABI could break runtime resolution; macro misuse can silently produce wrong signatures.
- **Study notes:** Treat this as generated metadata, not hand-edited logic.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/internal/sequoia/sequoia.go`

- **Purpose:** Go-facing signing/verification implementation over Sequoia via cgo and dynamic library initialization.
- **Important symbols/config:**
  - Build tag: `//go:build containers_image_sequoia`.
  - cgo CFLAGS: `-I. -DGO_SEQUOIA_ENABLE_DLOPEN=1` (forces wrapper mode).
  - `sequoiaLibraryDir` override via `-ldflags -X ...`.
  - `SigningMechanism` methods: `NewMechanismFromDirectory`, `NewEphemeralMechanism`, `SignWithPassphrase`, `Sign`, `Verify`, `ImportKeys`, `Close`.
  - One-time init: `Init = sync.OnceValue(initOnce)`; OS-specific SONAME choice; logger callback hookup.
- **Dependencies:** C shim (`gosequoia.h`), loader constants from `<dlfcn.h>`, `logrus`, `runtime`, `sync`, `unsafe`.
- **Integration role:** High-level API consumed by containers/image signature code; handles C memory ownership/error conversion and links Rust-side logging into Go logging.
- **Risks:**
  - Requires explicit `Init()` call before operational use; failures surface as runtime errors.
  - `Close()` does not nil-check/reset `mechanism`; potential misuse after close is caller-managed.
  - Uses `unsafe.SliceData`; relies on C not retaining input pointers beyond call.
  - Library filename logic supports only Linux/Darwin.
- **Study notes:** Error paths consistently free `SequoiaError`; overflow guards prevent `C.GoBytes` int truncation.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/internal/sequoia/sequoia.h`

- **Purpose:** C ABI header for `libpodman_sequoia` (likely Rust FFI output), defining opaque handles and callable API surface.
- **Important symbols/config:**
  - Enums: `SequoiaErrorKind`, `SequoiaLogLevel`.
  - Opaque structs: `SequoiaMechanism`, `SequoiaSignature`, `SequoiaVerificationResult`, `SequoiaImportResult`.
  - Core ops: mechanism creation/free, sign/verify, import keys, result accessors, logger consumer registration.
- **Dependencies:** Standard C headers (`stdint.h`, `stdlib.h`, etc.); no internal implementation shown here.
- **Integration role:** ABI contract that `gosequoiafuncs.h` mirrors and `gosequoia.c` resolves dynamically.
- **Risks:** ABI/version drift between this header and actual shared library can cause symbol/signature breakage at runtime.
- **Study notes:** Function signatures clarify ownership patterns: explicit `*_free` APIs indicate caller-managed lifecycle for returned objects/errors.

