# Research: sources/multimedia/libcamera/subprojects/packagefiles/libyuv/0004-CMakeLists.txt-Do-not-enable-NEON-for-armel-armhf.patch

Source group: `group-025466-fa45e1eb51c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/subprojects/packagefiles/libyuv/0004-CMakeLists.txt-Do-not-enable-NEON-for-armel-armhf.patch`

**Purpose**
- Debian downstream patch to `libyuv` CMake logic.
- Disables automatic NEON enablement for 32-bit ARM (`^arm` excluding `arm64`) to avoid wrong assumptions on `armel`/`armhf` and prevent build failures.

**Important symbols / configuration touched**
- `CMAKE_SYSTEM_PROCESSOR` → normalized via `string(TOLOWER ... arch_lowercase)`.
- ARM detection condition: `if(arch_lowercase MATCHES "^arm" AND NOT arch_lowercase STREQUAL "arm64")`.
- Previously enabled NEON path is fully commented out:
  - `add_definitions(-DLIBYUV_NEON=1)`
  - object target `${ly_lib_name}_neon` with `compare_neon.cc`, `rotate_neon.cc`, `row_neon.cc`, `scale_neon.cc`
  - `target_compile_options(... -mfpu=neon)`
  - appending NEON objects to `ly_lib_parts`
- Adds status output: `message("Debian-specific: Not enabling NEON on ${arch_lowercase}.")`.

**Dependencies / assumptions**
- Relies on CMake architecture string matching behavior.
- Policy basis explicitly references Debian architecture guarantees (NEON not guaranteed on `armhf`; disabled also on `armel`).

**Integration role in repository**
- This is a packaging-layer patch under `subprojects/packagefiles/libyuv`, not upstream core code.
- Affects how vendored/libcamera build of `libyuv` is configured on Debian-like targets.

**Risks / tradeoffs**
- Performance regression on 32-bit ARM systems that *do* support NEON (optimized kernels no longer built in this path).
- Behavior divergence from upstream `libyuv` CMake may require rebasing/conflict handling when updating source.
- Condition is broad (`^arm`), so all non-`arm64` ARM variants lose NEON here regardless of runtime capability.

**Study notes**
- This is a conservative “correctness/buildability over performance” distro patch.
- If future work needs performance recovery, likely direction is conditional enablement tied to toolchain/arch feature guarantees (or runtime dispatch), rather than blanket compile-time disablement.

