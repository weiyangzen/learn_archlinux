# Research: sources/graphics/vulkan-loader/scripts/qnx/nto/Makefile

Source group: `group-021926-4b6ff5795a89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-loader/scripts/qnx/nto/Makefile`

**Purpose**
This is a minimal QNX recursive-build entry Makefile. It delegates real build behavior to QNX’s recurse infrastructure rather than defining targets locally.

**Important symbols / configuration**
- `LIST=CPU`  
  Declares the recursion dimension/list as `CPU`, so sub-build traversal is organized per CPU variant.
- `QRECURSE` (defaulted if unset)  
  If not already defined, it is set to `recurse.mk`.
- `QCONFIG` / `QRDIR`  
  When `QCONFIG` exists, `QRDIR=$(dir $(QCONFIG))` derives the directory containing QNX config files.
- `include $(QRDIR)$(QRECURSE)`  
  Includes the recurse make logic from either an explicit `QRECURSE` path or `QRDIR`-prefixed default.

**Dependencies**
- Requires QNX build environment variables/macros (`QCONFIG`, possibly `QRECURSE`) to be provided by the toolchain/env.
- Depends on availability of `recurse.mk` (or alternate `QRECURSE`) in the resolved location.

**Integration role**
- Acts as a bridge between this repo path and QNX’s standard recursive build system.
- Likely used as a platform-specific build hook under Vulkan loader scripts for QNX NTO layouts.

**Risks / gotchas**
- If `QCONFIG` is missing and `recurse.mk` is not in include search path, include will fail.
- Overriding `QRECURSE` incorrectly can silently route to wrong recursion logic.
- `LIST=CPU` assumes expected QNX recurse semantics; mismatched directory structure/CPU variants can break traversal.

**Study notes**
- Track where `QCONFIG` is set in the build invocation to confirm include resolution.
- Compare with sibling QNX Makefiles to verify whether `LIST` values differ (`CPU`, `OS`, etc.) and what that changes.
- Confirm what targets/variables `recurse.mk` injects, since this file itself defines no explicit build targets.

