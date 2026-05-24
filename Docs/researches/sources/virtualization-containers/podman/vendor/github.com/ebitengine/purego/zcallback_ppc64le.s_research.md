# Research: sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/zcallback_ppc64le.s

Source group: `group-035239-d11e8c2cc95e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/zcallback_loong64.s`

- **Purpose**: Auto-generated loong64 callback trampoline table for `purego`; maps entrypoint offset to a callback index, then jumps into shared dispatcher `callbackasm1`.
- **Important symbols/config**:
  - `TEXT callbackasm(SB), NOSPLIT|NOFRAME, $0`
  - Repeated `MOVV $<idx>, R12` + `JMP callbackasm1(SB)` for indices `0..1999`.
  - Build tag: `darwin || freebsd || linux || netbsd`.
  - `#include "textflag.h"` for Go assembler flags/macros.
- **Dependencies**:
  - `callbackasm1(SB)` must exist elsewhere and interpret index from `R12`.
  - Generator `wincallback.go` defines table shape/count.
- **Integration role**: Low-level FFI callback dispatch glue from external/native calls into Go callback handlers managed by `purego`.
- **Risks**:
  - Hard-coded table size (`2000` entries) can mismatch runtime callback allocation policy.
  - Relies on fixed per-entry layout (offset-based dispatch); assembler/backend encoding changes could break assumptions.
  - Arch register contract (`R12`) must stay consistent with `callbackasm1`.
- **Study notes**:
  - Verify bounds/error behavior in `callbackasm1` for out-of-range indices.
  - Cross-check generator constants and entry count across all arch variants.
  - Confirm no platform-specific ABI drift for loong64 call-clobbered registers.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/zcallback_ppc64le.s`

- **Purpose**: ppc64le/Linux variant of the same trampoline table pattern.
- **Important symbols/config**:
  - `TEXT callbackasm(SB), NOSPLIT|NOFRAME, $0`
  - Repeated `MOVD $<idx>, R11` + `BR callbackasm1(SB)` for `0..1999`.
  - Build tag: `linux`.
  - Uses `BR` (branch) and `R11` instead of `JMP`/`R12`.
- **Dependencies**:
  - `callbackasm1(SB)` must read index from `R11`.
  - Same generator dependency (`wincallback.go`).
- **Integration role**: Architecture-specific callback entry fan-out feeding the common Go dispatcher in `purego`.
- **Risks**:
  - Same fixed-size and fixed-layout assumptions as other variants.
  - Register mismatch risk if `callbackasm1` register expectations change.
  - Linux-only build tag means no fallback for other ppc64le OS targets.
- **Study notes**:
  - Check ppc64le ABI usage around `R11` in nearby assembly.
  - Validate that `BR` behavior preserves intended control flow semantics versus `JMP` variants.

## `sources/virtualization-containers/podman/vendor/github.com/ebitengine/purego/zcallback_riscv64.s`

- **Purpose**: riscv64 trampoline table with explicit alignment handling for assembler encoding changes.
- **Important symbols/config**:
  - `TEXT callbackasm(SB), NOSPLIT|NOFRAME, $0`
  - Index loaded via `MOV $<idx>, X7`, then `JMP callbackasm1(SB)`.
  - `PCALIGN $8` inserted for indices `<= 32` due to Go 1.26 compressed encoding behavior (2-byte immediates) to preserve expected 8-byte entry spacing.
  - Build tag: `darwin || freebsd || linux || netbsd`.
- **Dependencies**:
  - `callbackasm1(SB)` must read index from `X7`.
  - Dependency on Go assembler behavior/version assumptions (not just source logic).
- **Integration role**: Same callback-offset-to-index bridge, with extra robustness for riscv64 instruction-size variability.
- **Risks**:
  - Toolchain changes can invalidate entry-size assumptions again.
  - Partial alignment mitigation (only `<=32`) is tightly coupled to current encoding rules.
  - Very large generated table increases code size and maintenance reliance on generator correctness.
- **Study notes**:
  - Audit generator logic for version/arch conditionals producing `PCALIGN`.
  - Verify runtime code that computes callback entry addresses assumes exact 8-byte stride.
  - Regression-test across Go versions (especially around 1.26+) on riscv64.

