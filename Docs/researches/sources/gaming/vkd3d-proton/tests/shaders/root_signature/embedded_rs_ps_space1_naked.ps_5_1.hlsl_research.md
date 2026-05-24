# Research: sources/gaming/vkd3d-proton/tests/shaders/root_signature/embedded_rs_ps_space1_naked.ps_5_1.hlsl

Source group: `group-018387-753a349c5608`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `embedded_rs_gs_space0.gs_5_1.hlsl`
- **Purpose:** Geometry-shader test case with an embedded root signature for UAVs in `space0`.
- **Important symbols/config:** `U0`/`U1` as `RWStructuredBuffer<uint>` at `u0/u1, space0`; `[RootSignature("UAV(u0, space = 0), UAV(u1, space = 0)")]`; GS entry `main(point Dummy dummy[1])` with `[maxvertexcount(1)]`.
- **Dependencies:** SM 5.1 HLSL features, UAV writes, `InterlockedAdd`, geometry stage support.
- **Integration role:** Baseline for validating that embedded RS metadata is honored for GS and that both UAV bindings in `space0` are writable.
- **Risks:** No vertex emission despite `maxvertexcount(1)`; test relies on side effects only. Atomic return value `o` is unused except to satisfy intrinsic signature.
- **Study notes:** Compare directly with `_naked` variant to isolate embedded-RS vs externally supplied RS behavior.

### `embedded_rs_gs_space0_naked.gs_5_1.hlsl`
- **Purpose:** Same GS UAV write behavior as above, but without embedded root signature annotation.
- **Important symbols/config:** `U0`/`U1` at `u0/u1, space0`; no `[RootSignature(...)]`.
- **Dependencies:** Same shader model/stage/intrinsic requirements as embedded version.
- **Integration role:** Control case to test pipeline/root-signature provisioning outside shader bytecode.
- **Risks:** If test harness accidentally reuses embedded RS assumptions, this file may mask configuration bugs.
- **Study notes:** Expected runtime behavior should match embedded variant only when external RS matches `u0/u1 space0`.

### `embedded_rs_gs_space1.gs_5_1.hlsl`
- **Purpose:** GS embedded-RS test for UAV namespace `space1`.
- **Important symbols/config:** `U0`/`U1` at `u0/u1, space1`; embedded RS declares both UAVs in `space=1`.
- **Dependencies:** SM 5.1 GS + UAV atomics in nonzero register space.
- **Integration role:** Verifies register-space remapping (`space1`) and embedded RS decoding in GS path.
- **Risks:** Body updates `U0[0]` and `U0[1]` (not `U1[0]`), creating asymmetry vs other files; could be intentional coverage or a typo depending on harness expectations.
- **Study notes:** Check paired test expectations for whether `U1` should remain untouched and `U0[1]` should increment.

### `embedded_rs_gs_space1_naked.gs_5_1.hlsl`
- **Purpose:** Non-embedded counterpart of `space1` GS case.
- **Important symbols/config:** `U0`/`U1` in `space1`; no root-signature attribute.
- **Dependencies:** Same as GS `space1` embedded file.
- **Integration role:** Control for external RS binding in `space1`.
- **Risks:** Same asymmetry (`U0[0]`, `U0[1]`) risk as embedded variant; correctness depends on intended assertion logic.
- **Study notes:** Useful for confirming whether observed behavior differences are RS-source related vs shader-body related.

### `embedded_rs_ps_space0.ps_5_1.hlsl`
- **Purpose:** Pixel-shader embedded-RS test for UAV writes in `space0`.
- **Important symbols/config:** `U0`/`U1` at `u0/u1, space0`; embedded RS declares both UAVs.
- **Dependencies:** SM 5.1 PS UAV support and atomic ops.
- **Integration role:** Stage-specific validation that embedded RS works for PS, not just VS/GS.
- **Risks:** No color output; pass criteria depend entirely on UAV side effects and draw/dispatch setup.
- **Study notes:** Acts as straightforward two-buffer increment pattern for harness assertions.

