# Research: sources/multimedia/sof/src/math/iir_llext/CMakeLists.txt

Source group: `group-025916-a88a7321f03a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/math/iir_llext/CMakeLists.txt`
**Purpose**
- Builds an IIR math LLEXT module (`aux1_iir`) only when at least one IIR form is enabled.

**Important symbols/configuration**
- Feature gates:
  - `CONFIG_MATH_IIR_DF1` controls inclusion of DF1 sources.
  - `CONFIG_MATH_IIR_DF2T` controls inclusion of DF2T sources.
- Source aggregation:
  - `df1` list: `../iir_df1*.c` variants (`generic`, `hifi3/4/5`).
  - `df2t` list: `../iir_df2t*.c` variants (`generic`, `hifi3`).
- Build call:
  - `sof_llext_build("aux1_iir" SOURCES iir.c ${df1} ${df2t} LIB openmodules)`.

**Dependencies**
- Depends on parent-directory IIR implementation files.
- Depends on `sof_llext_build` CMake macro and `openmodules` library target.
- Depends on Kconfig-style `CONFIG_*` values being set consistently.

**Integration role**
- Acts as the build-time selector/wrapper that turns core IIR code into a loadable extension artifact.

**Risks**
- Config/build skew: enabling config without matching source/arch support can fail link/build.
- Empty-string source vars (`set(df1 "")`) rely on macro handling; fragile if macro changes.
- Architecture-specific file lists may lag new DSP targets.

**Study notes**
- Verify how `sof_llext_build` handles empty source entries.
- Cross-check `CONFIG_MATH_IIR_*` definitions against platform support matrix.

---

### `sources/multimedia/sof/src/math/iir_llext/iir.c`
**Purpose**
- Minimal module-registration unit for dynamic linking of IIR as an auxiliary LLEXT module.

**Important symbols/configuration**
- Manifest declaration:
  - `mod_manifest[]` in section `.module`, marked `__used`.
  - `SOF_LLEXT_AUX_MANIFEST("IIR", NULL, SOF_REG_UUID(iir))`.
- Build metadata:
  - `SOF_LLEXT_BUILDINFO;`.

**Dependencies**
- Headers from SOF/module ecosystem:
  - UUID/manifest/API/LLEXT infra (`sof/lib/uuid.h`, `module/module/llext.h`, `rimage/.../manifest.h`, etc.).
- Requires a registered `iir` UUID symbol via `SOF_REG_UUID(iir)`.

**Integration role**
- Provides loader-visible metadata so firmware/module loader can identify and bind this extension.

**Risks**
- UUID mismatch or missing registration can break module discovery/loading.
- Section/attribute changes could cause manifest to be stripped by linker/optimizer.
- No runtime logic here; all behavior depends on linked algorithm sources and manifest correctness.

**Study notes**
- Trace where `SOF_REG_UUID(iir)` is defined and validated.
- Confirm manifest fields expected by current rimage/module loader pipeline.

---

### `sources/multimedia/sof/src/math/iir_llext/llext.toml.h`
**Purpose**
- Generates TOML configuration context for the IIR LLEXT module during build tooling/rimage flow.

**Important symbols/configuration**
- Includes:
  - `<tools/rimage/config/platform.toml>`
  - `../iir.toml`
- Module stanza:
  - `[module]`
  - `count = __COUNTER__` (compile-time unique counter value).

**Dependencies**
- Depends on platform TOML template and shared `iir.toml` definitions.
- Depends on preprocessor-driven TOML generation workflow.

**Integration role**
- Bridges module metadata/config into packaging/signing/image tooling for the extension.

**Risks**
- `__COUNTER__` value stability depends on include/expansion order; can affect deterministic outputs.
- Missing/changed fields in included TOML fragments may silently alter packaged metadata.

**Study notes**
- Inspect `../iir.toml` for module-specific capabilities/UUID/class bindings.
- Check whether reproducible builds require pinning or avoiding order-sensitive counters.

