# Research: sources/graphics/drm/tests/nouveau/meson.build

Source group: `group-020539-d9211a67026b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/drm/tests/nouveau/.gitignore`

- **Purpose**: Ignores the built test binary `threaded` in this directory.
- **Important symbols/config**: Single ignore entry: `threaded`.
- **Dependencies**: None (git metadata only).
- **Integration role**: Keeps local/build artifacts out of version control for the Nouveau threaded test.
- **Risks**: Minimal; if additional artifacts are produced, they are not covered here.
- **Study notes**: Confirms the expected Meson output target name matches `threaded`.

## `sources/graphics/drm/tests/nouveau/meson.build`

- **Purpose**: Defines and registers the `threaded` Nouveau DRM test executable.
- **Important symbols/config**:
  - Target: `threaded` from `threaded.c`.
  - Dependencies: `dep_dl`, `dep_threads`.
  - Includes: `inc_root`, `inc_drm`, `../../nouveau`.
  - Link libs: `libdrm`, `libdrm_nouveau`.
  - Compile args: `libdrm_c_args`.
  - Test registration: `test('threaded', threaded)`.
- **Dependencies**: Meson globals from parent build (deps/includes/libs/flags), pthreads, `dl`, libdrm core + Nouveau backend.
- **Integration role**: Hooks the race/regression test into the DRM test suite so CI/local test runners execute it.
- **Risks**: Build can fail if parent Meson context does not provide expected variables or if Nouveau/libdrm-nouveau is unavailable.
- **Study notes**: No special runtime args configured in Meson; optional device path is passed manually when invoking binary directly.

## `sources/graphics/drm/tests/nouveau/threaded.c`

- **Purpose**: Stress-tests concurrent PRIME BO import/ref/unref paths on Nouveau, watching for `DRM_IOCTL_GEM_CLOSE` returning `EINVAL` (likely close/open race symptom).
- **Important symbols/config**:
  - `old_ioctl`: function pointer resolved via `dlsym(RTLD_NEXT, "ioctl")`.
  - `failed`: global flag set when intercepted `ioctl(... DRM_IOCTL_GEM_CLOSE ...)` fails with `EINVAL`.
  - `import_fd`: PRIME fd exported once and repeatedly imported by worker threads.
  - `ioctl` override: interposes calls to inspect GEM_CLOSE failures.
  - `openclose(void *dev)`: loops 100,000 times calling `nouveau_bo_prime_handle_ref()` then `nouveau_bo_ref(NULL, &bo)`.
  - `main` flow:
    - Open two render-node fds (`drmOpenWithType` or explicit path).
    - Wrap both as `nouveau_device`.
    - Create BO on second device, export PRIME fd.
    - Spawn two pthreads against first device doing repeated import/release.
    - Cleanup devices/fds/BO; return `failed`.
- **Dependencies**:
  - System: `pthread`, `dl`, `ioctl`, file open/close APIs.
  - DRM/Nouveau APIs: `drmOpenWithType`, `drmGetVersion`, `nouveau_device_wrap`, `nouveau_bo_new`, `nouveau_bo_set_prime`, `nouveau_bo_prime_handle_ref`, `nouveau_bo_ref`.
- **Integration role**: Runtime regression detector for thread-safety issues in Nouveau BO lifecycle and GEM close behavior; suitable for CI pass/fail via exit code.
- **Risks**:
  - `pthread_join` is unconditional even if thread creation is skipped on setup error; `t1/t2` may be uninitialized.
  - No explicit checks on `dlsym` or `pthread_create` return values.
  - Heavy loop count can make runtime long on slow/contended environments.
  - Behavior depends on availability/permissions of Nouveau render node; returns skip-like code (`77`) in auto-discovery path if unavailable.
- **Study notes**:
  - Test is specifically looking for kernel/userspace race manifestation as `GEM_CLOSE + EINVAL`.
  - Uses two device handles/fds to exercise PRIME export/import cross-handle behavior.
  - Interposed `ioctl` is central to signal detection; final stderr message explains race interpretation.