### `embedded_rs_ps_space0_naked.ps_5_1.hlsl`
- **Purpose:** PS control case without embedded RS for `space0`.
- **Important symbols/config:** Same UAV declarations as embedded version; no RS attribute.
- **Dependencies:** Same PS UAV requirements.
- **Integration role:** Confirms external RS path equivalence for PS stage in `space0`.
- **Risks:** Misconfigured external RS can cause silent UAV binding failures if not strongly asserted.
- **Study notes:** Should produce identical UAV increments when pipeline state is correctly configured.

### `embedded_rs_ps_space1.ps_5_1.hlsl`
- **Purpose:** PS embedded-RS test for UAVs in `space1`.
- **Important symbols/config:** `U0`/`U1` at `u0/u1, space1`; embedded RS explicitly uses `space=1`.
- **Dependencies:** SM 5.1 register-space-aware binding + UAV atomics.
- **Integration role:** Ensures non-default register spaces are handled correctly in PS embedded RS parsing/binding.
- **Risks:** If runtime collapses spaces incorrectly, this can alias with `space0` resources and hide defects unless tests isolate spaces.
- **Study notes:** Pair with `space0` case to verify space-specific binding tables.

### `embedded_rs_ps_space1_naked.ps_5_1.hlsl`
- **Purpose:** PS `space1` control case with no embedded RS.
- **Important symbols/config:** UAVs at `u0/u1, space1`; no root-signature attribute.
- **Dependencies:** Same as PS `space1` embedded variant.
- **Integration role:** Validates external RS authoring/attachment for `space1` in PS.
- **Risks:** External RS mismatch (wrong space) may compile but fail at runtime assertions.
- **Study notes:** Differential comparison with embedded version isolates RS-source effects.

### `embedded_rs_vs_space0.vs_5_1.hlsl`
- **Purpose:** Vertex-shader embedded-RS test for UAV writes in `space0`.
- **Important symbols/config:** `U0`/`U1` at `u0/u1, space0`; embedded RS for both UAVs; returns `SV_Position` as `1.0.xxxx`.
- **Dependencies:** SM 5.1 VS UAV write capability, atomic intrinsic support.
- **Integration role:** Checks embedded RS functionality in VS stage plus minimal valid VS output contract.
- **Risks:** Constant position output can collapse geometry; test must only care about UAV counters.
- **Study notes:** Serves as VS analog of PS/GS patterns for stage parity.

### `embedded_rs_vs_space0_naked.vs_5_1.hlsl`
- **Purpose:** VS `space0` control shader without embedded RS.
- **Important symbols/config:** Same UAV usage and output as embedded file, minus RS attribute.
- **Dependencies:** Same as embedded VS variant.
- **Integration role:** External-RS comparison case for VS in default register space.
- **Risks:** If harness implicitly depends on embedded RS, this case may fail for setup reasons rather than shader logic.
- **Study notes:** Expected UAV increments and position output should otherwise match embedded variant.

### `embedded_rs_vs_space1.vs_5_1.hlsl`
- **Purpose:** VS embedded-RS test for UAV bindings in `space1`.
- **Important symbols/config:** `U0`/`U1` at `u0/u1, space1`; embedded RS declares `space=1`; fixed `SV_Position` return.
- **Dependencies:** SM 5.1 register-space binding in VS with UAV atomics.
- **Integration role:** Verifies VS-stage handling of embedded RS when using nonzero register spaces.
- **Risks:** Register-space translation bugs may bind wrong resources while shader still executes.
- **Study notes:** Good probe for descriptor-set/space mapping correctness in D3D12-to-Vulkan translation paths.

### `embedded_rs_vs_space1_naked.vs_5_1.hlsl`
- **Purpose:** VS `space1` control shader without embedded root signature.
- **Important symbols/config:** UAVs in `space1`, atomic increments, constant `SV_Position`, no RS annotation.
- **Dependencies:** Same VS UAV/SM 5.1 requirements.
- **Integration role:** External-RS equivalence check for VS non-default space.
- **Risks:** Test validity depends on explicit external RS matching `u0/u1 space1`; otherwise failures may be setup-only.
- **Study notes:** Completes embedded-vs-naked matrix across VS/PS/GS and `space0/space1`.

