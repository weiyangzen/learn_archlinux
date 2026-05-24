# Research: sources/gaming/vkd3d-proton/tests/shaders/rt/headers/embedded_root_signature_subobject_rt_conflict_mixed.h

Source group: `group-018390-2cf70973769b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/tests/shaders/rt/headers/default.h`
- **Purpose:** Baseline RT library blob with multiple core entry points (raygen/miss/closest/any-hit/intersect) for default-path tests.
- **Important symbols/config:** `default_code_dxil`, `default_dxil`; embedded names include `RayGen`, `RayMiss`, `RayClosest`, `RayAnyTriangle`, `RayAnyAABB`, `RayIntersect`, and resources like `LocalConstants`, `Flags`, `AS`, `RayPositions`, `Buf`.
- **Dependencies:** `BYTE`, `D3D12_SHADER_BYTECODE`, DXIL container chunks (`DXBC`, `RDAT`, `HASH`, `DXIL`), compiler-specific `UNUSED_ARRAY_ATTR`.
- **Integration role:** Included directly by C tests to feed precompiled shader bytecode into RT state object creation.
- **Risks/study notes:** Opaque generated blob; semantic changes require regeneration from source HLSL, and bindings/entry names are metadata-coupled.

### `sources/gaming/vkd3d-proton/tests/shaders/rt/headers/default_assignment_bindings_rt.h`
- **Purpose:** RT binding-assignment coverage shader set.
- **Important symbols/config:** `default_assignment_bindings_rt_code_dxil`, `..._dxil`; visible symbols `U0`..`U3` and entry points `Entry1`..`Entry4`.
- **Dependencies:** Same DXIL container/runtime types as above.
- **Integration role:** Verifies descriptor/register assignment behavior across multiple entry points in one library.
- **Risks/study notes:** Highly sensitive to register mapping conventions; failures can come from reflection/binding translation, not shader logic.

### `sources/gaming/vkd3d-proton/tests/shaders/rt/headers/default_cs.h`
- **Purpose:** Baseline compute-shader DXIL blob used alongside RT tests.
- **Important symbols/config:** `default_cs_code_dxil`, `default_cs_dxil`, entry `main`; includes `ISG1/OSG1/PSV0` sections (non-RT pipeline metadata).
- **Dependencies:** D3D12 shader bytecode wrapper and DXIL runtime loading.
- **Integration role:** Control/reference shader for non-RT path checks and shared infrastructure validation.
- **Risks/study notes:** Easy to misclassify as RT-only due directory location; this one is compute-oriented.

### `sources/gaming/vkd3d-proton/tests/shaders/rt/headers/dummy_raygen.h`
- **Purpose:** Minimal raygen library blob.
- **Important symbols/config:** `dummy_raygen_code_dxil`, `dummy_raygen_dxil`, entry `main`, resource string `RW`.
- **Dependencies:** Standard DXIL bytecode embedding.
- **Integration role:** Satisfies “raygen required” pipeline setup in tests that do not need full shader behavior.
- **Risks/study notes:** Minimal shader is useful for isolation but can hide integration issues that only appear with richer payload/binding use.

### `sources/gaming/vkd3d-proton/tests/shaders/rt/headers/embedded_root_signature_subobject_rt.h`
- **Purpose:** RT library with an embedded root-signature subobject.
- **Important symbols/config:** `embedded_root_signature_subobject_rt_code_dxil`, symbol `grs`, entry `main`.
- **Dependencies:** DXIL subobject metadata handling in loader/runtime.
- **Integration role:** Exercises embedded RS extraction/association during RT state object creation.
- **Risks/study notes:** Behavior depends on subobject resolution precedence vs externally supplied/global root signatures.

### `sources/gaming/vkd3d-proton/tests/shaders/rt/headers/embedded_root_signature_subobject_rt_conflict.h`
- **Purpose:** Conflict case for embedded root-signature naming/association.
- **Important symbols/config:** Contains both `grs` and `grs2` markers plus `main`.
- **Dependencies:** Same as embedded RS case, plus conflict-resolution logic.
- **Integration role:** Negative/edge test for duplicate/competing RS subobjects.
- **Risks/study notes:** Failures can vary by validator/runtime interpretation order; useful for strict conformance checks.

### `sources/gaming/vkd3d-proton/tests/shaders/rt/headers/embedded_root_signature_subobject_rt_conflict_mixed.h`
- **Purpose:** Mixed-format conflict variant of embedded RS subobjects.
- **Important symbols/config:** `main`, `grs`, conflict-oriented metadata layout differs from previous file.
- **Dependencies:** Parser robustness for subobject metadata encodings.
- **Integration role:** Catches edge cases where mixed metadata styles still must resolve consistently.
- **Risks/study notes:** Good candidate when only one conflict test passes; can expose format-specific parser bugs.

