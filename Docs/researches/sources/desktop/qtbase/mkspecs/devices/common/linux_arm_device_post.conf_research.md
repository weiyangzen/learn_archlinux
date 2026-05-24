# Research: sources/desktop/qtbase/mkspecs/devices/common/linux_arm_device_post.conf

Source group: `group-013749-7fc423064902`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/mkspecs/devices/common/freebsd_device_post.conf`

**Purpose**
- Post-configuration layer for FreeBSD device mkspecs: validates compiler setup and appends accumulated compiler/linker flags.

**Important symbols / configuration**
- `defineTest(qtConfSanitizeMkspec) { deviceSanityCheckCompiler() }`
- `QMAKE_CFLAGS += $$COMPILER_FLAGS`
- `QMAKE_CXXFLAGS += $$COMPILER_FLAGS`
- `QMAKE_LFLAGS += $$LINKER_FLAGS`

**Dependencies**
- Expects `deviceSanityCheckCompiler()` from Qt configure/qmake test infrastructure.
- Consumes `COMPILER_FLAGS` and `LINKER_FLAGS` prepared earlier (typically pre-conf and device config).

**Integration role**
- Final harmonization point where computed toolchain flags are injected into qmake variables used by generated Makefiles.

**Risks**
- If `COMPILER_FLAGS`/`LINKER_FLAGS` are unset or malformed, bad flags propagate globally.
- Sanity check only validates compiler presence/compatibility, not correctness of all flags.

**Study notes**
- Compare with Linux `*_post.conf` to see shared pattern: sanitize test + final flag append.
- Track where `COMPILER_FLAGS`/`LINKER_FLAGS` are populated for FreeBSD device profiles.

---

### `sources/desktop/qtbase/mkspecs/devices/common/freebsd_device_pre.conf`

**Purpose**
- Pre-configuration baseline for FreeBSD device builds, setting platform defaults, loading shared FreeBSD clang spec, and overriding toolchain commands for cross builds.

**Important symbols / configuration**
- `QT_QPA_DEFAULT_PLATFORM = bsdfb` (default Qt platform plugin target)
- `CONFIG += incremental`, `QMAKE_INCREMENTAL_STYLE = sublib`
- `include(../../freebsd-clang/qmake.conf)`
- `load(device_config)`
- Cross-prefix tool overrides:
  - `QMAKE_CC/CXX = $${CROSS_COMPILE}cc/c++`
  - `QMAKE_LINK/QMAKE_LINK_SHLIB = $${QMAKE_CXX}`
  - `QMAKE_AR/OBJCOPY/NM/STRIP` set via `CROSS_COMPILE`
- `QMAKE_LIBDIR_POST = $$[QT_SYSROOT]/usr/lib`
- Explicit note avoiding `QMAKE_INCDIR` system include injection (include-order bug reference).

**Dependencies**
- Shared spec: `../../freebsd-clang/qmake.conf`
- Dynamic device data from `device_config`
- Environment/config vars: `CROSS_COMPILE`, `QT_SYSROOT`

**Integration role**
- Establishes FreeBSD device toolchain command map before later post-conf flag application.
- Encodes sysroot/library behavior to avoid include-order regressions.

**Risks**
- Wrong `CROSS_COMPILE` prefix silently points to incorrect tools.
- `load(device_config)` has no explicit error branch here; failures may surface indirectly.
- `QMAKE_LIBDIR_POST` assumes sysroot layout (`/usr/lib`) fits target.

**Study notes**
- FreeBSD uses `cc/c++` rather than GNU `gcc/g++` naming in tool overrides.
- The include-order comment is operationally important; likely tied to historical cross-compilation breakage.

---

### `sources/desktop/qtbase/mkspecs/devices/common/linux_arm_device_post.conf`

**Purpose**
- ARM-specific post layer for Linux device mkspecs; selects float ABI flags based on distro options, then reuses generic Linux post logic.

**Important symbols / configuration**
- `contains(DISTRO_OPTS, hard-float)` => `-mfloat-abi=hard`
- `else: !contains(DISTRO_OPTS, aarch64)` => `-mfloat-abi=softfp`
- `include(linux_device_post.conf)`

**Dependencies**
- Relies on `DISTRO_OPTS` contents (`hard-float`, `aarch64`).
- Delegates final sanitation and flag application to `linux_device_post.conf`.

**Integration role**
- Narrow extension layer: computes ARM ABI-specific flags, then passes through common Linux post pipeline.

**Risks**
- Incorrect `DISTRO_OPTS` classification can produce ABI mismatch (runtime/link incompatibility).
- `aarch64` path intentionally skips `-mfloat-abi`; accidental use on non-aarch64 without flags can be subtle.

**Study notes**
- Order matters: ABI flags are set before including common post file, ensuring they flow into `QMAKE_*FLAGS`.

---

### `sources/desktop/qtbase/mkspecs/devices/common/linux_device_post.conf`

**Purpose**
- Generic Linux device post-configuration: compiler sanity check, optional distro-specific linker/runtime path/platform tweaks, and final flag injection.

**Important symbols / configuration**
- `qtConfSanitizeMkspec` invokes `deviceSanityCheckCompiler()`
- `contains(DISTRO_OPTS, deb-multi-arch)` adds:
  - `QMAKE_RPATHLINKDIR_POST += $$[QT_SYSROOT]/usr/lib/$${GCC_MACHINE_DUMP}`
  - `... $$[QT_SYSROOT]/lib/$${GCC_MACHINE_DUMP}`
- `contains(DISTRO_OPTS, boot2qt)` adds `QMAKE_PLATFORM += boot2qt`
- Appends `COMPILER_FLAGS`/`LINKER_FLAGS` to `QMAKE_CFLAGS/CXXFLAGS/LFLAGS`

**Dependencies**
- Variables: `DISTRO_OPTS`, `QT_SYSROOT`, `GCC_MACHINE_DUMP`, `COMPILER_FLAGS`, `LINKER_FLAGS`
- Test/helper: `deviceSanityCheckCompiler()`

**Integration role**
- Shared terminal stage for Linux device mkspecs, including ARM variant via include chaining.

**Risks**
- Wrong `GCC_MACHINE_DUMP` can break multiarch rpath-link resolution.
- `boot2qt` platform tagging may alter downstream qmake behavior; accidental opt-in can change build/runtime assumptions.
- Global append pattern can duplicate/conflict flags if earlier layers already injected similar options.

**Study notes**
- `RPATHLINKDIR_POST` is linker-resolution oriented (build-time), distinct from runtime rpath semantics.
- Acts as central convergence point; good file for tracing final effective flags.

---

### `sources/desktop/qtbase/mkspecs/devices/common/linux_device_pre.conf`

**Purpose**
- Generic Linux device pre-configuration: sets EGLFS default, imports Unix/GCC qmake bases, loads per-device config, and rewires tool commands for cross-compilation.

**Important symbols / configuration**
- `QT_QPA_DEFAULT_PLATFORM = eglfs`
- Incremental build config: `CONFIG += incremental`, `QMAKE_INCREMENTAL_STYLE = sublib`
- Base includes:
  - `../../common/linux.conf`
  - `../../common/gcc-base-unix.conf`
  - `../../common/g++-unix.conf`
- Guarded load:
  - `!load(device_config) { error(Could not successfully load device configuration) }`
- Cross tool overrides:
  - `QMAKE_CC/CXX = $${CROSS_COMPILE}gcc/g++`
  - `QMAKE_LINK* = $${QMAKE_CXX}`
  - `QMAKE_AR/OBJCOPY/NM/STRIP` via prefix
  - LTCG tools: `QMAKE_AR_LTCG`, `QMAKE_NM_LTCG`
- Debian multiarch tweak:
  - `contains(DISTRO_OPTS, deb-multi-arch): QMAKE_PKG_CONFIG = $${CROSS_COMPILE}pkg-config`

**Dependencies**
- Included common qmake specs.
- `device_config` module is mandatory (explicit hard error on failure).
- Variables: `CROSS_COMPILE`, `DISTRO_OPTS`.

**Integration role**
- Foundational Linux device setup consumed by downstream post conf files; defines toolchain command namespace and base behavior.

**Risks**
- Mis-set `CROSS_COMPILE` can redirect every build tool incorrectly.
- Cross-prefixed `pkg-config` for multiarch assumes target-specific wrapper exists.
- For non-GNU toolchains, hardcoded `gcc/g++/gcc-ar/gcc-nm` naming may be incompatible.

**Study notes**
- Strong contrast with FreeBSD pre-conf: Linux path directly includes generic unix/gcc specs and enforces `device_config` load failure early.
- This is the primary place where cross-compilation behavior is concretely established for Linux device mkspecs.

