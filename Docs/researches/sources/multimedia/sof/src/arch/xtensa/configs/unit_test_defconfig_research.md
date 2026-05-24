# Research: sources/multimedia/sof/src/arch/xtensa/configs/unit_test_defconfig

Source group: `group-025724-50774ff1888c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/arch/xtensa/configs/acp_6_3_defconfig`
- **Purpose:** Platform defconfig for AMD ACP 6.3 SOF firmware build, tuned as a minimal feature image.
- **Important symbols/config:** `CONFIG_ACP_6_3=y`, `CONFIG_RIMAGE_SIGNING_SCHEMA="acp_6_3"`, single-core (`CONFIG_CORE_COUNT=1`), memory split (`LP=0`, `HP=10`), `CONFIG_AMD_BINARY_BUILD=y`; most DSP/audio components explicitly disabled.
- **Dependencies:** Depends on ACP 6.3 platform Kconfig and signing flow consuming `RIMAGE_SIGNING_SCHEMA`; disabled components rely on Kconfig defaults staying stable.
- **Integration role:** Baseline config for producing ACP 6.3 firmware artifact with constrained footprint and limited runtime blocks.
- **Risks:** Duplicate `CONFIG_COMP_DCBLOCK=n`; `#CONFIG_COMP_MUX=n` is commented out (not an active assignment), so behavior may drift if defaults change.
- **Study notes:** Compare against `acp_7_0` and `rembrandt` to understand AMD generation-specific memory/probe/signing differences.

### `sources/multimedia/sof/src/arch/xtensa/configs/acp_7_0_defconfig`
- **Purpose:** AMD ACP 7.0 firmware baseline with similar “minimal components” policy.
- **Important symbols/config:** `CONFIG_ACP_7_0=y`, `CONFIG_RIMAGE_SIGNING_SCHEMA="acp_7_0"`, `CORE_COUNT=1`, `LP_MEMORY_BANKS=20`, `HP_MEMORY_BANKS=10`, `CONFIG_PROBE=n`, broad component disables.
- **Dependencies:** Requires ACP 7.0 platform support and schema-aware image signing.
- **Integration role:** Target-specific build profile for ACP 7.0 devices with reduced processing blocks enabled.
- **Risks:** Heavy reliance on explicit `=n` toggles means default changes in new Kconfig options may unintentionally expand image behavior unless mirrored here.
- **Study notes:** LP bank increase vs ACP 6.3 is a key architectural delta worth validating against linker/memory maps.

### `sources/multimedia/sof/src/arch/xtensa/configs/imx8_defconfig`
- **Purpose:** Minimal i.MX8 platform selector defconfig.
- **Important symbols/config:** `CONFIG_IMX8=y`, `CONFIG_HAVE_AGENT=n`, `CONFIG_FORMAT_CONVERT_HIFI3=n`, `CONFIG_KPB_FORCE_COPY_TYPE_NORMAL=n`.
- **Dependencies:** Leans on broader project defaults for almost everything beyond platform selection.
- **Integration role:** Lightweight board-family entry point that inherits common defaults elsewhere.
- **Risks:** Sparse config increases coupling to upstream default changes; behavior may shift without edits in this file.
- **Study notes:** Review shared i.MX base Kconfig/default fragments to understand real effective config.

### `sources/multimedia/sof/src/arch/xtensa/configs/imx8m_defconfig`
- **Purpose:** Minimal i.MX8M variant selector.
- **Important symbols/config:** `CONFIG_IMX8M=y` plus same three explicit disables as `imx8_defconfig`.
- **Dependencies:** Same default inheritance pattern as other i.MX minimal defconfigs.
- **Integration role:** Variant-specific switch with tiny override surface.
- **Risks:** Same default-drift risk due to very small explicit set.
- **Study notes:** Diff against `imx8`, `imx8ulp`, `imx8x` mainly by SoC symbol; likely intended to share behavior.

