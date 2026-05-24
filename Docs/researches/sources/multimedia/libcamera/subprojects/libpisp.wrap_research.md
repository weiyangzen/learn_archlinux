# Research: sources/multimedia/libcamera/subprojects/libpisp.wrap

Source group: `group-025465-d99de5941b0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/subprojects/.gitignore`

**Purpose**
- Excludes fetched/unpacked Meson subproject artifacts from version control in `subprojects/`.

**Important symbols/config**
- Ignore patterns for vendored dependency directories/archives:
  - `/googletest-release*`
  - `/libpisp`
  - `/libyuv`
  - `/nlohmann_json*`
  - `/packagecache`
  - `/yaml-0.2.5`

**Dependencies**
- Tracks local cache/build-time fetch outputs for `googletest`, `libpisp`, `libyuv`, `nlohmann_json`, `libyaml`, and Meson `packagecache`.

**Integration role**
- Keeps repository clean when Meson wrap downloads materialize under `subprojects/`.
- Supports reproducible CI/dev flows without committing third-party source drops.

**Risks**
- Broad globs (for example `googletest-release*`, `nlohmann_json*`) may hide unexpected local files if naming overlaps.
- If a project ever intentionally vendors one of these directories, it would remain untracked unless `.gitignore` is adjusted.

**Study notes**
- This file is a strong signal the project expects Meson WrapDB/git wraps rather than git submodules for these deps.

---

### `sources/multimedia/libcamera/subprojects/gtest.wrap`

**Purpose**
- Meson wrap definition for fetching GoogleTest/GoogleMock as a file-based dependency.

**Important symbols/config**
- `[wrap-file]`:
  - `directory = googletest-release-1.11.0`
  - `source_url = .../release-1.11.0.zip`
  - `source_hash = 353571...eda55a`
  - Patch from WrapDB:
    - `patch_filename = gtest_1.11.0-1_patch.zip`
    - `patch_hash = d38c39...b7084`
- `[provide]` maps Meson dependency names:
  - `gtest = gtest_dep`
  - `gtest_main = gtest_main_dep`
  - `gmock = gmock_dep`
  - `gmock_main = gmock_main_dep`

**Dependencies**
- External source: GitHub archive for googletest `1.11.0`.
- External patch metadata/content: `wrapdb.mesonbuild.com`.

**Integration role**
- Enables test targets in libcamera to resolve `dependency('gtest')`/`dependency('gmock')` through subprojects fallback.
- Hash pinning improves supply-chain integrity and deterministic fetches.

**Risks**
- Version is pinned to an older release; potential mismatch with newer compilers/toolchains.
- Reliance on remote URLs/WrapDB availability during fresh environment setup.
- Patch layer can diverge from upstream expectations if Meson or toolchain behavior changes.

**Study notes**
- `provide` aliases are key when tracing Meson dependency resolution in parent `meson.build` files.

---

### `sources/multimedia/libcamera/subprojects/libpisp.wrap`

**Purpose**
- Meson git-wrap for Raspberry Pi’s `libpisp` dependency.

**Important symbols/config**
- `[wrap-git]`:
  - `url = https://github.com/raspberrypi/libpisp.git`
  - `revision = v1.5.0`
  - `depth = 1` (shallow clone)

**Dependencies**
- Pulls source directly from GitHub tag/ref `v1.5.0`.

**Integration role**
- Provides `libpisp` as an optional/targeted subproject dependency (likely Raspberry Pi imaging pipeline related, based on name/source).

**Risks**
- Shallow clone reduces history for debugging/bisecting dependency issues.
- Tag-based pin assumes upstream tag immutability and long-term availability.
- Network dependency during configuration if not pre-fetched.

**Study notes**
- Check parent Meson files for platform guards to confirm when `libpisp` is activated.

---

### `sources/multimedia/libcamera/subprojects/libyaml.wrap`

**Purpose**
- Meson wrap for `libyaml` (`yaml-0.2.5`) via tarball + WrapDB patch.

**Important symbols/config**
- `[wrap-file]`:
  - `directory = yaml-0.2.5`
  - `source_url = https://pyyaml.org/download/libyaml/yaml-0.2.5.tar.gz`
  - `source_hash = c642ae...78ef4`
  - Patch:
    - `patch_filename = libyaml_0.2.5-1_patch.zip`
    - `patch_url = https://wrapdb.mesonbuild.com/v2/libyaml_0.2.5-1/get_patch`
    - `patch_hash = bf2e9b...f5b5`
- `[provide]`:
  - `yaml-0.1 = yaml_dep`

**Dependencies**
- Upstream source from `pyyaml.org`.
- Packaging patch from Meson WrapDB.

**Integration role**
- Satisfies Meson dependency queries for `yaml-0.1`, likely for configuration/parsing features in libcamera tooling/components.

**Risks**
- ABI/API expectations tied to `0.2.5`; consumers expecting newer behavior may be constrained.
- Dual remote fetch points increase bootstrap fragility if one host is unavailable.
- Patch maintenance risk if toolchain changes invalidate WrapDB patch assumptions.

**Study notes**
- The `yaml-0.1` provide alias indicates compatibility mapping between pkg-config style naming and subproject target naming.

---

### `sources/multimedia/libcamera/subprojects/libyuv.wrap`

**Purpose**
- Meson git-wrap for Chromium’s `libyuv`, pinned to a specific commit with a local patch.

**Important symbols/config**
- `[wrap-git]`:
  - `directory = libyuv`
  - `url = https://chromium.googlesource.com/libyuv/libyuv.git`
  - `revision = 500f45652c459cfccd20f83f297eb66cb7b015cb` (exact commit pin)
  - `diff_files = libyuv/0004-CMakeLists.txt-Do-not-enable-NEON-for-armel-armhf.patch`

**Dependencies**
- Git source from Chromium Gerrit host.
- In-repo patch file applied after checkout.

**Integration role**
- Supplies pixel format/transform utilities through a tightly pinned libyuv snapshot.
- Local patch suggests build/arch compatibility adjustments (NEON handling on `armel/armhf`) needed by libcamera’s target matrix.

**Risks**
- Commit pin may age and miss upstream fixes/security/perf improvements.
- Custom patch can conflict with future rebases or alternative toolchains.
- Dependency host (`chromium.googlesource.com`) availability affects clean bootstrap.

**Study notes**
- The explicit NEON-related patch is a hotspot for ARM portability; verify this patch whenever updating toolchains or target architectures.

