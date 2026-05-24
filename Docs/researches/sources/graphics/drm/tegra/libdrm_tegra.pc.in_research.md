# Research: sources/graphics/drm/tegra/libdrm_tegra.pc.in

Source group: `group-020532-f1063fedf09e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/drm/tegra/.gitignore`
- **Purpose:** Ignores generated pkg-config artifact `libdrm_tegra.pc`.
- **Key config:** Single ignore rule: `libdrm_tegra.pc`.
- **Dependencies:** Build systems that generate `.pc` from template (`libdrm_tegra.pc.in`).
- **Integration role:** Keeps tree clean across local/autotools-style builds.
- **Risks / study notes:** Minimal risk; if packaging expects committed `.pc`, this rule prevents accidental tracking.

### `sources/graphics/drm/tegra/Android.bp`
- **Purpose:** Android Soong build definition for `libdrm_tegra` shared library.
- **Key config/symbols:** `cc_library_shared`, `vendor: true`, `shared_libs: ["libdrm"]`, `srcs: ["tegra.c"]`, strict warnings with `-Werror`.
- **Dependencies:** Android `libdrm`; compile-time atomic primitive macro.
- **Integration role:** Android-specific build path, distinct from Meson.
- **Risks / study notes:** Only `tegra.c` is compiled here, while Meson builds channel/job/pushbuf/syncpt too; API surface may diverge on Android unless intentionally reduced.

### `sources/graphics/drm/tegra/channel.c`
- **Purpose:** Channel lifecycle and BO mapping APIs over Tegra DRM ioctls.
- **Key symbols:** `drm_tegra_channel_open/close/map/unmap/get_version`, class mapping `drm_tegra_class -> host1x_class`, version-based `cond_shift`.
- **Dependencies:** `DRM_IOCTL_TEGRA_CHANNEL_*`, `private.h` structs, kernel `tegra_drm` UAPI.
- **Integration role:** Connects device/channel context to job submission and pushbuf sync encoding.
- **Risks / study notes:**
  - `drm_tegra_channel_open`: unsupported `version` path returns `-ENOTSUP` without freeing `channel` (and opened context likely remains open).
  - `drm_tegra_channel_unmap`: dereferences `map->channel` before null-checking `map` (null-deref bug).

### `sources/graphics/drm/tegra/job.c`
- **Purpose:** Job object assembly, command list growth, submission, and wait.
- **Key symbols:** `drm_tegra_job_new/free/get_pushbuf/submit/wait`, internal `drm_tegra_job_add_command`.
- **Dependencies:** `DRM_IOCTL_TEGRA_CHANNEL_SUBMIT`, `DRM_IOCTL_TEGRA_SYNCPOINT_WAIT`, `pushbuf` memory from `job_get_pushbuf`.
- **Integration role:** Central execution path between mapped BOs/pushbuf commands and kernel submission.
- **Risks / study notes:**
  - `job_submit` assumes `job->pushbuf` exists; caller misuse can crash.
  - Timeout arithmetic in `job_wait` uses absolute `timeout_ns = now + timeout`; caller must pass expected unit (ns) correctly.

### `sources/graphics/drm/tegra/libdrm_tegra.pc.in`
- **Purpose:** pkg-config template for downstream consumers.
- **Key config:** `Libs: -ldrm_tegra`, include dirs include `${includedir}/libdrm`, `Requires.private: libdrm`.
- **Dependencies:** Autoconf/meson substitution vars (`@prefix@`, `@PACKAGE_VERSION@`).
- **Integration role:** Exposes compile/link metadata to external projects.
- **Risks / study notes:** Straightforward; verify generated include path matches installed header layout.

### `sources/graphics/drm/tegra/meson.build`
- **Purpose:** Primary build/install/test definition for `libdrm_tegra`.
- **Key config/symbols:** Builds `channel.c`, `job.c`, `pushbuf.c`, `syncpt.c`, `tegra.c`; hidden symbol visibility; version `0.<patch>.0`; installs `tegra.h`; symbol export test via `tegra-symbols.txt`.
- **Dependencies:** `libdrm`, threads, atomic ops, project-wide include dirs/config.
- **Integration role:** Canonical non-Android build pipeline and ABI guard (`tegra-symbols-check`).
- **Risks / study notes:** Build/test expectations differ from `Android.bp`; keep parity decisions explicit.

