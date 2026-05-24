# Research: sources/desktop/kwin/autotests/effect/data/glplatform/qualcomm-adreno-330-libhybris-gles-3.0

Source group: `group-010888-c45b010d0e63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/autotests/effect/data/glplatform/V3D-V3D_4_2-desktop-2.1`
- Purpose: Golden fixture for Broadcom V3D 4.2 desktop GL identification in KWin GL platform autotests.
- Important symbols/config: `Vendor=Broadcom VideoCore 3D`, `Renderer=V3D 4.2`, `GLSL=false`, `TextureNPOT=false`, `V3D=true`, `Driver=21`, `ChipClass=7000`, `Compositor=4`.
- Dependencies/integration: Depends on parser of `[Driver]/[Settings]` INI keys and stable driver/chip enum mapping.
- Risks/study notes: Encodes limited capability profile (no GLSL/NPOT); high risk if modern V3D behavior diverges but fixture stays static.

### `sources/desktop/kwin/autotests/effect/data/glplatform/VC4-V3D_2_1-desktop-2.1`
- Purpose: Fixture for Broadcom VideoCore IV (`VC4 V3D 2.1`) classification.
- Important symbols/config: `VC4=true`, `GLSL=false`, `TextureNPOT=false`, `Driver=20`, `ChipClass=6000`, `Compositor=4`.
- Dependencies/integration: Validates vendor/renderer string parsing into VC4-specific flags and compositor policy.
- Risks/study notes: Similar to V3D profile but different driver/chip IDs; easy place for enum regression.

### `sources/desktop/kwin/autotests/effect/data/glplatform/amd-catalyst-radeonhd-7700M-3.1.13399`
- Purpose: Proprietary AMD Catalyst path fixture (non-Mesa).
- Important symbols/config: `Catalyst=true`, `Radeon=true`, `LooseBinding=false`, `GLVersion=3,1,13399`, `GLSLVersion=4,40`, `Driver=9`, `ChipClass=999`.
- Dependencies/integration: Tests special handling for Catalyst-style version strings and driver version triplets.
- Risks/study notes: Legacy proprietary stack; parsing quirks (`3,1,13399`) are fragile and important regression targets.

### `sources/desktop/kwin/autotests/effect/data/glplatform/amd-gallium-bonaire-3.0`
- Purpose: Mesa Gallium AMD BONAIRE fixture.
- Important symbols/config: `Mesa=true`, `Gallium=true`, `Radeon=true`, `GLVersion=3,0`, `GLSLVersion=1,30`, `Driver=16`, `ChipClass=10`.
- Dependencies/integration: Confirms Gallium and Radeon flags from X.Org renderer text.
- Risks/study notes: Old Mesa/LLVM metadata; still useful for backward compatibility parsing.

### `sources/desktop/kwin/autotests/effect/data/glplatform/amd-gallium-cayman-gles-3.0`
- Purpose: AMD Gallium with OpenGL ES path fixture.
- Important symbols/config: `Version=OpenGL ES 3.0...`, `GLES=true`, `GLSLVersion=3,0`, `Driver=5`, `ChipClass=8`.
- Dependencies/integration: Exercises GLES detection on AMD Gallium strings.
- Risks/study notes: Mixed desktop file set with GLES content; avoid assumptions that all AMD Gallium entries are desktop GL.

### `sources/desktop/kwin/autotests/effect/data/glplatform/amd-gallium-hawaii-3.0`
- Purpose: AMD HAWAII Gallium fixture at GL 3.0.
- Important symbols/config: `Driver=16`, `ChipClass=10`, Mesa `11.1.2`, GLSL `1.30`.
- Dependencies/integration: Regression guard for older HAWAII identification and driver classification.
- Risks/study notes: Similar to R9 290/Hawaii entries; duplicate family profiles can drift inconsistently.

### `sources/desktop/kwin/autotests/effect/data/glplatform/amd-gallium-navi-4.5`
- Purpose: AMD NAVI10 Gallium modern GL fixture.
- Important symbols/config: `GLVersion=4,5`, `GLSLVersion=4,50`, `MesaVersion=19,3,3`, `ChipClass=14`.
- Dependencies/integration: Validates NAVI-era renderer parsing and high-capability classification.
- Risks/study notes: Vendor string remains `X.Org` here, unlike some later AMD fixtures; parser must rely on combined fields.

### `sources/desktop/kwin/autotests/effect/data/glplatform/amd-gallium-radeon-r9-290-4.5`
- Purpose: AMD Radeon R9 290 (HAWAII) GL 4.5 fixture.
- Important symbols/config: `Renderer` includes both product and `HAWAII`, `Driver=16`, `ChipClass=10`.
- Dependencies/integration: Tests product-name-heavy renderer parsing still maps to Radeon Gallium path.
- Risks/study notes: Long renderer strings with kernel/LLVM tokens are parsing edge cases.

