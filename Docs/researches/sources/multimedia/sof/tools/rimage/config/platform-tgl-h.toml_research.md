# Research: sources/multimedia/sof/tools/rimage/config/platform-tgl-h.toml

Source group: `group-026158-c18a58b0c71c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/rimage/config/acp_6_0.toml`
- Purpose/Integration: Minimal `rimage` ADSP layout for ACP 6.0 using simple write format.
- Key config: `version=[1,0]`, `adsp.name=acp_6_0`, IRAM `0x7F000000/0x40000`, DRAM `0xE0000000/0xE0000`, `host_offset=0`.
- Dependencies: Parsed by v1.0 config path (comment indicates simple writer).
- Risks: Any IRAM/DRAM size mismatch will break placement; no alias/cse metadata safety nets.
- Study notes: Baseline template reused by `rmb`; compare with ACP 6.3/7.0 for added SRAM support.

### `sources/multimedia/sof/tools/rimage/config/acp_6_3.toml`
- Purpose/Integration: ACP 6.3 memory map with explicit SRAM zone.
- Key config: IRAM `0x7F000000/0x60000`, DRAM `0xE0000000/0x20000`, SRAM `0x60006000/0x27A000`.
- Dependencies: v1.0 simple layout parser.
- Risks: Three-zone map increases overlap risk if linker/platform definitions drift.
- Study notes: Diff vs ACP 7.0 is mainly SRAM base/size adjustment.

### `sources/multimedia/sof/tools/rimage/config/acp_7_0.toml`
- Purpose/Integration: ACP 7.0 map, same structure as ACP 6.3.
- Key config: IRAM `0x60000`, DRAM `0x20000`, SRAM `0x6000C000/0x274000`.
- Dependencies: v1.0 simple config parser.
- Risks: Small SRAM delta from ACP 6.3 is easy to regress in copy edits.
- Study notes: Validate against ACP 6.3 when triaging platform-specific memory faults.

### `sources/multimedia/sof/tools/rimage/config/apl.toml`
- Purpose/Integration: Intel APL signed image packaging layout (not just raw memory map).
- Key config: `version=[1,8]`, `image_size=0x0A0000`, alias mask, ROM+SRAM zones, cached/uncached aliases, CSE entries (`ADSP.man`, `cavs0015.met`, payload), `fw_desc.header.load_offset=0x2000`.
- Dependencies: CSE/CSS/signed package sections, module naming conventions (`cavs0015.met`).
- Risks: Offsets/lengths in `cse.entry` and `base_offset` must stay consistent or boot/auth load fails.
- Study notes: Earlier Intel CAVS generation; compare to CNL/ICL for IMR and different load offsets.

### `sources/multimedia/sof/tools/rimage/config/bdw.toml`
- Purpose/Integration: Broadwell raw ADSP memory map.
- Key config: `version=[1,0]`, IRAM base `0`, size `0x50000`, `host_offset=0x000A0000`; DRAM `0x00400000/0xA0000`.
- Dependencies: v1.0 simple writer path.
- Risks: Non-zero host offset on IRAM is a relocation-sensitive knob.
- Study notes: Similar style to HSW but different sizes/offsets.

### `sources/multimedia/sof/tools/rimage/config/bsw.toml`
- Purpose/Integration: Baytrail/BSW simple memory layout.
- Key config: IRAM `0xFF2C0000/0x14000` host `0x0C0000`; DRAM `0xFF300000/0x28000` host `0x100000`.
- Dependencies: v1.0 parser.
- Risks: Tight memory sizes make section growth fragile.
- Study notes: Identical to `byt.toml` and `cht.toml`.

### `sources/multimedia/sof/tools/rimage/config/byt.toml`
- Purpose/Integration: BYT layout, same map as BSW/CHT.
- Key config: Same IRAM/DRAM bases, sizes, host offsets as BSW.
- Dependencies: v1.0 parser.
- Risks: Duplicate files can drift unintentionally.
- Study notes: Keep synchronized with `bsw.toml` and `cht.toml`.

### `sources/multimedia/sof/tools/rimage/config/cht.toml`
- Purpose/Integration: Cherrytrail layout, same compact map as BSW/BYT.
- Key config: Same IRAM/DRAM definitions and host offsets.
- Dependencies: v1.0 parser.
- Risks: Copy-maintenance risk across three near-identical files.
- Study notes: Candidate for generated/shared config in future cleanup.

