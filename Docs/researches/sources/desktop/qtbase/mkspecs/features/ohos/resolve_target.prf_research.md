# Research: sources/desktop/qtbase/mkspecs/features/ohos/resolve_target.prf

Source group: `group-013795-c86bdd1988a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/mkspecs/features/ohos/ohos.prf`

**Purpose**
- Adds OHOS-specific qmake behavior for target naming, linker soname, and install path handling.

**Important symbols / configuration**
- `contains(TEMPLATE, "app")`: applies app-target logic.
- `!contains(TARGET, "\\.so")`: if app target name is not already `.so`, rewrites:
  - `TARGET = lib$${TARGET}.so`
- `QMAKE_LFLAGS += -Wl,-soname,$$shell_quote($$TARGET)`: injects SONAME equal to computed target name.
- `ohos_install:!static:contains(TEMPLATE, "app|lib")`: gated install rule (requires `ohos_install` scope, non-static build, app/lib template).
- `target.path = /libs/$$OHOS_TARGET_ARCH/`: architecture-scoped install destination.
- `INSTALLS *= target`: registers target in qmake install set.

**Dependencies**
- qmake built-ins: `TEMPLATE`, `TARGET`, `QMAKE_LFLAGS`, `INSTALLS`.
- External/config symbol: `OHOS_TARGET_ARCH` must be defined elsewhere.
- Linker behavior depends on `-Wl,-soname` support in toolchain.

**Integration role**
- Acts as a platform feature file to normalize OHOS output artifacts and install layout.
- Likely consumed indirectly through feature loading in OHOS mkspec flows.

**Risks / edge cases**
- Converting app `TARGET` to `lib*.so` is unusual for “app” template and may surprise downstream packaging or runtime expectations.
- Simple `.so` suffix check can miss versioned names (`.so.1`) or nonstandard naming.
- Fixed install root `/libs/...` may conflict with custom staging/prefix policies.
- SONAME tied directly to filename may be insufficient if versioned ABI policy is needed.

**Study notes**
- Verify where `ohos_install` scope is enabled and how `OHOS_TARGET_ARCH` is set.
- Check whether OHOS runtime expects shared-library-form executables for app template outputs.
- Compare with other platform `.prf` files to confirm this is intentional, not legacy carryover.

---

### FILE: `sources/desktop/qtbase/mkspecs/features/ohos/resolve_target.prf`

**Purpose**
- Thin feature aggregator that ensures required resolution/config features are loaded for OHOS target resolution.

**Important symbols / configuration**
- `load(resolve_config)`
- `load(ohos)`
- `load(resolve_target)`

**Dependencies**
- Requires feature files/modules named `resolve_config`, `ohos`, and `resolve_target` to exist in qmake feature search paths.

**Integration role**
- Provides ordered composition point: first config resolution, then OHOS platform feature, then generic target resolution.
- Helps centralize OHOS target setup via one include.

**Risks / edge cases**
- Fragile if any loaded feature is missing or if load order assumptions change.
- No local guards/conditions; behavior entirely delegated to loaded features.

**Study notes**
- Inspect loaded feature implementations to understand real target naming/install semantics.
- Confirm whether `load(ohos)` transitively includes `ohos.prf` or parallel logic.