### `sources/desktop/kwin/autotests/effect/data/glplatform/amd-gallium-radeon-rx-480-series-4.5`
- Purpose: RX 480/POLARIS10 Gallium fixture.
- Important symbols/config: `MesaVersion=17,4,0` from devel string, `ChipClass=12`, core profile GL 4.5.
- Dependencies/integration: Ensures parser strips git/devel suffixes into normalized Mesa/driver versions.
- Risks/study notes: Devel build formatting is variable; brittle tokenization risk.

### `sources/desktop/kwin/autotests/effect/data/glplatform/amd-gallium-radeon-rx-550-series-3.1`
- Purpose: RX 550/POLARIS12 lower-GL fixture.
- Important symbols/config: `GLVersion=3,1`, `GLSLVersion=1,40`, `ChipClass=12`.
- Dependencies/integration: Covers same chip class with reduced reported GL capability.
- Risks/study notes: Highlights that chip class does not imply exact GL level in tests.

### `sources/desktop/kwin/autotests/effect/data/glplatform/amd-gallium-radeon-rx-5700-xt-4.6`
- Purpose: RX 5700 XT/NAVI10 higher-end fixture.
- Important symbols/config: `Vendor=AMD`, `GLVersion=4,6`, `GLSLVersion=4,60`, `ChipClass=14`.
- Dependencies/integration: Ensures parser handles non-`X.Org` AMD vendor value while still using Gallium/Mesa flags.
- Risks/study notes: Vendor-string variation within same backend is a key robustness check.

### `sources/desktop/kwin/autotests/effect/data/glplatform/amd-gallium-radeon-rx-580-series-4.5`
- Purpose: RX 580/POLARIS10 fixture.
- Important symbols/config: compatibility profile GL 4.5, `ChipClass=12`, `Driver=16`.
- Dependencies/integration: Regression anchor for Polaris class and Mesa 18.x parsing.
- Risks/study notes: Similar to RX480 file; keep both to catch subtle string-format differences.

### `sources/desktop/kwin/autotests/effect/data/glplatform/amd-gallium-radeon-rx-vega-56-4.5`
- Purpose: Vega56 (VEGA10) Gallium fixture.
- Important symbols/config: `ChipClass=13`, core profile GL 4.5, Mesa 18.1.2.
- Dependencies/integration: Tests VEGA generation mapping to chip class and Radeon path.
- Risks/study notes: Renderer text truncation (`Radeon RX Vega`) may collide with other Vega variants.

### `sources/desktop/kwin/autotests/effect/data/glplatform/amd-gallium-radeon-rx-vega-64-4.5`
- Purpose: Vega64 variant fixture.
- Important symbols/config: same `ChipClass=13`, Mesa 18.0.5, renderer includes `VEGA10`.
- Dependencies/integration: Complements Vega56 with different renderer/version formatting.
- Risks/study notes: Near-duplicate semantics; useful for ensuring string variant tolerance.

### `sources/desktop/kwin/autotests/effect/data/glplatform/amd-gallium-redwood-3.0`
- Purpose: Legacy AMD REDWOOD Gallium fixture.
- Important symbols/config: `Driver=5`, `ChipClass=7`, GL 3.0 / GLSL 1.30.
- Dependencies/integration: Covers old AMD class mapping and older driver enum assignment.
- Risks/study notes: Legacy path likely least exercised; high chance of unnoticed breakage.

### `sources/desktop/kwin/autotests/effect/data/glplatform/amd-gallium-tonga-4.1`
- Purpose: AMD TONGA core-profile fixture.
- Important symbols/config: `GLVersion=4,1`, `GLSLVersion=4,10`, `ChipClass=11`, `Driver=16`.
- Dependencies/integration: Checks mid-generation AMD capabilities and chip-class progression.
- Risks/study notes: Version boundary (4.1 vs 4.5/4.6) matters for effect feature gating logic.

### `sources/desktop/kwin/autotests/effect/data/glplatform/intel-broadwell-gt2-3.3`
- Purpose: Intel Broadwell GT2 Mesa fixture.
- Important symbols/config: `Intel=true`, GL 3.3 core, `Driver=7`, `ChipClass=2999`.
- Dependencies/integration: Validates Intel vendor string parsing from legacy `Intel Open Source Technology Center`.
- Risks/study notes: `ChipClass=2999` appears generic/special-case; verify meaning in classifier code.