### `sources/multimedia/sof/tools/rimage/config/cnl.toml`
- Purpose/Integration: Intel CNL signed firmware layout with IMR and manifest packaging.
- Key config: `version=[1,8]`, `image_size=0x300000`, ROM+IMR+SRAM, alias pair, CSE entries, signed module `cavs0015.met`, `load_offset=0x30000`.
- Dependencies: CSE/CSS packaging and ADSP header composition flow.
- Risks: `image_size`/bank math and CSE offsets are boot-critical.
- Study notes: Functionally same structure as `icl.toml`.

### `sources/multimedia/sof/tools/rimage/config/hsw.toml`
- Purpose/Integration: Haswell raw map.
- Key config: IRAM `base 0`, `size 0x60000`, `host_offset 0x80000`; DRAM `0x00400000/0x80000`.
- Dependencies: v1.0 writer path.
- Risks: Relies on correct host offset translation.
- Study notes: Simple predecessor-style config (no signed package sections).

### `sources/multimedia/sof/tools/rimage/config/icl.toml`
- Purpose/Integration: Intel ICL signed firmware config, effectively CNL pattern.
- Key config: Same as CNL (`version 1.8`, ROM/IMR/SRAM, `cavs0015.met`, `load_offset=0x30000`).
- Dependencies: Same CSE/CSS/signed packaging flow as CNL.
- Risks: High coupling with manifest entry offsets.
- Study notes: Keep in lockstep with CNL unless platform-specific divergence is intended.

### `sources/multimedia/sof/tools/rimage/config/imx8.toml`
- Purpose/Integration: NXP i.MX8 map with tiny IRAM/DRAM bootstrap regions plus large SRAM.
- Key config: IRAM `0x596F8000/0x800`, DRAM `0x596E8000/0x8000`, SRAM `0x92400000/0x800000`.
- Dependencies: v1.0 parser; no signing metadata in file.
- Risks: Very small IRAM budget likely sensitive to code growth.
- Study notes: Base pattern reused in `imx8x` with near-identical values.

### `sources/multimedia/sof/tools/rimage/config/imx8m.toml`
- Purpose/Integration: i.MX8M variant map.
- Key config: IRAM `0x3b6F8000/0x800`, DRAM `0x3B6E8000/0x8000`, SRAM `0x92400000/0x800000`.
- Dependencies: v1.0 parser.
- Risks: Mixed-case hex literals are harmless but can hide accidental diffs.
- Study notes: Same structure as `imx8`, different IRAM/DRAM base range.

### `sources/multimedia/sof/tools/rimage/config/imx8m_cm7.toml`
- Purpose/Integration: CM7-targeted i.MX8M layout (no DRAM zone declared).
- Key config: IRAM `0x0/0x2000`, SRAM `0x80000000/0x100000`.
- Dependencies: v1.0 parser.
- Risks: Extremely small IRAM region; no `host_offset` translation beyond zero.
- Study notes: Distinct execution model versus DSP-centric i.MX8 configs.

### `sources/multimedia/sof/tools/rimage/config/imx8ulp.toml`
- Purpose/Integration: i.MX8ULP map with explicit DRAM host offset.
- Key config: IRAM `0x21170000/0x10000`, DRAM `0x21180000/0x10000` host `0x10000`, SRAM `0x1a000000/0x800000`.
- Dependencies: v1.0 parser.
- Risks: Non-zero DRAM host offset needs exact loader agreement.
- Study notes: Larger IRAM/DRAM than other i.MX8 variants.

### `sources/multimedia/sof/tools/rimage/config/imx8x.toml`
- Purpose/Integration: i.MX8X map, essentially i.MX8 layout.
- Key config: IRAM `0x596F8000/0x800`, DRAM `0x596e8000/0x8000`, SRAM `0x92400000/0x800000`.
- Dependencies: v1.0 parser.
- Risks: Case-only hex differences can cause noisy reviews.
- Study notes: Treat as sibling of `imx8.toml` for regression comparison.

### `sources/multimedia/sof/tools/rimage/config/imx95.toml`
- Purpose/Integration: Minimal i.MX95 config declaring only SRAM.
- Key config: SRAM `0x80000000/0x100000`; no IRAM/DRAM zones shown.
- Dependencies: v1.0 parser.
- Risks: Sparse config implies external defaults/assumptions; integration path must confirm them.
- Study notes: Outlier among i.MX configs; prioritize checking builder logic for single-zone platforms.

