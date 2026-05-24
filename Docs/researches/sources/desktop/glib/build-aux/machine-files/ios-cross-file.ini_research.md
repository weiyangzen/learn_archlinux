# Research: sources/desktop/glib/build-aux/machine-files/ios-cross-file.ini

Source group: `group-009735-e12f6e832f54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/build-aux/machine-files/ios-cross-file.ini`

### Purpose
Meson cross-compilation machine file for building GLib (or related components) targeting **iOS device ARM64** (`iPhoneOS.sdk`), not host macOS.

### Important symbols / configuration
- `[constants]`
  - `ios_sdk`: hardcoded Xcode iPhoneOS SDK path.
  - `ios_minver = '12.0'`: deployment target floor.
  - `common_args`: shared compile/link args:
    - `-isysroot <ios_sdk>`
    - `-mios-version-min=12.0`
    - `-F<.../System/Library/Frameworks>` for framework lookup.
- `[host_machine]`
  - `system='darwin'`, `subsystem='ios'`, `cpu_family/cpu='aarch64'`, little-endian.
- `[built-in options]`
  - Applies `common_args` uniformly to C/C++/ObjC/ObjC++ compile and link settings.
- `[properties]`
  - `needs_exe_wrapper = true`: declares target binaries are not runnable on build host.
- `[binaries]`
  - Compilers fixed to clang/clang++ with `-arch arm64`.
  - Tool discovery isolation: `qmake/pkg-config/cmake = 'false'` prevents accidental host dependency pickup.

### Dependencies
- Xcode installation at the exact configured path.
- Apple clang toolchain (`clang`, `clang++`, `ar`, `strip`) available in environment.
- Meson cross-file evaluation support for expressions used in constants.

### Integration role
Used as a Meson `--cross-file` input to enforce deterministic iOS target settings across languages and link stages, while avoiding host-side build tool leakage.

### Risks / caveats
- **Hardcoded SDK path** can break across nonstandard Xcode locations or CI images.
- **Device-only target** (`iPhoneOS.sdk`, `arm64`) does not cover simulator builds.
- **Fixed min iOS version (12.0)** may conflict with project/platform policy.
- Disabling `pkg-config/cmake/qmake` can break dependencies that expect those discovery paths unless fully vendored or otherwise configured.

### Study notes
- This file prioritizes strict, hermetic cross-target behavior over convenience.
- Key design choice: one `common_args` source applied to all languages reduces flag drift.
- The explicit `needs_exe_wrapper` flag is important for cross-check logic during Meson configure/tests.