### `sources/desktop/kwin/autotests/effect/data/glplatform/intel-haswell-mobile-3.3`
- Purpose: Intel Haswell Mobile fixture.
- Important symbols/config: `ChipClass=2005`, GL/GLSL 3.3, Mesa 11.2.2.
- Dependencies/integration: Distinguishes Haswell chip class from adjacent Intel gens.
- Risks/study notes: Very close format to other Intel fixtures; mapping relies on renderer token.

### `sources/desktop/kwin/autotests/effect/data/glplatform/intel-ivybridge-desktop-3.0`
- Purpose: Ivybridge Desktop GL 3.0 fixture.
- Important symbols/config: Mesa git-style version string, `GLSLVersion=1,30`, `ChipClass=2004`.
- Dependencies/integration: Ensures parser normalizes git-suffixed Mesa versions.
- Risks/study notes: Old non-core-profile format can expose parsing assumptions.

### `sources/desktop/kwin/autotests/effect/data/glplatform/intel-ivybridge-desktop-3.3`
- Purpose: Ivybridge Desktop GL 3.3 core-profile fixture.
- Important symbols/config: same chip class `2004` but upgraded GL/GLSL and cleaner version format.
- Dependencies/integration: Pair with 3.0 fixture to test capability deltas for same generation.
- Risks/study notes: Confirms classification should not be tied to one exact GL level.

### `sources/desktop/kwin/autotests/effect/data/glplatform/intel-ivybridge-mobile-3.3`
- Purpose: Ivybridge Mobile variant fixture.
- Important symbols/config: renderer token `Mobile`, Mesa 12.0.1, `ChipClass=2004`.
- Dependencies/integration: Verifies desktop/mobile naming still maps to same generation class.
- Risks/study notes: Renderer nomenclature differences can affect naive string matching.

### `sources/desktop/kwin/autotests/effect/data/glplatform/intel-kabylake-gt2-4.6`
- Purpose: Modern Intel KBL GT2 fixture with GL 4.6.
- Important symbols/config: `Vendor=Intel`, `Renderer=UHD 620`, `GLSLVersion=4,60`, `ChipClass=2012`.
- Dependencies/integration: Tests newer Intel vendor string format and high-capability stack.
- Risks/study notes: New vs old vendor naming across Intel fixtures should both remain supported.

### `sources/desktop/kwin/autotests/effect/data/glplatform/intel-sandybridge-mobile-3.3`
- Purpose: Sandybridge mobile fixture.
- Important symbols/config: `ChipClass=2003`, GL 3.3 core, Mesa 12.0.1.
- Dependencies/integration: Extends Intel generation ladder for classifier regression coverage.
- Risks/study notes: Legacy generation; useful for minimum-support behavior checks.

### `sources/desktop/kwin/autotests/effect/data/glplatform/intel-skylake-gt2-3.0`
- Purpose: Skylake GT2 fixture with conservative reported GL 3.0.
- Important symbols/config: `Renderer=HD Graphics 520`, `GLSLVersion=1,30`, `ChipClass=2999`.
- Dependencies/integration: Exercises case where newer GPU name appears with older Mesa-reported capabilities.
- Risks/study notes: Potentially surprising pairing (Skylake + GL3.0); good stress test for capability-vs-generation logic.

### `sources/desktop/kwin/autotests/effect/data/glplatform/lima-mali400-desktop-3.0`
- Purpose: Lima (open-source Mali-400) fixture.
- Important symbols/config: `Lima=true`, Mesa 19.1, `Driver=19`, `ChipClass=5000`.
- Dependencies/integration: Covers non-desktop-vendor ARM GPU path with dedicated backend flag.
- Risks/study notes: Distinct ecosystem; parser must not assume x86 desktop conventions.

### `sources/desktop/kwin/autotests/effect/data/glplatform/llvmpipe-10.0`
- Purpose: Software rasterizer fixture (llvmpipe, newer stack).
- Important symbols/config: `SoftwareEmulation=true`, `Gallium=true`, `Driver=12`, `ChipClass=99999`, GL 3.1.
- Dependencies/integration: Ensures KWin can detect software rendering and apply safe compositor behavior.
- Risks/study notes: Performance-sensitive path; misclassification can cause poor UX.

### `sources/desktop/kwin/autotests/effect/data/glplatform/llvmpipe-3.0`
- Purpose: Older llvmpipe Gallium fixture.
- Important symbols/config: `Vendor=VMware, Inc.`, Gallium-style renderer text, GL 3.0.
- Dependencies/integration: Tests historical vendor/renderer formats for same software backend.
- Risks/study notes: Vendor transition (`VMware` vs `Mesa/X.org`) is a known parser edge.

### `sources/desktop/kwin/autotests/effect/data/glplatform/llvmpipe-5.0`
- Purpose: Mid-era llvmpipe fixture (Mesa 17.2.6).
- Important symbols/config: still `SoftwareEmulation=true`, `Driver=12`, `ChipClass=99999`.
- Dependencies/integration: Provides temporal coverage between old and newer llvmpipe formats.
- Risks/study notes: Mostly same semantics as other llvmpipe files; redundancy is intentional for string variance.