### `sources/multimedia/sof/tools/rimage/config/jsl.toml`
- Purpose/Integration: JSL-target config using Intel signed-image structure.
- Key config: `version=[1,8]`, `image_size=0x110000`, ROM/IMR/SRAM, CSE+signed package, `load_offset=0x30000`.
- Dependencies: Same CSE/CSS flow as CNL/ICL.
- Risks: `adsp.name="icl"` inside `jsl.toml` is notable and could be intentional aliasing or a maintenance hazard.
- Study notes: Validate whether `icl` naming is required by tooling or an inherited copy artifact.

### `sources/multimedia/sof/tools/rimage/config/kbl.toml`
- Purpose/Integration: Intel KBL config with v1.5 descriptor and hardware buffer fields.
- Key config: `image_size=0x200000`, ROM+SRAM, aliases, `fw_desc.header.load_offset=0`, `hw_buf_base_addr=0xBE500000`, `hw_buf_length=0x4A000`.
- Dependencies: v1.5 ADSP header semantics; no explicit CSE/signed_pkg sections.
- Risks: HW buffer boundaries are platform-coupled and easy to mis-size.
- Study notes: Closely paired with `skl.toml`.

### `sources/multimedia/sof/tools/rimage/config/lnl.toml.h`
- Purpose/Integration: Preprocessed module manifest overlay for Lunar Lake, on top of `platform-lnl.toml`.
- Key config: Adds mandatory `BRNGUP`, optional `COLD`, mandatory `BASEFW`; many feature-gated `#include <...*.toml>` module manifests; `module.count=__COUNTER__`.
- Dependencies: C preprocessor macros (`CONFIG_*`, `LLEXT_FORCE_ALL_MODULAR`), UUID macros, included component TOMLs.
- Risks: Build-option changes alter module ordering/count; index stability matters for ABI/loader expectations.
- Study notes: Core “module catalog” file; compare with `mtl.toml.h`, `ptl.toml.h`, `wcl.toml.h` for feature deltas.

### `sources/multimedia/sof/tools/rimage/config/mt8186.toml`
- Purpose/Integration: MediaTek MT8186 simple memory map.
- Key config: IRAM `0x4e100000/0x00100000`, SRAM `0x60000000/0x00600000`.
- Dependencies: v1.0 simple parser.
- Risks: Two-zone-only layout depends on external defaults for other regions.
- Study notes: Larger IRAM than MT8188/MT8196.

### `sources/multimedia/sof/tools/rimage/config/mt8188.toml`
- Purpose/Integration: MT8188 simple map.
- Key config: IRAM `0x4e100000/0x00080000`, SRAM `0x60000000/0x00600000`.
- Dependencies: Comment explicitly references `parse_adsp_config_v1_0()`.
- Risks: IRAM reduction vs MT8186 can expose footprint regressions.
- Study notes: Good pairwise diff target with MT8186/MT8196.

### `sources/multimedia/sof/tools/rimage/config/mt8195.toml`
- Purpose/Integration: MT8195 simple map.
- Key config: IRAM `0x40000000/0x00040000`, SRAM `0x60000000/0x00600000`.
- Dependencies: v1.0 parser.
- Risks: Smallest IRAM among listed MT configs.
- Study notes: Different IRAM base than MT818x line.

### `sources/multimedia/sof/tools/rimage/config/mt8196.toml`
- Purpose/Integration: MT8196 simple map.
- Key config: IRAM `0x4e100000/0x00080000`, SRAM `0x90000000/0x00600000`.
- Dependencies: v1.0 parser.
- Risks: SRAM base move to `0x90000000` is easy to overlook in shared tooling.
- Study notes: Similar to MT8188 except SRAM base.

### `sources/multimedia/sof/tools/rimage/config/mt8365.toml`
- Purpose/Integration: MT8365 simple map.
- Key config: IRAM `0x40020000/0x00040000`, SRAM `0x60000000/0x00600000`.
- Dependencies: v1.0 parser.
- Risks: Non-round IRAM base (`0x40020000`) may imply reserved gap handling.
- Study notes: Another low-IRAM MT profile.

### `sources/multimedia/sof/tools/rimage/config/mtl.toml.h`
- Purpose/Integration: Meteor Lake module manifest overlay on `platform-mtl.toml`.
- Key config: `BRNGUP` + optional `COLD` + `BASEFW`, broad feature-gated module includes (adds items like Dolby DAX, Google CTC, DTS, Waves, TensorFlow), `module.count=__COUNTER__`.
- Dependencies: Same macro/preprocessor pipeline as other `*.toml.h` manifests.
- Risks: Rich feature surface raises configuration-combination test matrix.
- Study notes: Superset-style manifest versus LNL/PTL/WCL in this group.