### `sources/multimedia/sof/src/arch/xtensa/configs/imx8ulp_defconfig`
- **Purpose:** Minimal i.MX8ULP platform selector.
- **Important symbols/config:** `CONFIG_IMX8ULP=y`, `HAVE_AGENT=n`, `FORMAT_CONVERT_HIFI3=n`, `KPB_FORCE_COPY_TYPE_NORMAL=n`.
- **Dependencies:** Depends on platform-specific Kconfig selects to pull in the rest.
- **Integration role:** Identifies ULP SoC target while inheriting common defaults.
- **Risks:** Low explicitness can hide regressions when common defaults evolve.
- **Study notes:** Confirm whether ULP requires additional memory/power flags not represented here.

### `sources/multimedia/sof/src/arch/xtensa/configs/imx8x_defconfig`
- **Purpose:** Minimal i.MX8X selector defconfig.
- **Important symbols/config:** `CONFIG_IMX8X=y` with same explicit disables as other i.MX8 variants.
- **Dependencies:** Strong dependency on shared defaults and platform Kconfig selects.
- **Integration role:** SoC routing point for build system.
- **Risks:** Same as sibling i.MX files: implicit behavior from inherited defaults.
- **Study notes:** Candidate for consolidation pattern documentation since these four files are structurally identical except SoC symbol.

### `sources/multimedia/sof/src/arch/xtensa/configs/mt8186_defconfig`
- **Purpose:** MediaTek MT8186 defconfig with a selective component set.
- **Important symbols/config:** `CONFIG_MT8186=y`, `CORE_COUNT=1`, `CONFIG_XT_VIRTUAL_OPS=1`, `CONFIG_COMP_VOLUME=y`; many processing components disabled.
- **Dependencies:** Depends on Xtensa virtual ops path and MT8186 platform support.
- **Integration role:** Enables a minimal processing stack (notably volume) for MT8186 firmware.
- **Risks:** Feature exclusions may constrain topology compatibility if pipelines expect disabled components.
- **Study notes:** `XT_VIRTUAL_OPS` appears only on some MT targets; check why 8188/8196 omit it.

### `sources/multimedia/sof/src/arch/xtensa/configs/mt8188_defconfig`
- **Purpose:** MT8188 build profile with volume enabled and most others off.
- **Important symbols/config:** `CONFIG_MT8188=y`, `CORE_COUNT=1`, `COMP_VOLUME=y`, major DSP components `=n`.
- **Dependencies:** Platform support plus any defaults for scheduling/memory not set here.
- **Integration role:** Lean per-SoC firmware config similar to other MT defconfigs.
- **Risks:** Missing explicit debug/scheduling flags can create behavior variance across MT generations.
- **Study notes:** Compare with MT8186/8195 to confirm if lack of `XT_VIRTUAL_OPS` is intentional or legacy drift.

### `sources/multimedia/sof/src/arch/xtensa/configs/mt8195_defconfig`
- **Purpose:** MT8195 profile, similar to MT8186.
- **Important symbols/config:** `CONFIG_MT8195=y`, `CORE_COUNT=1`, `CONFIG_XT_VIRTUAL_OPS=1`, `COMP_VOLUME=y`, many others disabled.
- **Dependencies:** Requires Xtensa virtual ops path and MT8195 SoC support.
- **Integration role:** Produces constrained firmware for MT8195 with predictable component surface.
- **Risks:** As with siblings, topology/component mismatch risk when disabled blocks are requested.
- **Study notes:** Pattern suggests a family template; useful to validate against generated `.config` to catch inherited additions.

### `sources/multimedia/sof/src/arch/xtensa/configs/mt8196_defconfig`
- **Purpose:** MT8196 profile with extra debug/scheduler tuning.
- **Important symbols/config:** `CONFIG_MT8196=y`, `CORE_COUNT=1`, `COMP_VOLUME=y`, many components `=n`, plus `CONFIG_DEBUG=y` and `CONFIG_SCHEDULE_LL_NO_RESCHEDULE_TASK=y`.
- **Dependencies:** Depends on low-latency scheduler option support and debug instrumentation paths.
- **Integration role:** Newer MT target profile that appears more diagnostics-oriented than older MT files.
- **Risks:** `DEBUG=y` may impact performance/size; scheduler no-reschedule behavior can affect latency/fairness assumptions.
- **Study notes:** Verify whether this is a development config or production baseline; difference is material.

