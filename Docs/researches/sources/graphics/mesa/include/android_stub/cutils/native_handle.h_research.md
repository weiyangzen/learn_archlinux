# Research: sources/graphics/mesa/include/android_stub/cutils/native_handle.h

Source group: `group-020651-b34c9bd26bfb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/include/android_stub/cutils/native_handle.h`

**Purpose**
- Declares Android-style `native_handle_t` ABI for passing mixed FD/int payloads (buffer handles) across components.
- Acts as a stub/compatibility header under Mesa’s Android shim area (`android_stub`), exposing API shape without implementation details here.

**Important symbols / configuration**
- `NATIVE_HANDLE_MAX_FDS` / `NATIVE_HANDLE_MAX_INTS`: hard caps (1024 each) for dynamic creation.
- `NATIVE_HANDLE_DECLARE_STORAGE(name, maxFds, maxInts)`: stack/static storage helper sized for header + payload, aligned to `native_handle_t`.
- `native_handle_t`:
  - `version` (expected `sizeof(native_handle_t)`),
  - `numFds`, `numInts`,
  - trailing payload `data[0]` containing first FDs then ints.
- `buffer_handle_t`: `const native_handle_t*` alias.
- Lifecycle/ownership APIs:
  - create/init/clone/delete: `native_handle_create`, `native_handle_init`, `native_handle_clone`, `native_handle_delete`.
  - FD operations + fdsan tag management: `native_handle_close`, `native_handle_close_with_tag`, `native_handle_set_fdsan_tag`, `native_handle_unset_fdsan_tag`.

**Dependencies**
- C11 alignment via `<stdalign.h>` (`alignas` usage in storage macro).
- C/C++ interop guarded with `extern "C"`.
- Clang-specific diagnostic guards around zero-length array warning.

**Integration role**
- Provides common handle contract expected by Android-oriented graphics/memory paths (e.g., buffer handles shared between EGL/Gralloc-like boundaries).
- Separates allocation/free from FD closing, so callers must explicitly coordinate ownership and cleanup order.

**Risks / gotchas**
- `data[0]` is a non-standard flexible-array idiom; portability/toolchain assumptions matter.
- Mis-sized storage with `native_handle_init` can cause memory corruption if `numFds/numInts` exceed declared capacity.
- `native_handle_delete` does **not** close FDs; leak risk if `native_handle_close*` is skipped.
- Mixing tagged/untagged FDs may trigger fdsan exceptions; ownership tagging discipline is required.
- API docs mention bounds checks, but enforcement depends on implementation (not shown here).

**Study notes**
- Verify implementation side for:
  - validation of `numFds/numInts` and negative values,
  - exact error-code behavior,
  - fdsan tag derivation and close semantics.
- When auditing callers, check they follow: `create/init -> (optional tag set) -> close -> delete` and avoid double-close/double-free patterns.