### `sources/multimedia/sof/tools/rimage/config/nvl.toml.h`
- Purpose/Integration: NVL module manifest overlay using `platform-nvl.toml`.
- Key config: Similar gating pattern; `BRNGUP` and `BASEFW` UUIDs are hardcoded literal strings (not macro names), optional `COLD`, dynamic count via `__COUNTER__`.
- Dependencies: Preprocessor macros and included module TOMLs.
- Risks: Literal UUIDs increase manual typo risk and may diverge from registry macros.
- Study notes: Compare module list with LNL/MTL; it omits some newer optional adapters.

### `sources/multimedia/sof/tools/rimage/config/platform-lnl.toml`
- Purpose/Integration: Base platform package definition for LNL family.
- Key config: `version=[3,0]`, `image_size=0x2C0000` (128KB banks), ROM/IMR/SRAM, aliases (`0x40000000` uncached, `0xA0000000` cached), CSE entries (`ADSP.man`, `ADSP.met`, payload), `load_offset=0x40000`.
- Dependencies: Consumed by `lnl.toml.h` and platform selector logic.
- Risks: CSE offset/length fields are tightly boot-coupled.
- Study notes: Template reused almost verbatim by MTL/NVL/PTL with only `adsp.name` changed.

### `sources/multimedia/sof/tools/rimage/config/platform-mtl.toml`
- Purpose/Integration: Base MTL platform package definition.
- Key config: Same v3.0 structure and numeric layout as LNL; `adsp.name="mtl"`.
- Dependencies: Included by `mtl.toml.h`.
- Risks: High duplication with other `platform-*.toml` files can hide one-off drift.
- Study notes: Keep aligned with LNL/NVL/PTL unless silicon truly differs.

### `sources/multimedia/sof/tools/rimage/config/platform-nvl.toml`
- Purpose/Integration: Base NVL platform package definition.
- Key config: Same v3.0 template, `adsp.name="nvl"`.
- Dependencies: Included by `nvl.toml.h` and selector.
- Risks: Same duplication maintenance risk.
- Study notes: Pair-check with `platform-ptl.toml` and `platform-mtl.toml`.

### `sources/multimedia/sof/tools/rimage/config/platform-ptl.toml`
- Purpose/Integration: Base PTL platform package definition.
- Key config: Same v3.0 fields; `adsp.name="ptl"`.
- Dependencies: Included by `ptl.toml.h` and `wcl.toml.h`.
- Risks: Shared template means accidental partial edits are likely.
- Study notes: PTL acts as base for multiple manifest overlays in this set.

### `sources/multimedia/sof/tools/rimage/config/platform-tgl-h.toml`
- Purpose/Integration: Tiger Lake-H base package definition.
- Key config: `version=[2,5]`, `image_size=0x1F0000`, ROM+IMR+HP-SRAM+LP-SRAM (`LP-SRAM size=0x40`), aliases, CSE entries (`cavs0015.met`), `load_offset=0x30000`.
- Dependencies: Included by `tgl-h.toml.h`.
- Risks: Tiny LP-SRAM declaration is unusual and likely structural/descriptor-specific; avoid casual edits.
- Study notes: Compare with non-H `platform-tgl.toml` where image size differs.

### `sources/multimedia/sof/tools/rimage/config/platform-tgl.toml`
- Purpose/Integration: Base Tiger Lake package definition (non-H variant).
- Key config: Same as TGL-H except `image_size=0x2F0000`.
- Dependencies: Included by `tgl.toml.h`.
- Risks: Easy to miss size-only differences between H and non-H.
- Study notes: Use as reference when analyzing capacity-related firmware changes.

### `sources/multimedia/sof/tools/rimage/config/platform.toml`
- Purpose/Integration: Preprocessor dispatcher selecting one `platform-*.toml` by SoC config macro.
- Key config: `#if CONFIG_METEORLAKE` / `CONFIG_LUNARLAKE` / `CONFIG_SOC_ACE30` / `CONFIG_SOC_ACE40`.
- Dependencies: Build-time C preprocessor defines.
- Risks: Missing/incorrect macro definition yields wrong platform base.
- Study notes: Central selection hinge for newer v3.0 platform configs.