### `sources/multimedia/sof/src/arch/xtensa/configs/mt8365_defconfig`
- **Purpose:** MT8365 profile following the MT minimal-volume pattern.
- **Important symbols/config:** `CONFIG_MT8365=y`, `CORE_COUNT=1`, `CONFIG_XT_VIRTUAL_OPS=1`, `COMP_VOLUME=y`, other components disabled.
- **Dependencies:** Xtensa virtual ops and MT8365 platform support.
- **Integration role:** Defines constrained component footprint for MT8365 firmware images.
- **Risks:** Similar component-availability limitations as other MT defconfigs.
- **Study notes:** Good candidate for refactor into shared fragment if build system supports Kconfig includes/fragments.

### `sources/multimedia/sof/src/arch/xtensa/configs/rembrandt_defconfig`
- **Purpose:** AMD Rembrandt platform defconfig with probe support enabled.
- **Important symbols/config:** `CONFIG_REMBRANDT=y`, signing schema `rmb`, `TRACE_CHANNEL=7`, `CORE_COUNT=1`, `LP=0/HP=10`, numerous component disables, `CONFIG_PROBE=y`, `CONFIG_PROBE_POINTS_MAX=16`.
- **Dependencies:** Rembrandt platform path, rimage schema `rmb`, probe infrastructure/tooling.
- **Integration role:** AMD-specific firmware baseline combining minimal audio components with debug probe capability.
- **Risks:** `##CONFIG_COMP_MUX=n` is double-commented and inactive; if default flips, effective config may change unexpectedly.
- **Study notes:** Contrasts with `acp_7_0` where probe is off; likely reflects different debugging/validation intent.

### `sources/multimedia/sof/src/arch/xtensa/configs/renoir_defconfig`
- **Purpose:** AMD Renoir minimal defconfig with probe enabled.
- **Important symbols/config:** `CONFIG_RENOIR=y`, `TRACE_CHANNEL=7`, `WRAP_ACTUAL_POSITION=y`, `AMD_BT=n`, single core, `LP=0/HP=10`, `CONFIG_PROBE=y`, max 16 points.
- **Dependencies:** Renoir platform path and probe framework.
- **Integration role:** Very lean SoC config, likely inheriting most defaults from common AMD settings.
- **Risks:** Sparse explicit component settings mean larger dependence on inherited defaults than Rembrandt/Vangogh.
- **Study notes:** Useful baseline to inspect generated full config for hidden defaults.

### `sources/multimedia/sof/src/arch/xtensa/configs/unit_test_defconfig`
- **Purpose:** Test-oriented defconfig rather than hardware deployment profile.
- **Important symbols/config:** `CONFIG_METEORLAKE=y`, `CONFIG_COMP_DRC=y`.
- **Dependencies:** Unit-test harness likely expects Meteor Lake platform context plus DRC component availability.
- **Integration role:** Minimal config to exercise specific component/test path (DRC) under a known platform symbol.
- **Risks:** Too narrow for broad regression coverage; may miss interactions with other common components.
- **Study notes:** Confirm in CI how this defconfig is used (single test target vs shared baseline).

### `sources/multimedia/sof/src/arch/xtensa/configs/vangogh_defconfig`
- **Purpose:** AMD Van Gogh defconfig with tracing and probe enabled.
- **Important symbols/config:** `CONFIG_VANGOGH=y`, signing schema `"vangogh"`, `CORE_COUNT=1`, memory `LP=0/HP=20`, many components disabled, trace stack enabled (`TRACE`, `TRACEE`, `TRACEV`), `PROBE=y`, `PROBE_POINTS_MAX=16`.
- **Dependencies:** Van Gogh platform support, rimage signing schema, runtime trace/probe infrastructure.
- **Integration role:** AMD target profile emphasizing observability (trace + probe) while keeping DSP feature set limited.
- **Risks:** Observability features may increase overhead/firmware size; explicit `=n` list still vulnerable to unpinned new defaults.
- **Study notes:** HP memory banks (20) differ from Renoir/Rembrandt (10), worth validating against platform memory map and trace buffer sizing.

