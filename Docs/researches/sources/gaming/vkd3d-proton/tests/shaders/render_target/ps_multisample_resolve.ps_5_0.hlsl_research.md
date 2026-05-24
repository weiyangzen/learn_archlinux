# Research: sources/gaming/vkd3d-proton/tests/shaders/render_target/ps_multisample_resolve.ps_5_0.hlsl

Source group: `group-018380-011e6fe12ca3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

# Research Notes: group-018380-011e6fe12ca3

## generate_rt_mask.py
- Codegen driver for all RT-mask shaders and combined bytecode table (`rt_masks[]`); depends on Python + shader-header build; central to exhaustive MRT routing tests; regenerate to avoid drift.

## ps_color.ps_5_0.hlsl
- Single-RT constant output (`color` -> `SV_Target`); baseline RTV write sanity and uniform-binding coverage.

## ps_color_2.ps_5_0.hlsl
- Constant color to `SV_Target0/1`; basic MRT fan-out behavior check.

## ps_flat_color.ps_5_0.hlsl
- Hardcoded white pixel shader; deterministic pipeline control case.

## ps_gradient.ps_5_0.hlsl
- Analytic gradient from `TEXCOORD0`; validates interpolation/math with `vs_gradient`.

## ps_multisample_color.ps_5_0.hlsl
- `SV_SampleIndex`-based colors; verifies sample-frequency shading/sample index plumbing.

## ps_multisample_mask.ps_5_0.hlsl
- Packed-cbuffer writes to two RTs plus depth/coverage; stresses coupled MRT/depth/sample-mask semantics.

## ps_multisample_resolve.ps_5_0.hlsl
- Reads selected sample from `Texture2DMS`; manual resolve/probe path for MSAA correctness.

## ps_no_attachments.ps_5_0.hlsl
- No-RTV fragment path writing UAV (`RWStructuredBuffer`); checks PS execution and layer propagation without attachments.

## ps_render_a8.ps_5_0.ps_6_0.hlsl
- Fixed RGBA pattern for A8/format conversion validation (SM5/SM6 compile paths).

## ps_renderpass.ps_5_0.hlsl
- Packed input -> depth + 3 RTs + coverage outputs; dense renderpass attachment mapping test.

## ps_rt_mismatch.ps_5_0.hlsl
- Dual-RT green output for RTV mismatch/negative-path behavior checks.

## ps_unbound_rtv.ps_5_0.hlsl
- Writes RT0 and RT1 (scalar second output); validates unbound/sparse RTV handling.

## ps_unknown_rtv.ps_5_0.hlsl
- Writes only RT1/RT2 (skips RT0); tests non-contiguous target routing.

## rt_mask_0.ps_5_0.hlsl
- Autogen mask `0`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_0_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_1.ps_5_0.hlsl
- Autogen mask `1`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_1_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_10.ps_5_0.hlsl
- Autogen mask `10`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_10_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_100.ps_5_0.hlsl
- Autogen mask `100`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_100_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_101.ps_5_0.hlsl
- Autogen mask `101`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_101_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_102.ps_5_0.hlsl
- Autogen mask `102`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_102_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_103.ps_5_0.hlsl
- Autogen mask `103`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_103_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_104.ps_5_0.hlsl
- Autogen mask `104`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_104_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_105.ps_5_0.hlsl
- Autogen mask `105`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_105_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_106.ps_5_0.hlsl
- Autogen mask `106`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_106_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_107.ps_5_0.hlsl
- Autogen mask `107`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_107_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_108.ps_5_0.hlsl
- Autogen mask `108`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_108_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_109.ps_5_0.hlsl
- Autogen mask `109`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_109_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_11.ps_5_0.hlsl
- Autogen mask `11`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_11_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_110.ps_5_0.hlsl
- Autogen mask `110`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_110_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_111.ps_5_0.hlsl
- Autogen mask `111`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_111_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_112.ps_5_0.hlsl
- Autogen mask `112`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_112_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_113.ps_5_0.hlsl
- Autogen mask `113`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_113_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_114.ps_5_0.hlsl
- Autogen mask `114`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_114_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_115.ps_5_0.hlsl
- Autogen mask `115`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_115_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_116.ps_5_0.hlsl
- Autogen mask `116`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_116_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_117.ps_5_0.hlsl
- Autogen mask `117`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_117_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_118.ps_5_0.hlsl
- Autogen mask `118`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_118_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_119.ps_5_0.hlsl
- Autogen mask `119`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_119_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_12.ps_5_0.hlsl
- Autogen mask `12`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_12_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_120.ps_5_0.hlsl
- Autogen mask `120`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_120_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_121.ps_5_0.hlsl
- Autogen mask `121`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_121_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_122.ps_5_0.hlsl
- Autogen mask `122`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_122_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_123.ps_5_0.hlsl
- Autogen mask `123`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_123_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_124.ps_5_0.hlsl
- Autogen mask `124`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_124_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_125.ps_5_0.hlsl
- Autogen mask `125`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_125_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_126.ps_5_0.hlsl
- Autogen mask `126`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_126_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_127.ps_5_0.hlsl
- Autogen mask `127`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_127_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_128.ps_5_0.hlsl
- Autogen mask `128`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_128_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_129.ps_5_0.hlsl
- Autogen mask `129`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_129_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_13.ps_5_0.hlsl
- Autogen mask `13`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_13_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_130.ps_5_0.hlsl
- Autogen mask `130`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_130_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_131.ps_5_0.hlsl
- Autogen mask `131`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_131_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_132.ps_5_0.hlsl
- Autogen mask `132`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_132_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_133.ps_5_0.hlsl
- Autogen mask `133`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_133_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_134.ps_5_0.hlsl
- Autogen mask `134`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_134_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_135.ps_5_0.hlsl
- Autogen mask `135`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_135_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_136.ps_5_0.hlsl
- Autogen mask `136`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_136_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_137.ps_5_0.hlsl
- Autogen mask `137`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_137_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_138.ps_5_0.hlsl
- Autogen mask `138`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_138_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_139.ps_5_0.hlsl
- Autogen mask `139`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_139_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_14.ps_5_0.hlsl
- Autogen mask `14`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_14_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_140.ps_5_0.hlsl
- Autogen mask `140`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_140_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_141.ps_5_0.hlsl
- Autogen mask `141`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_141_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_142.ps_5_0.hlsl
- Autogen mask `142`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_142_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_143.ps_5_0.hlsl
- Autogen mask `143`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_143_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_144.ps_5_0.hlsl
- Autogen mask `144`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_144_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_145.ps_5_0.hlsl
- Autogen mask `145`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_145_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_146.ps_5_0.hlsl
- Autogen mask `146`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_146_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_147.ps_5_0.hlsl
- Autogen mask `147`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_147_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_148.ps_5_0.hlsl
- Autogen mask `148`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_148_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_149.ps_5_0.hlsl
- Autogen mask `149`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_149_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_15.ps_5_0.hlsl
- Autogen mask `15`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_15_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_150.ps_5_0.hlsl
- Autogen mask `150`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_150_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_151.ps_5_0.hlsl
- Autogen mask `151`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_151_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_152.ps_5_0.hlsl
- Autogen mask `152`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_152_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_153.ps_5_0.hlsl
- Autogen mask `153`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_153_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_154.ps_5_0.hlsl
- Autogen mask `154`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_154_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_155.ps_5_0.hlsl
- Autogen mask `155`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_155_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_156.ps_5_0.hlsl
- Autogen mask `156`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_156_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_157.ps_5_0.hlsl
- Autogen mask `157`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_157_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_158.ps_5_0.hlsl
- Autogen mask `158`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_158_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_159.ps_5_0.hlsl
- Autogen mask `159`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_159_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_16.ps_5_0.hlsl
- Autogen mask `16`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_16_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_160.ps_5_0.hlsl
- Autogen mask `160`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_160_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_161.ps_5_0.hlsl
- Autogen mask `161`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_161_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_162.ps_5_0.hlsl
- Autogen mask `162`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_162_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_163.ps_5_0.hlsl
- Autogen mask `163`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_163_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_164.ps_5_0.hlsl
- Autogen mask `164`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_164_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_165.ps_5_0.hlsl
- Autogen mask `165`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_165_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_166.ps_5_0.hlsl
- Autogen mask `166`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_166_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_167.ps_5_0.hlsl
- Autogen mask `167`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_167_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_168.ps_5_0.hlsl
- Autogen mask `168`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_168_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_169.ps_5_0.hlsl
- Autogen mask `169`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_169_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_17.ps_5_0.hlsl
- Autogen mask `17`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_17_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_170.ps_5_0.hlsl
- Autogen mask `170`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_170_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_171.ps_5_0.hlsl
- Autogen mask `171`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_171_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_172.ps_5_0.hlsl
- Autogen mask `172`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_172_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_173.ps_5_0.hlsl
- Autogen mask `173`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_173_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_174.ps_5_0.hlsl
- Autogen mask `174`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_174_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_175.ps_5_0.hlsl
- Autogen mask `175`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_175_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_176.ps_5_0.hlsl
- Autogen mask `176`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_176_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_177.ps_5_0.hlsl
- Autogen mask `177`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_177_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_178.ps_5_0.hlsl
- Autogen mask `178`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_178_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_179.ps_5_0.hlsl
- Autogen mask `179`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_179_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_18.ps_5_0.hlsl
- Autogen mask `18`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_18_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_180.ps_5_0.hlsl
- Autogen mask `180`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_180_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_181.ps_5_0.hlsl
- Autogen mask `181`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_181_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_182.ps_5_0.hlsl
- Autogen mask `182`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_182_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_183.ps_5_0.hlsl
- Autogen mask `183`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_183_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_184.ps_5_0.hlsl
- Autogen mask `184`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_184_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_185.ps_5_0.hlsl
- Autogen mask `185`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_185_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_186.ps_5_0.hlsl
- Autogen mask `186`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_186_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_187.ps_5_0.hlsl
- Autogen mask `187`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_187_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_188.ps_5_0.hlsl
- Autogen mask `188`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_188_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_189.ps_5_0.hlsl
- Autogen mask `189`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_189_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_19.ps_5_0.hlsl
- Autogen mask `19`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_19_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_190.ps_5_0.hlsl
- Autogen mask `190`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_190_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_191.ps_5_0.hlsl
- Autogen mask `191`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_191_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_192.ps_5_0.hlsl
- Autogen mask `192`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_192_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_193.ps_5_0.hlsl
- Autogen mask `193`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_193_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_194.ps_5_0.hlsl
- Autogen mask `194`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_194_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_195.ps_5_0.hlsl
- Autogen mask `195`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_195_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_196.ps_5_0.hlsl
- Autogen mask `196`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_196_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_197.ps_5_0.hlsl
- Autogen mask `197`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_197_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_198.ps_5_0.hlsl
- Autogen mask `198`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_198_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_199.ps_5_0.hlsl
- Autogen mask `199`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_199_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_2.ps_5_0.hlsl
- Autogen mask `2`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_2_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_20.ps_5_0.hlsl
- Autogen mask `20`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_20_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_200.ps_5_0.hlsl
- Autogen mask `200`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_200_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_201.ps_5_0.hlsl
- Autogen mask `201`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_201_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_202.ps_5_0.hlsl
- Autogen mask `202`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_202_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_203.ps_5_0.hlsl
- Autogen mask `203`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_203_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_204.ps_5_0.hlsl
- Autogen mask `204`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_204_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_205.ps_5_0.hlsl
- Autogen mask `205`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_205_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_206.ps_5_0.hlsl
- Autogen mask `206`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_206_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_207.ps_5_0.hlsl
- Autogen mask `207`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_207_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_208.ps_5_0.hlsl
- Autogen mask `208`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_208_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_209.ps_5_0.hlsl
- Autogen mask `209`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_209_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_21.ps_5_0.hlsl
- Autogen mask `21`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_21_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_210.ps_5_0.hlsl
- Autogen mask `210`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_210_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_211.ps_5_0.hlsl
- Autogen mask `211`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_211_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_212.ps_5_0.hlsl
- Autogen mask `212`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_212_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_213.ps_5_0.hlsl
- Autogen mask `213`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_213_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_214.ps_5_0.hlsl
- Autogen mask `214`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_214_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_215.ps_5_0.hlsl
- Autogen mask `215`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_215_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_216.ps_5_0.hlsl
- Autogen mask `216`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_216_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_217.ps_5_0.hlsl
- Autogen mask `217`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_217_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_218.ps_5_0.hlsl
- Autogen mask `218`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_218_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_219.ps_5_0.hlsl
- Autogen mask `219`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_219_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_22.ps_5_0.hlsl
- Autogen mask `22`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_22_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_220.ps_5_0.hlsl
- Autogen mask `220`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_220_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_221.ps_5_0.hlsl
- Autogen mask `221`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_221_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_222.ps_5_0.hlsl
- Autogen mask `222`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_222_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_223.ps_5_0.hlsl
- Autogen mask `223`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_223_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_224.ps_5_0.hlsl
- Autogen mask `224`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_224_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_225.ps_5_0.hlsl
- Autogen mask `225`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_225_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_226.ps_5_0.hlsl
- Autogen mask `226`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_226_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_227.ps_5_0.hlsl
- Autogen mask `227`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_227_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_228.ps_5_0.hlsl
- Autogen mask `228`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_228_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_229.ps_5_0.hlsl
- Autogen mask `229`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_229_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_23.ps_5_0.hlsl
- Autogen mask `23`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_23_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_230.ps_5_0.hlsl
- Autogen mask `230`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_230_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_231.ps_5_0.hlsl
- Autogen mask `231`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_231_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_232.ps_5_0.hlsl
- Autogen mask `232`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_232_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_233.ps_5_0.hlsl
- Autogen mask `233`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_233_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_234.ps_5_0.hlsl
- Autogen mask `234`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_234_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_235.ps_5_0.hlsl
- Autogen mask `235`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_235_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_236.ps_5_0.hlsl
- Autogen mask `236`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_236_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_237.ps_5_0.hlsl
- Autogen mask `237`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_237_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_238.ps_5_0.hlsl
- Autogen mask `238`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_238_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_239.ps_5_0.hlsl
- Autogen mask `239`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_239_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_24.ps_5_0.hlsl
- Autogen mask `24`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_24_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_240.ps_5_0.hlsl
- Autogen mask `240`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_240_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_241.ps_5_0.hlsl
- Autogen mask `241`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_241_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_242.ps_5_0.hlsl
- Autogen mask `242`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_242_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_243.ps_5_0.hlsl
- Autogen mask `243`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_243_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_244.ps_5_0.hlsl
- Autogen mask `244`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_244_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_245.ps_5_0.hlsl
- Autogen mask `245`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_245_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_246.ps_5_0.hlsl
- Autogen mask `246`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_246_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_247.ps_5_0.hlsl
- Autogen mask `247`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_247_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_248.ps_5_0.hlsl
- Autogen mask `248`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_248_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_249.ps_5_0.hlsl
- Autogen mask `249`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_249_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_25.ps_5_0.hlsl
- Autogen mask `25`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_25_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_250.ps_5_0.hlsl
- Autogen mask `250`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_250_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_251.ps_5_0.hlsl
- Autogen mask `251`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_251_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_252.ps_5_0.hlsl
- Autogen mask `252`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_252_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_253.ps_5_0.hlsl
- Autogen mask `253`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_253_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_254.ps_5_0.hlsl
- Autogen mask `254`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_254_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_255.ps_5_0.hlsl
- Autogen mask `255`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_255_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_26.ps_5_0.hlsl
- Autogen mask `26`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_26_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_27.ps_5_0.hlsl
- Autogen mask `27`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_27_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_28.ps_5_0.hlsl
- Autogen mask `28`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_28_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_29.ps_5_0.hlsl
- Autogen mask `29`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_29_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_3.ps_5_0.hlsl
- Autogen mask `3`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_3_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_30.ps_5_0.hlsl
- Autogen mask `30`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_30_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_31.ps_5_0.hlsl
- Autogen mask `31`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_31_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_32.ps_5_0.hlsl
- Autogen mask `32`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_32_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_33.ps_5_0.hlsl
- Autogen mask `33`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_33_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_34.ps_5_0.hlsl
- Autogen mask `34`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_34_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_35.ps_5_0.hlsl
- Autogen mask `35`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_35_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_36.ps_5_0.hlsl
- Autogen mask `36`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_36_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_37.ps_5_0.hlsl
- Autogen mask `37`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_37_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_38.ps_5_0.hlsl
- Autogen mask `38`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_38_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_39.ps_5_0.hlsl
- Autogen mask `39`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_39_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_4.ps_5_0.hlsl
- Autogen mask `4`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_4_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_40.ps_5_0.hlsl
- Autogen mask `40`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_40_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_41.ps_5_0.hlsl
- Autogen mask `41`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_41_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_42.ps_5_0.hlsl
- Autogen mask `42`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_42_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_43.ps_5_0.hlsl
- Autogen mask `43`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_43_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_44.ps_5_0.hlsl
- Autogen mask `44`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_44_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_45.ps_5_0.hlsl
- Autogen mask `45`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_45_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_46.ps_5_0.hlsl
- Autogen mask `46`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_46_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_47.ps_5_0.hlsl
- Autogen mask `47`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_47_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_48.ps_5_0.hlsl
- Autogen mask `48`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_48_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_49.ps_5_0.hlsl
- Autogen mask `49`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_49_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_5.ps_5_0.hlsl
- Autogen mask `5`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_5_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_50.ps_5_0.hlsl
- Autogen mask `50`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_50_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_51.ps_5_0.hlsl
- Autogen mask `51`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_51_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_52.ps_5_0.hlsl
- Autogen mask `52`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_52_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_53.ps_5_0.hlsl
- Autogen mask `53`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_53_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_54.ps_5_0.hlsl
- Autogen mask `54`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_54_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_55.ps_5_0.hlsl
- Autogen mask `55`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_55_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_56.ps_5_0.hlsl
- Autogen mask `56`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_56_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_57.ps_5_0.hlsl
- Autogen mask `57`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_57_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_58.ps_5_0.hlsl
- Autogen mask `58`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_58_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_59.ps_5_0.hlsl
- Autogen mask `59`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_59_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_6.ps_5_0.hlsl
- Autogen mask `6`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_6_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_60.ps_5_0.hlsl
- Autogen mask `60`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_60_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_61.ps_5_0.hlsl
- Autogen mask `61`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_61_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_62.ps_5_0.hlsl
- Autogen mask `62`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_62_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_63.ps_5_0.hlsl
- Autogen mask `63`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_63_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_64.ps_5_0.hlsl
- Autogen mask `64`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_64_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_65.ps_5_0.hlsl
- Autogen mask `65`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_65_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_66.ps_5_0.hlsl
- Autogen mask `66`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_66_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_67.ps_5_0.hlsl
- Autogen mask `67`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_67_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_68.ps_5_0.hlsl
- Autogen mask `68`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_68_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_69.ps_5_0.hlsl
- Autogen mask `69`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_69_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_7.ps_5_0.hlsl
- Autogen mask `7`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_7_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_70.ps_5_0.hlsl
- Autogen mask `70`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_70_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_71.ps_5_0.hlsl
- Autogen mask `71`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_71_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_72.ps_5_0.hlsl
- Autogen mask `72`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_72_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_73.ps_5_0.hlsl
- Autogen mask `73`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_73_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_74.ps_5_0.hlsl
- Autogen mask `74`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_74_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_75.ps_5_0.hlsl
- Autogen mask `75`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_75_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_76.ps_5_0.hlsl
- Autogen mask `76`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_76_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_77.ps_5_0.hlsl
- Autogen mask `77`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_77_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_78.ps_5_0.hlsl
- Autogen mask `78`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_78_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_79.ps_5_0.hlsl
- Autogen mask `79`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_79_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_8.ps_5_0.hlsl
- Autogen mask `8`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_8_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_80.ps_5_0.hlsl
- Autogen mask `80`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_80_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_81.ps_5_0.hlsl
- Autogen mask `81`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_81_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_82.ps_5_0.hlsl
- Autogen mask `82`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_82_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_83.ps_5_0.hlsl
- Autogen mask `83`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_83_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_84.ps_5_0.hlsl
- Autogen mask `84`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_84_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_85.ps_5_0.hlsl
- Autogen mask `85`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_85_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_86.ps_5_0.hlsl
- Autogen mask `86`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_86_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_87.ps_5_0.hlsl
- Autogen mask `87`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_87_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_88.ps_5_0.hlsl
- Autogen mask `88`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_88_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_89.ps_5_0.hlsl
- Autogen mask `89`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_89_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_9.ps_5_0.hlsl
- Autogen mask `9`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_9_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_90.ps_5_0.hlsl
- Autogen mask `90`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_90_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_91.ps_5_0.hlsl
- Autogen mask `91`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_91_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_92.ps_5_0.hlsl
- Autogen mask `92`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_92_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_93.ps_5_0.hlsl
- Autogen mask `93`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_93_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_94.ps_5_0.hlsl
- Autogen mask `94`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_94_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_95.ps_5_0.hlsl
- Autogen mask `95`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_95_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_96.ps_5_0.hlsl
- Autogen mask `96`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_96_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_97.ps_5_0.hlsl
- Autogen mask `97`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_97_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_98.ps_5_0.hlsl
- Autogen mask `98`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_98_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## rt_mask_99.ps_5_0.hlsl
- Autogen mask `99`: `Data(b0)` exports selected `SV_TargetN`; dependency `generate_rt_mask.py`/`rt_mask_99_dxbc`; integration: exhaustive routing matrix; risk: regenerate-only.

## srgb_unorm_mismatch_ps.ps_5_0.hlsl
- Reference sRGB decode from screen position; used to detect sRGB-vs-UNORM interpretation mismatches.

## srgb_unorm_mismatch_vs.vs_5_0.hlsl
- Fullscreen triangle generator via `SV_VertexID`; companion VS for mismatch PS.

## vs_flat_color.vs_5_0.hlsl
- Procedural clip-space positions from vertex ID bits; supports bufferless fullscreen-style tests.

## vs_gradient.vs_5_0.hlsl
- Outputs clip position and normalized coords (`pos*0.5+0.5`) for gradient interpolation tests.

## vs_no_attachments.vs_5_0.hlsl
- Instanced fullscreen triangle with `SV_RenderTargetArrayIndex`; feeds no-attachment UAV path.

