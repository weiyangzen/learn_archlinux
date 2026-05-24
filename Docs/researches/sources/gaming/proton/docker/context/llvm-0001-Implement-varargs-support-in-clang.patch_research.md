# Research: sources/gaming/proton/docker/context/llvm-0001-Implement-varargs-support-in-clang.patch

Source group: `group-017918-e0c16959afec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/docker/context/.gitkeep`
- **Purpose:** Empty placeholder file to keep `docker/context/` tracked in git.
- **Important symbols/configuration:** None (empty file).
- **Dependencies:** Git behavior around empty directories.
- **Integration role:** Ensures the Docker build context directory exists even before patches/assets are added.
- **Risks:** None functionally; easy to overlook because it carries no content.
- **Study notes:** Treat as repository-structure metadata, not executable/config logic.

### `sources/gaming/proton/docker/context/llvm-0001-Implement-varargs-support-in-clang.patch`
- **Purpose:** Adds Clang codegen support for correct Arm64EC varargs ABI handling by reusing Win x86_64 argument classification rules.
- **Important symbols/configuration:**
  - `ABIInfo::classifyArgForArm64ECVarArg(QualType)` added as virtual hook.
  - `WinX86_64ABIInfo::classifyArgForArm64ECVarArg` override delegates to existing Win x64 `classify(...)`.
  - `AArch64ABIInfo` now owns `WinX86_64CodegenInfo` (created only for `isWindowsArm64EC()` triples).
  - `AArch64ABIInfo::classifyArgumentType(...)` switches to x86_64 classification for variadic Arm64EC functions.
  - `AArch64ABIInfo::EmitMSVAArg(...)` updates indirect-passing rule for Arm64EC: pass by reference if size `>64` bits or size is not power-of-two (MS x64 vararg rule).
  - Constructor plumbing changed from `CodeGenTypes` to `CodeGenModule` in AArch64 target codegen classes to enable nested WinX86_64 creation.
  - Adds `clang/test/CodeGen/arm64ec-varargs.c`.
- **Dependencies:**
  - Clang CodeGen ABI layers (`ABIInfo`, target-specific ABIInfo classes).
  - Triple checks (`isWindowsArm64EC()`), LLVM helper `llvm::isPowerOf2_64`.
  - Existing Win x64 codegen factory (`createWinX86_64TargetCodeGenInfo`).
  - LLVM IR/FileCheck-based codegen tests.
- **Integration role:** This patch is part of the Proton Docker context LLVM patch stack, likely applied during toolchain build to fix Arm64EC varargs correctness in produced binaries.
- **Risks:**
  - Cross-target coupling: AArch64 path now depends on WinX86_64 classifier behavior.
  - Default virtual implementation is `llvm_unreachable`, so incorrect call routing outside x86 override would hard-fail.
  - Test coverage in this patch is narrow (few struct shapes).
- **Study notes:**
  - Focus on why Arm64EC varargs intentionally follow MS x64 classification instead of AArch64 ABI defaults.
  - Compare `classifyArgumentType` vs `EmitMSVAArg` paths to understand call-site vs va_arg retrieval consistency.
  - The referenced issue `#89615` is the bug anchor for behavior validation.

### `sources/gaming/proton/docker/context/llvm-0002-Add-non-power-of-two-testcase.patch`
- **Purpose:** Extends the new Arm64EC varargs test with a non-power-of-two aggregate size case.
- **Important symbols/configuration:**
  - In `arm64ec-varargs.c`, struct `B` changes from `float[4]` to `char[6]` (48-bit / non-power-of-two width).
  - Adds struct `C` (`float[4]`) so test covers both non-power-of-two (`B`) and larger power-of-two (`C`) varargs.
  - Renames local varargs handle `b` -> `args` for clarity.
  - FileCheck expectations updated to confirm:
    - `B` is passed/loaded indirectly with 6-byte memcpy and alignment 1.
    - `C` is also indirect (16-byte aggregate) under MS x64 vararg rule.
- **Dependencies:**
  - Builds directly on patch 0001 behavior.
  - LLVM IR codegen + FileCheck matcher stability.
- **Integration role:** Regression/coverage patch in the same Docker LLVM patch series; validates the ABI rule branch for non-power-of-two widths.
- **Risks:**
  - Test is highly IR-shape-specific and may be brittle across benign codegen refactors.
  - Still limited to a small set of types; does not exhaust all odd-size/packing/alignment variants.
- **Study notes:**
  - This patch is evidence that the `!isPowerOf2(width)` clause in `EmitMSVAArg` is intentional and tested.
  - Useful follow-up cases: packed structs, mixed scalar/aggregate varargs, and boundary sizes (8-byte vs 9-byte).