### `sources/graphics/drm/tegra/private.h`
- **Purpose:** Internal types/helpers shared across Tegra DRM implementation files.
- **Key symbols:** `enum host1x_class`, internal structs (`drm_tegra`, `drm_tegra_bo`, `drm_tegra_channel`, `drm_tegra_job`, `drm_tegra_syncpoint`), `container_of`.
- **Dependencies:** `xf86atomic.h`, `tegra_drm.h`, public `tegra.h`.
- **Integration role:** Defines object model used by BO/channel/job/pushbuf/syncpoint modules.
- **Risks / study notes:** Internal state coupling is tight; external API stability relies on hiding these internals correctly.

### `sources/graphics/drm/tegra/pushbuf.c`
- **Purpose:** Pushbuffer growth, command finalization, reloc records, and sync command emission.
- **Key symbols:** `drm_tegra_pushbuf_begin/end/wait/relocate/sync/sync_cond`, `HOST1X_OPCODE_NONINCR`.
- **Dependencies:** `util_math.h` (`ALIGN`), job command/buffer arrays, channel `cond_shift`.
- **Integration role:** Encodes userspace command stream and relocation metadata consumed by `job_submit`.
- **Risks / study notes:**
  - Writes placeholder `0xdeadbeef` at relocation site; correctness depends on kernel patch-up.
  - Caller must manage `ptr` bounds via `begin`; API is low-level and easy to misuse.

### `sources/graphics/drm/tegra/syncpt.c`
- **Purpose:** Syncpoint allocation/free and fence wait helper.
- **Key symbols:** `drm_tegra_syncpoint_new/free`, `drm_tegra_fence_wait`.
- **Dependencies:** `DRM_IOCTL_TEGRA_SYNCPOINT_ALLOCATE/FREE/WAIT`.
- **Integration role:** Provides synchronization primitives used by pushbuf/job completion flow.
- **Risks / study notes:**
  - `drm_tegra_syncpoint_free` dereferences `syncpt->drm` before null check (null-deref bug).
  - `drm_tegra_fence_wait` ignores `timeout` argument (`args.timeout_ns = 0`), suggesting API/behavior mismatch.

### `sources/graphics/drm/tegra/tegra-symbols.txt`
- **Purpose:** Expected exported symbol list for ABI/symbol visibility testing.
- **Key content:** Full public API set for BO/channel/job/pushbuf/syncpoint/fence functions.
- **Dependencies:** Meson `symbols_check` test and linker visibility settings.
- **Integration role:** Prevents accidental API export changes.
- **Risks / study notes:** Must be updated with intentional API additions/removals to keep CI meaningful.

### `sources/graphics/drm/tegra/tegra.c`
- **Purpose:** Core library entry points: device wrap/open/close and BO lifecycle/map/share/import.
- **Key symbols:** `drm_tegra_new/close`, `drm_tegra_bo_*`, internal `drm_tegra_bo_alloc/free`, `fd_get_size`.
- **Dependencies:** libdrm (`drmGetVersion`, `drmCommandWriteRead`, PRIME helpers, GEM ioctls), POSIX mmap/lseek.
- **Integration role:** Foundation object and memory management layer used by higher-level channel/job paths.
- **Risks / study notes:**
  - Mixed error-style returns (`-errno` vs raw libdrm/ioctl return) can complicate caller handling.
  - `drm_tegra_bo_import` depends on `lseek` size probe; may fail for non-seekable dma-buf FDs.
  - `drm_tegra_new` validates driver name prefix `"tegra"`; strictness affects portability to renamed drivers.

### `sources/graphics/drm/tegra/tegra.h`
- **Purpose:** Public API header for Tegra DRM userspace library.
- **Key symbols:** Public object forward declarations; enums (`drm_tegra_class`, `drm_tegra_sync_cond`); fence struct; full function prototypes.
- **Dependencies:** Public kernel UAPI header `tegra_drm.h`.
- **Integration role:** Consumer-facing contract matching exported symbols list.
- **Risks / study notes:** `drm_tegra_fence_wait` exposes `timeout` parameter, but current implementation in `syncpt.c` does not use it; potential semantic inconsistency for clients.

