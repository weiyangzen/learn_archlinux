# Research: sources/graphics/mesa/include/android_stub/ndk/sync.h

Source group: `group-020654-463595cd706e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/include/android_stub/ndk/sync.h`

### Purpose
- Declares Android NDK sync-file fence APIs for asynchronous device work completion tracking.
- Defines the public interface (not implementation) for merging sync fences and querying fence metadata.
- The `android_stub/ndk` path suggests this is used as a compatibility/stub header during Mesa builds that need Android-facing types/APIs.

### Important symbols / configuration
- Include guard: `ANDROID_SYNC_H`.
- C linkage wrappers: `__BEGIN_DECLS` / `__END_DECLS`.
- API level gating: `__INTRODUCED_IN(26)` on exported functions (Android API 26+).
- Core functions:
  - `int32_t sync_merge(const char* name, int32_t fd1, int32_t fd2)`
  - `struct sync_file_info* sync_file_info(int32_t fd)`
  - `void sync_file_info_free(struct sync_file_info* info)`
- Inline helper:
  - `sync_get_fence_info(const struct sync_file_info* info)` casts `info->sync_fence_info` to `struct sync_fence_info*`.
  - Temporarily suppresses `-Wold-style-cast` to keep C/C++ compatibility with strict warning settings.

### Dependencies
- Standard/system headers:
  - `<stdint.h>`
  - `<sys/cdefs.h>` (for Android/Bionic declaration macros and API annotations)
  - `<linux/sync_file.h>` (kernel-facing sync-file/fence structs)
- Relies on Linux sync-file ABI types (`sync_file_info`, `sync_fence_info`).

### Integration role
- Acts as a boundary header between userspace graphics code and Linux/Android sync-fence primitives represented as file descriptors.
- Enables code to:
  - compose fence sets (`sync_merge`),
  - inspect fence state/details (`sync_file_info` + `sync_get_fence_info`),
  - release allocated metadata (`sync_file_info_free`).
- Fits into graphics/driver pipelines where GPU/display operations complete asynchronously and synchronization must be propagated across components.

### Risks / caveats
- ABI/API coupling risk: depends on kernel `sync_file` structures; mismatches across kernel/userspace headers can break assumptions.
- Ownership/lifetime risk:
  - returned `sync_file_info*` must be freed with `sync_file_info_free`.
  - merged/input FDs remain caller-managed.
- Platform/version risk:
  - APIs annotated as introduced in 26; non-Android or lower-API environments need compatible stubs/guards.
- Cast safety/readability risk:
  - inline cast from integer-like field (`sync_fence_info`) to pointer is intentional but fragile if structure definition changes.

### Study notes
- Track fence state model: unsignaled (`0`), signaled (`1`), error (`<0`), and aggregate sync-file semantics.
- Review exact layout/meaning of `struct sync_file_info` and `struct sync_fence_info` in `<linux/sync_file.h>`.
- Verify call sites correctly handle polling/select semantics and FD/resource cleanup paths.