### `sources/gaming/vkd3d-proton/tests/shaders/rt/headers/embedded_subobject.h`
- **Purpose:** Comprehensive embedded-subobject RT library stress blob.
- **Important symbols/config:** Many symbols: `config`, `pconfig`, `grs`, `grs_dummy`, `lrs_raygen`, `lrs_other1`, `lrs_other2`, `thg`, `phg`, `exports1`..`exports4`, plus several RT entry points.
- **Dependencies:** Full RT subobject graph handling (root signatures, hit groups, pipeline config, exports).
- **Integration role:** End-to-end validation of complex RT subobject composition and export wiring.
- **Risks/study notes:** Highest metadata coupling; debugging usually requires reflecting subobject graph, not disassembling shader code first.

### `sources/gaming/vkd3d-proton/tests/shaders/rt/headers/embedded_subobject_dupe.h`
- **Purpose:** Duplicate-subobject naming scenario.
- **Important symbols/config:** `config`, `pconfig`, `config1`, `pconfig1`, `RayGen`.
- **Dependencies:** Symbol/subobject table deduplication or collision checks.
- **Integration role:** Ensures duplicate/near-duplicate subobject names are handled deterministically.
- **Risks/study notes:** Can reveal silent overwrite bugs in name-index maps.

### `sources/gaming/vkd3d-proton/tests/shaders/rt/headers/misfire.h`
- **Purpose:** Miss/raygen interaction test blob.
- **Important symbols/config:** `MissShader`, `GenShader`, resources `AS`, `Origins`, `Buf0`, `Buf1`.
- **Dependencies:** RT pipeline setup with miss + raygen stages and resource access.
- **Integration role:** Validates miss-path behavior and buffer output side effects.
- **Risks/study notes:** Regressions may look like traversal bugs but originate from payload/resource binding mismatches.

### `sources/gaming/vkd3d-proton/tests/shaders/rt/headers/multi_rs.h`
- **Purpose:** Multi-root-signature/multi-shader association test.
- **Important symbols/config:** entries `RayGen`, `RayGenCol`, resources `S`, `T`, `U`.
- **Dependencies:** Root-signature association logic per exported shader/hit group.
- **Integration role:** Checks that distinct signatures/resources map correctly across multiple exports.
- **Risks/study notes:** Ambiguous association ordering is a common failure mode here.

### `sources/gaming/vkd3d-proton/tests/shaders/rt/headers/omm.h`
- **Purpose:** Opacity-micromap-oriented RT test library (inferred from filename + any-hit/closest/miss/gen structure).
- **Important symbols/config:** `AnyHit`, `ClosestHit`, `MissShader`, `GenShader`; resources include `Constants`, `AS`, `Origins`, `Buf`; includes `VERS` chunk with embedded compiler/version metadata.
- **Dependencies:** RT any-hit path plus OMM-capable traversal expectations in the test harness.
- **Integration role:** Feature/behavior validation for OMM-related shader flow and metadata handling.
- **Risks/study notes:** Feature-gated behavior; may fail on platforms lacking required RT/OMM support even if generic DXIL loading works.

### `sources/gaming/vkd3d-proton/tests/shaders/rt/headers/rayquery.h`
- **Purpose:** Ray query shader blob for inline traversal testing.
- **Important symbols/config:** `rayquery_code_dxil`, `rayquery_dxil`; includes `PSV0` and compute-style metadata sections indicating non-library shader execution model.
- **Dependencies:** DXR ray query capability and compute pipeline path.
- **Integration role:** Verifies inline ray-query lowering/runtime behavior independent of full RT pipeline libraries.
- **Risks/study notes:** Capability mismatches often present as compile/validation issues rather than runtime traversal errors.

### `sources/gaming/vkd3d-proton/tests/shaders/rt/headers/static_sampler_rt_lib.h`
- **Purpose:** RT library testing static sampler handling.
- **Important symbols/config:** sampler symbols `ClampSampler`, `WrapSampler`, `ClampWrapSampler`; entries `RayClosest1`, `RayClosest2`, `RayMiss`, `RayGen`; resources `Tex`, `AS`, `Buf`.
- **Dependencies:** Static sampler extraction and root-signature integration for RT libraries.
- **Integration role:** Confirms static sampler metadata survives translation and binds correctly in RT pipelines.
- **Risks/study notes:** Sampler-state mismatch bugs can be subtle (visual/precision differences), so metadata reflection checks are important.

**Cross-file note:** all headers use the same embedding pattern (`static const BYTE ...[]` + `D3D12_SHADER_BYTECODE ...`) with `UNUSED_ARRAY_ATTR`; they are generated artifacts, so source-of-truth is the original shader source + compiler flags, not these byte arrays.