### `sources/multimedia/sof/tools/rimage/config/ptl.toml.h`
- Purpose/Integration: PTL module manifest overlay on `platform-ptl.toml`.
- Key config: `BRNGUP`, optional `COLD`, `BASEFW`, broad conditional module includes (including Dolby DAX, Google CTC, DTS), `module.count=__COUNTER__`.
- Dependencies: Macro-driven feature selection and included module descriptor files.
- Risks: Module set varies with build flags; integration testing must cover representative profiles.
- Study notes: Very close to LNL/MTL style, with a few feature-list differences.

### `sources/multimedia/sof/tools/rimage/config/rmb.toml`
- Purpose/Integration: RMB simple memory map.
- Key config: IRAM `0x7F000000/0x40000`, DRAM `0xE0000000/0xE0000`, all host offsets zero.
- Dependencies: v1.0 simple parser.
- Risks: Same as ACP 6.0; duplicated values may diverge over time.
- Study notes: Numerically matches `acp_6_0.toml` except `adsp.name`.

### `sources/multimedia/sof/tools/rimage/config/rn.toml`
- Purpose/Integration: RN simple map with different physical bases.
- Key config: IRAM `0x20000000/0x40000`, DRAM `0x21000000/0xE0000`.
- Dependencies: v1.0 parser.
- Risks: Similar sizes to ACP/RMB but different base window; accidental cross-platform reuse would fail.
- Study notes: Good example of same footprint, different address map.

### `sources/multimedia/sof/tools/rimage/config/skl.toml`
- Purpose/Integration: Skylake v1.5 config with hardware buffer metadata.
- Key config: `image_size=0x200000`, ROM+SRAM, aliases, `fw_desc.header` includes `hw_buf_base_addr`/`hw_buf_length`, `load_offset=0`.
- Dependencies: v1.5 header interpretation in rimage loader chain.
- Risks: Buffer metadata mismatch can break runtime mailbox/log mechanisms.
- Study notes: Nearly identical to KBL except `adsp.name`.

### `sources/multimedia/sof/tools/rimage/config/sue.toml`
- Purpose/Integration: SUE platform v1.5 config with boot-loader execution flag.
- Key config: `exec_boot_ldr=1`, `image_size=0x300000`, ROM/IMR/SRAM, aliases, `load_offset=0x2000`.
- Dependencies: Boot flow must honor `exec_boot_ldr`.
- Risks: Boot behavior diverges from other v1.5 files lacking this flag.
- Study notes: Hybrid style: richer than simple v1.0, but no explicit CSE/signed_pkg blocks here.

### `sources/multimedia/sof/tools/rimage/config/tgl-h.toml.h`
- Purpose/Integration: Module manifest overlay for TGL-H over `platform-tgl-h.toml`.
- Key config: `BRNGUP` + `BASEFW` entries (no `COLD` block here), narrower conditional include set vs newer LNL/MTL manifests.
- Dependencies: Preprocessor macros and component TOML includes.
- Risks: Module subset differences can cause feature expectations mismatch across Intel generations.
- Study notes: Legacy-leaning module matrix compared with PTL/MTL manifests.

### `sources/multimedia/sof/tools/rimage/config/tgl.toml.h`
- Purpose/Integration: Module manifest overlay for TGL over `platform-tgl.toml`.
- Key config: Same pattern as TGL-H (`BRNGUP`, `BASEFW`, feature-gated modules, `module.count=__COUNTER__`).
- Dependencies: Same include-based module catalog mechanism.
- Risks: Duplicated content with `tgl-h.toml.h` invites drift.
- Study notes: Primary distinction from TGL-H is inherited platform base (`image_size` etc.).

### `sources/multimedia/sof/tools/rimage/config/vangogh.toml`
- Purpose/Integration: Van Gogh simple two-zone map.
- Key config: IRAM `0x20000000/0x40000`, DRAM `0xE0000000/0x100000`.
- Dependencies: v1.0 parser.
- Risks: DRAM size larger than ACP/RMB/RN siblings; memory budgeting assumptions differ.
- Study notes: Similar address-family mix to RN/ACP with expanded DRAM.

### `sources/multimedia/sof/tools/rimage/config/wcl.toml.h`
- Purpose/Integration: WCL module manifest overlay reusing `platform-ptl.toml`.
- Key config: `BRNGUP`, optional `COLD`, `BASEFW`, conditional module include list close to PTL/LNL but with its own selected feature set, `module.count=__COUNTER__`.
- Dependencies: Preprocessor macros and included module descriptors.
- Risks: Reusing PTL platform base means WCL-specific needs must be captured in module layer; easy to miss if platform-level difference appears later.
- Study notes: Compare against `ptl.toml.h` to identify intentional feature removals/additions.