### `sources/desktop/kwin/autotests/effect/data/glplatform/nvidia-geforce-gtx-560-4.5`
- Purpose: NVIDIA proprietary driver fixture (GTX 560).
- Important symbols/config: `Nvidia=true`, `PreferBufferSubData=true`, `Driver=8`, `ChipClass=1005`, GL 4.5.
- Dependencies/integration: Validates NVIDIA-specific tuning flag derivation.
- Risks/study notes: Vendor driver strings differ from Mesa conventions; preserve dedicated parsing logic.

### `sources/desktop/kwin/autotests/effect/data/glplatform/nvidia-geforce-gtx-660-3.1`
- Purpose: NVIDIA GTX 660 fixture with GL 3.1 profile.
- Important symbols/config: `ShadingLanguageVersion=... via Cg compiler`, `ChipClass=1999`.
- Dependencies/integration: Covers NVIDIA’s Cg-style shading language string variant.
- Risks/study notes: GLSL reporting format is nonstandard; parser robustness needed.

### `sources/desktop/kwin/autotests/effect/data/glplatform/nvidia-geforce-gtx-950-4.5`
- Purpose: GTX 950 GL 4.5 fixture.
- Important symbols/config: Same NVIDIA flags (`Nvidia`, `PreferBufferSubData`), `DriverVersion=364,19`, `ChipClass=1999`.
- Dependencies/integration: Reinforces mid/newer NVIDIA classification consistency.
- Risks/study notes: Near-duplicate of other Maxwell/Pascal-era entries; keeps version-string coverage.

### `sources/desktop/kwin/autotests/effect/data/glplatform/nvidia-geforce-gtx-970-3.1`
- Purpose: GTX 970 GL 3.1 fixture.
- Important symbols/config: Cg-style GLSL string, `DriverVersion=367,35`, `ChipClass=1999`.
- Dependencies/integration: Tests same GPU family under lower GL context.
- Risks/study notes: Shows capability can vary by context/profile, not just GPU model.

### `sources/desktop/kwin/autotests/effect/data/glplatform/nvidia-geforce-gtx-970M-3.1`
- Purpose: Mobile GTX 970M fixture.
- Important symbols/config: mobile renderer token `970M`, NVIDIA tuning flags preserved.
- Dependencies/integration: Ensures mobile suffix does not break NVIDIA path detection.
- Risks/study notes: Laptop naming variants are easy misparse points.

### `sources/desktop/kwin/autotests/effect/data/glplatform/nvidia-geforce-gtx-980-3.1`
- Purpose: GTX 980 fixture with GL 3.1/Cg-style GLSL reporting.
- Important symbols/config: `Driver=8`, `ChipClass=1999`, `PreferBufferSubData=true`.
- Dependencies/integration: Additional proprietary NVIDIA string sample for regression spread.
- Risks/study notes: High repetition across NVIDIA files; keep synchronized if enum meanings change.

### `sources/desktop/kwin/autotests/effect/data/glplatform/panfrost-malit860-desktop-3.0`
- Purpose: Panfrost (Mali T860) open-source ARM GPU fixture.
- Important symbols/config: `Panfrost=true`, Mesa 19.1, `Driver=18`, `ChipClass=4001`.
- Dependencies/integration: Validates dedicated Panfrost backend detection and classification.
- Risks/study notes: ARM driver ecosystem evolves quickly; fixture may lag real-world capability.

### `sources/desktop/kwin/autotests/effect/data/glplatform/qualcomm-adreno-330-libhybris-gles-3.0`
- Purpose: Qualcomm Adreno GLES/libhybris-style fixture.
- Important symbols/config: `Version=OpenGL ES 2.0 (OpenGL ES 3.0...)`, `GLES=true`, `Adreno=true`, `GLVersion=2,0`, `GLSLVersion=3,0`, `Driver=15`, `ChipClass=3002`.
- Dependencies/integration: Exercises ambiguous/mixed ES version string parsing plus Adreno flagging.
- Risks/study notes: Potential mismatch between declared GL and GLSL versions is intentional parser stress.

### `sources/desktop/kwin/autotests/effect/data/glplatform/virgl-3.1`
- Purpose: Virgl virtual GPU fixture.
- Important symbols/config: `Virgl=true`, `VirtualMachine=true`, `Gallium=true`, `Driver=17`, `ChipClass=99999`.
- Dependencies/integration: Covers virtualized GL stack detection and VM-specific handling paths.
- Risks/study notes: VM graphics behavior differs from physical GPUs; classification impacts compositor expectations.

