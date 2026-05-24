# Research: sources/multimedia/gstreamer/subprojects/moltenvk/download-binary.py

Source group: `group-025315-90a2913d79d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/moltenvk/download-binary.py`

**Purpose**
- Meson-invoked helper that downloads a Vulkan SDK binary bundle (prefer GStreamer mirror, fallback to LunarG), verifies SHA-256, then extracts/installs it into a versioned local SDK directory.

**Important symbols / configuration**
- `version = sys.argv[1]`, platform selector `sys.argv[2]`, expected hash `want_sha256 = sys.argv[3]`.
- Platform mapping controls filename parts:
  - `darwin -> target=macos, ext=zip`
  - `linux -> target=linux-x86_64, ext=tar.xz`
  - `windows -> target=windows-X64, ext=exe`
- Paths depend on Meson env vars:
  - `source_dir = $MESON_SOURCE_ROOT/$MESON_SUBDIR`
  - `dest_path = source_dir/BASENAME`
  - `install_dir = source_dir/sdk-<version>`

**Dependencies**
- Python stdlib only: `ssl`, `urllib.request/error`, `hashlib`, `zipfile`, `subprocess`, `os`, `sys`.
- External runtime dependency on downloaded Vulkan SDK installer binary for macOS.

**Integration role**
- Called from `meson.build` via `run_command(...)` before declaring MoltenVK dependency.
- Produces local extracted SDK tree (`sdk-<version>`) consumed by include/library/program overrides.

**Risks / caveats**
- TLS verification is explicitly disabled (`CERT_NONE`); integrity relies solely on pinned SHA-256.
- Full file read in `get_sha256()` (not streamed) may be memory-inefficient for large artifacts.
- Only `zip` extraction path is implemented; `linux/windows` branches set metadata but end in `NotImplementedError`.
- Installer execution (`subprocess.run`) has no explicit `check=True`; failure handling is implicit.
- Uses network at configure time; offline/restricted builds may fail unless artifact already present.

**Study notes**
- This script is effectively a bootstrapping gate for MoltenVK binary provisioning.
- Mirror-first strategy suggests reproducibility and CDN resilience are important in this subproject.

---

## `sources/multimedia/gstreamer/subprojects/moltenvk/meson.build`

**Purpose**
- Defines a Meson subproject for MoltenVK (version `1.4.341.0`) that fetches SDK binaries, selects platform-specific library paths, and exposes a `MoltenVK` dependency plus shader tool overrides.

**Important symbols / configuration**
- Project pinning:
  - `version : '1.4.341.0'`
  - `sha256 = '3b8af7...b196e'`
- Host gating:
  - Requires `host_machine.system() == 'darwin'` (hard error otherwise).
- Subsystem-specific `libdir` resolution:
  - `macos`, `ios`, `ios-simulator`, `tvos`, `tvos-simulator` mapped to different SDK/XCFramework slices.
- Downloader invocation:
  - `run_command(downloader, meson.project_version(), host_system, sha256, check: true)`

**Dependencies**
- Meson built-ins: `find_program`, `run_command`, `declare_dependency`, `override_find_program`, `override_dependency`.
- C compiler object `cc` used to locate `MoltenVK` library in extracted SDK tree.
- Runtime tool overrides point to SDK-provided `glslc` and `glslang`.

**Integration role**
- Produces `vulkan_dep` and overrides dependency name `MoltenVK` for consumers in the larger build.
- On macOS subsystem, installs `libMoltenVK.dylib` to configured `libdir` with runtime tag.
- Standardizes shader tool resolution by forcing subproject-local binaries.

**Risks / caveats**
- Darwin-only gate means no fallback source build path here for non-Apple hosts.
- Strong coupling between pinned version/hash and downloader behavior; mismatch breaks configure.
- Depends on successful side-effectful download/extract during configuration, which can hurt hermetic/reproducible CI unless cached.
- `static: true` in `override_dependency` may surprise consumers expecting dynamic linkage semantics.

**Study notes**
- This Meson file is mostly orchestration glue: platform slice selection + dependency/tool exposure.
- Version/hash pinning indicates intentional binary reproducibility at the subproject level.

