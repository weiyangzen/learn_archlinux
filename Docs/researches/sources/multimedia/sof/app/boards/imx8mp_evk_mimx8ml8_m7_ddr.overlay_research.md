# Research: sources/multimedia/sof/app/boards/imx8mp_evk_mimx8ml8_m7_ddr.overlay

Source group: `group-025675-c79bfd7f8bef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/app/boards/acp_6_0_adsp.conf`
- **Purpose:** Minimal SOF board Kconfig for AMD Rembrandt ACP 6.0 ADSP.
- **Important symbols/config:** `CONFIG_REMBRANDT=y`, fixed cacheline (`DCACHE_LINE_SIZE=128`), `CONFIG_DYNAMIC_INTERRUPTS=y`, `CONFIG_DMA=y`, many audio components explicitly disabled (`CONFIG_COMP_* = n`), ASRC conversion matrix fully disabled.
- **Dependencies:** Relies on platform defaults and out-of-file driver selections (no explicit ACP native-driver enables here).
- **Integration role:** Acts as a lean baseline profile for this board variant.
- **Risks/study notes:** Very stripped feature set; enabling pipelines later may require re-enabling specific components and ASRC pairs.

### `sources/multimedia/sof/app/boards/acp_7_0_adsp.conf`
- **Purpose:** AMD ACP 7.0 board profile with explicit native Zephyr driver path.
- **Important symbols/config:** `CONFIG_ACP_7_0=y`, native drivers on, AMD ACP interrupt/DMA/DAI stack enabled (`INTC_AMD_ACP`, `DMA_AMD_ACP_*`, `DAI_AMD_SDW`), minimal logging mode, `CONFIG_COMP_VOLUME=y`, most other components disabled, `CONFIG_CORE_COUNT=1`.
- **Dependencies:** Depends on ACP 7.0 driver support and SoundWire path in Zephyr/SOF.
- **Integration role:** Single-core, low-feature runtime tuned for ACP7 with explicit hardware backends.
- **Risks/study notes:** Mixed logging knobs (`ZEPHYR_LOG=y` + minimal mode) and many disabled components can hide debug/perf issues during bring-up.

### `sources/multimedia/sof/app/boards/imx8mp_evk_mimx8ml8_adsp.conf`
- **Purpose:** i.MX8M Plus ADSP config for EVK.
- **Important symbols/config:** `CONFIG_IMX8M=y`, `CONFIG_DMA_NXP_SDMA=y`, `CONFIG_DAI_NXP_MICFIL=y`, shared interrupts enabled, trace off, fixed-rate clock control on.
- **Dependencies:** Requires SDMA, MICFIL, and native Zephyr driver support.
- **Integration role:** Enables core NXP audio DMA+capture path with small, focused feature set.
- **Risks/study notes:** No explicit SAI enable in this file; actual routing depends on DTS/overlay and app defaults.

### `sources/multimedia/sof/app/boards/imx8mp_evk_mimx8ml8_adsp.overlay`
- **Purpose:** Device-tree overlay for i.MX8MP ADSP board wiring.
- **Important symbols/config:** Adds `host_dma` (`nxp,sof-host-dma`, 32 channels), enables `sdma3`, configures/enables `sai3` FIFO/watermarks and sync mode, enables `micfil`.
- **Dependencies:** Expects base DTS labels `sdma3`, `sai3`, `micfil` to exist.
- **Integration role:** Supplies runtime hardware topology needed by SOF DMA and DAI drivers.
- **Risks/study notes:** FIFO/watermark values are latency/underrun sensitive and should match stream burst sizes.

### `sources/multimedia/sof/app/boards/imx8mp_evk_mimx8ml8_m7_ddr.conf`
- **Purpose:** i.MX8MP Cortex-M7 DDR-targeted profile.
- **Important symbols/config:** `CONFIG_IMX8M_CM7=y`, cache/no-cache memory features on, dynamic+shared interrupts, SDMA+SAI enabled, host DMA alignment 32 bytes.
- **Dependencies:** Needs CM7 target support and DDR/memory mapping consistent with board DTS.
- **Integration role:** M7-focused config with explicit memory/cache behavior for DMA-safe operation.
- **Risks/study notes:** Memory alignment and no-cache regions are correctness-critical; mismatch can cause DMA corruption.

### `sources/multimedia/sof/app/boards/imx8mp_evk_mimx8ml8_m7_ddr.overlay`
- **Purpose:** M7 DDR overlay for i.MX8MP audio path.
- **Important symbols/config:** Adds `host_dma`, enables `sdma3`, configures `sai3` pinctrl + FIFO/watermarks + sync.
- **Dependencies:** Requires `sai3_default` pinctrl and base nodes.
- **Integration role:** Binds the M7 build to concrete SAI3/SDMA hardware setup.
- **Risks/study notes:** Different FIFO depth/watermark than ADSP overlay; behavior parity between variants must be validated.

### `sources/multimedia/sof/app/boards/imx8qm_mek_mimx8qm6_adsp.conf`
- **Purpose:** i.MX8QM ADSP baseline config.
- **Important symbols/config:** `CONFIG_IMX8=y`, DMA enabled with eDMA half-major IRQ, shared interrupts, native drivers.
- **Dependencies:** Requires NXP eDMA implementation and matching DTS nodes.
- **Integration role:** Minimal platform enablement for QM-series SOF build.
- **Risks/study notes:** Sparse config pushes most behavior to DTS/app defaults; easier to drift unnoticed.

### `sources/multimedia/sof/app/boards/imx8qm_mek_mimx8qm6_adsp.overlay`
- **Purpose:** i.MX8QM MEK overlay with host DMA and audio interfaces.
- **Important symbols/config:** Adds `host_dma`; disables `lpuart2` due to M4 conflict; enables/configures `sai1`, `esai0`, and `edma0`; contains ESAI clock workaround.
- **Dependencies:** Depends on coexistence constraints with M4 firmware and codec-specific workaround expectations.
- **Integration role:** Encodes key board-level arbitration and audio FIFO/clock behavior.
- **Risks/study notes:** Commented workaround and UART conflict are operational hazards; debug/boot setup must match notes.

### `sources/multimedia/sof/app/boards/imx8qxp_mek_mimx8qx6_adsp.conf`
- **Purpose:** i.MX8QXP ADSP baseline config.
- **Important symbols/config:** `CONFIG_IMX8X=y`, DMA + eDMA half-major IRQ, shared interrupts, native drivers.
- **Dependencies:** Same eDMA/driver stack assumptions as other i.MX8x boards.
- **Integration role:** Lightweight board selector with DMA interrupt behavior defined.
- **Risks/study notes:** Minimality means runtime correctness depends heavily on overlay tuning.

### `sources/multimedia/sof/app/boards/imx8qxp_mek_mimx8qx6_adsp.overlay`
- **Purpose:** i.MX8QXP audio/DMA board overlay.
- **Important symbols/config:** Adds `host_dma`; enables/configures `sai1`, `esai0` (including clock workaround), and `edma0`.
- **Dependencies:** Requires corresponding DTS labels and ESAI clock constants.
- **Integration role:** Provides practical transport setup for QXP board audio.
- **Risks/study notes:** ESAI watermark semantics differ from SAI (noted in comments); easy source of misconfiguration.

### `sources/multimedia/sof/app/boards/imx8ulp_evk_mimx8ud7_adsp.conf`
- **Purpose:** i.MX8ULP EVK ADSP board config.
- **Important symbols/config:** `CONFIG_IMX8ULP=y`, DMA with eDMA half-major IRQ, native drivers, explicit `CONFIG_SAI_FIFO_WORD_SIZE=2` marked TODO.
- **Dependencies:** Needs board/DAI mapping consistency; TODO indicates missing abstraction.
- **Integration role:** Enables core platform with a temporary SAI parameter pin.
- **Risks/study notes:** Hardcoded FIFO word size is a known technical debt and portability risk.

### `sources/multimedia/sof/app/boards/imx8ulp_evk_mimx8ud7_adsp.overlay`
- **Purpose:** i.MX8ULP EVK overlay including temporary multi-board workaround.
- **Important symbols/config:** Adds `host_dma`; enables `edma2`; configures `sai5`; also enables/configures `sai6` as workaround for EVK vs EVK9 BT path difference.
- **Dependencies:** Depends on both SAI instances existing in Zephyr DTS despite board mismatch.
- **Integration role:** Bridges current Zephyr board model limitations for SOF support coverage.
- **Risks/study notes:** Explicit TODO highlights architectural mismatch; board-specific behavior may be ambiguous at runtime.

### `sources/multimedia/sof/app/boards/imx93_evk_mimx9352_a55.conf`
- **Purpose:** i.MX93 A55-side SOF board config.
- **Important symbols/config:** 40-bit VA/PA, cacheline fixed to 64, dynamic interrupts, `CONFIG_IMX93_A55=y`, SAI errata flag, DMA + shared interrupts, native drivers.
- **Dependencies:** Requires ARM64 memory model and i.MX93 errata-aware SAI driver.
- **Integration role:** Sets CPU/MMU assumptions and enables DAI/DMA path for A55 inmate setup.
- **Risks/study notes:** Address-bit and cacheline choices are foundational; mismatch can break mapping/perf.

### `sources/multimedia/sof/app/boards/imx93_evk_mimx9352_a55.overlay`
- **Purpose:** i.MX93 A55 overlay for memory carveouts and device enablement.
- **Important symbols/config:** Replaces memory node with reserved inmate DRAM; adds multiple memory regions (`mu2_a`, inbox/outbox/stream, `host_ram` 1GB mapping); adds `host_dma`; enables/configures `sai3` and `edma4`.
- **Dependencies:** Coupled to bootargs (`mem=1248MB`) and SOF MMU region usage.
- **Integration role:** Critical bridge between host-shared memory, IPC buffers, and audio DMA operation.
- **Risks/study notes:** File itself flags “extremely bad” broad host RAM mapping; security/isolation and correctness risk until narrowed.

### `sources/multimedia/sof/app/boards/imx95_evk_mimx9596_m7_ddr.conf`
- **Purpose:** i.MX95 M7 DDR config baseline.
- **Important symbols/config:** `CONFIG_IMX95=y`, dynamic/shared interrupts, native drivers, SAI MCLK option, eDMA + alignment constraints (`EDMA_ALIGN=32`, `SOF_HOST_DMA_ALIGN=32`).
- **Dependencies:** Assumes aligned DMA buffers and i.MX95 driver support.
- **Integration role:** Defines stable DMA/interrupt baseline for M7 deployment.
- **Risks/study notes:** Alignment constraints must match allocator/buffer ownership paths.

### `sources/multimedia/sof/app/boards/imx95_evk_mimx9596_m7_ddr.overlay`
- **Purpose:** i.MX95 overlay refining timer and eDMA channel usage.
- **Important symbols/config:** Removes `zephyr,system-timer` from `chosen` (forces SysTick), adds `host_dma`; configures `sai3` with explicit `dmas` channels; rewrites `edma2` compatibility/registers/valid channels/interrupts and deletes inherited DMA properties.
- **Dependencies:** Strong dependence on exact eDMA IP layout and channel/IRQ sharing behavior.
- **Integration role:** Board-specific low-level DMA plumbing for reliable stream transfer.
- **Risks/study notes:** Aggressive property deletion/override can break when upstream DTS changes.

### `sources/multimedia/sof/app/boards/intel_adsp_ace15_mtpm.conf`
- **Purpose:** Feature-rich Meteor Lake (ACE1.5) SOF profile for IPC4 and modular libraries.
- **Important symbols/config:** `CONFIG_METEORLAKE=y`, signing schema `mtl`; many DSP modules enabled (`ARIA`, `DRC`, `MFCC`, `STFT`, etc.); telemetry/probe/watchdog; Intel module/llext/library auth/build; debug coredump; userspace scheduler/runtime stats; PM knobs and logging backend reductions.
- **Dependencies:** Depends on IPC4 stack, Intel ADSP drivers, module loader/auth flow, and library base address validity.
- **Integration role:** Near-production config balancing modularity, telemetry, and testability.
- **Risks/study notes:** Large surface area increases compatibility risk; library address and loadable-module auth are critical failure points.

### `sources/multimedia/sof/app/boards/intel_adsp_ace20_lnl.conf`
- **Purpose:** Lunar Lake ACE2.0 IPC4 modular SOF configuration.
- **Important symbols/config:** `CONFIG_LUNARLAKE=y`, `RIMAGE_SIGNING_SCHEMA="lnl"`; key modules (`ARIA`, optional `DRC=m`, `STFT`), telemetry/probe, Intel modules + auth + manager, llext/modules, IMR context save on.
- **Dependencies:** Requires correct IPC4/module runtime and LNL-specific power/clock assumptions.
- **Integration role:** Mid-to-high feature Intel profile with selective module loading.
- **Risks/study notes:** `DMA_INTEL_ADSP_GPDMA=n` indicates alternative DMA path expectations; validate driver coverage.

### `sources/multimedia/sof/app/boards/intel_adsp_ace30_ptl.conf`
- **Purpose:** Panther Lake ACE3.0 production-like config with userspace support.
- **Important symbols/config:** `CONFIG_PANTHERLAKE=y`, signing `ptl`; IPC4; telemetry/probe; loadable libraries default modular; userspace + dynamic thread allocation + proxy; logging backend mostly off.
- **Dependencies:** Strongly tied to userspace execution model and library manager behavior.
- **Integration role:** Enables modern modular deployment plus userspace isolation features.
- **Risks/study notes:** Userspace/dynamic-thread settings add memory/threading complexity; stack/thread-byte limits need runtime validation.

### `sources/multimedia/sof/app/boards/intel_adsp_ace30_ptl_sim.conf`
- **Purpose:** Panther Lake simulation config (non-production path).
- **Important symbols/config:** Keeps IPC4 but turns off many SOF/PM features; enables basic component set and Zephyr-oriented driver knobs; logging largely disabled; fixed lower HW cycles/sec; userspace on.
- **Dependencies:** Intended for sim environment assumptions, not hardware parity.
- **Integration role:** Fast test/simulation configuration minimizing runtime overhead.
- **Risks/study notes:** Diverges materially from real-board config (PM off, clocks/logging changed); test results may not extrapolate.

### `sources/multimedia/sof/app/boards/intel_adsp_ace30_wcl.conf`
- **Purpose:** Wildcat Lake ACE3.0 hardware profile similar to PTL.
- **Important symbols/config:** `CONFIG_WILDCATLAKE=y`, signing `ptl`; IPC4; probe/telemetry; Intel modular library defaults; DMIC and MMU remap settings; IMR context save on.
- **Dependencies:** Shares Intel ACE3 module/runtime assumptions.
- **Integration role:** Production-oriented WCL board config with reduced logging backends.
- **Risks/study notes:** Close-to-PTL duplication implies maintenance drift risk between sibling files.

### `sources/multimedia/sof/app/boards/intel_adsp_ace30_wcl_sim.conf`
- **Purpose:** Wildcat Lake simulation profile.
- **Important symbols/config:** PM disabled, SOF-heavy features reduced, `CONFIG_INTEL_ADSP_TIMER=y`, low clock assumptions, logging off, userspace on.
- **Dependencies:** Sim-specific runtime and timer behavior.
- **Integration role:** Lightweight sim/test execution config.
- **Risks/study notes:** Like PTL sim, behavior differs from real HW paths; avoid using for performance/power conclusions.

### `sources/multimedia/sof/app/boards/intel_adsp_ace40_nvl.conf`
- **Purpose:** Nova Lake ACE4.0 config with IPC4 and modular libraries.
- **Important symbols/config:** `CONFIG_NOVALAKE=y`, signing `nvl`; core modules (`SRC`, `ARIA`, `DRC`, `TESTER`), probe enabled, `TRACE=n`, PM custom policy, runtime log filtering.
- **Dependencies:** Requires stable module loading and custom PM policy implementation.
- **Integration role:** Newer Intel board baseline with moderate debug controls.
- **Risks/study notes:** `TRACE=n` + minimal logging can hinder root-cause analysis during early platform bring-up.

### `sources/multimedia/sof/app/boards/intel_adsp_ace40_nvls.conf`
- **Purpose:** Second Nova Lake variant config (`nvls`) effectively mirroring `nvl`.
- **Important symbols/config:** Same IPC4/module/power/logging profile as `intel_adsp_ace40_nvl.conf`.
- **Dependencies:** Same Intel ACE4 runtime stack.
- **Integration role:** Variant-specific board target with duplicated settings.
- **Risks/study notes:** High duplication risk; changes may be applied to one file but missed in the other.

### `sources/multimedia/sof/app/boards/intel_adsp_cavs25.conf`
- **Purpose:** Tiger Lake cAVS2.5 board config for IPC4 with rich processing modules.
- **Important symbols/config:** `CONFIG_TIGERLAKE=y`, signing `tgl-cavs`; ARIA/CROSSOVER/DRC/MFCC/MBDRC; PCM converter formats enabled; memory banks configured; Intel modules on but library manager off; DW DMA LLP/FIFO settings; coredump and mtrace logging backend.
- **Dependencies:** Depends on cAVS DW DMA capabilities and TGL memory banking model.
- **Integration role:** Mature Intel platform profile with detailed audio/DMA setup.
- **Risks/study notes:** With library manager disabled, module strategy differs from ACE platforms; ensure pipeline/module assumptions match deployment.

### `sources/multimedia/sof/app/boards/intel_adsp_cavs25_tgph.conf`
- **Purpose:** Tiger Lake variant (`tgph`) closely related to cAVS2.5 baseline.
- **Important symbols/config:** Near-identical to `intel_adsp_cavs25.conf`, but explicitly enables broader PM (`CONFIG_PM=y`, `PM_DEVICE`, `PM_DEVICE_RUNTIME`).
- **Dependencies:** Requires runtime PM correctness across devices and codecs.
- **Integration role:** Power-management-focused variant of the cAVS25 profile.
- **Risks/study notes:** PM runtime introduces suspend/resume edge cases absent in the non-`tgph` sibling.

### `sources/multimedia/sof/app/boards/mt8186_mt8186_adsp.conf`
- **Purpose:** Minimal MediaTek platform selector boilerplate.
- **Important symbols/config:** `CONFIG_MTK=y` only.
- **Dependencies:** Relies on project and Zephyr board/DTS for actual behavior.
- **Integration role:** Satisfies Kconfig platform choice for MT8186 target.
- **Risks/study notes:** Intentionally empty; any board-specific tuning must live elsewhere.

### `sources/multimedia/sof/app/boards/mt8188_mt8188_adsp.conf`
- **Purpose:** MT8188 platform selector with clock tick override.
- **Important symbols/config:** `CONFIG_MTK=y`, `CONFIG_SYS_CLOCK_TICKS_PER_SEC=13000`.
- **Dependencies:** Depends on timing-sensitive code expecting exact ms mapping.
- **Integration role:** Same boilerplate pattern plus timing normalization.
- **Risks/study notes:** Non-default tick rate can affect timeout/scheduler assumptions in shared code.

### `sources/multimedia/sof/app/boards/mt8195_mt8195_adsp.conf`
- **Purpose:** MT8195 platform selector plus tick-rate override.
- **Important symbols/config:** `CONFIG_MTK=y`, `CONFIG_SYS_CLOCK_TICKS_PER_SEC=13000`.
- **Dependencies:** Same as other MTK boilerplate targets.
- **Integration role:** Enables MT8195 build with precise millisecond representation.
- **Risks/study notes:** Keep tick override aligned with related MTK board expectations.

### `sources/multimedia/sof/app/boards/mt8196_mt8196_adsp.conf`
- **Purpose:** MT8196 minimal platform selector.
- **Important symbols/config:** `CONFIG_MTK=y`.
- **Dependencies:** Defers all operational config to higher-level defaults/board DTS.
- **Integration role:** Platform choice anchor.
- **Risks/study notes:** Easy to forget because file is intentionally sparse.

### `sources/multimedia/sof/app/boards/mt8365_mt8365_adsp.conf`
- **Purpose:** MT8365 platform selector with tick override.
- **Important symbols/config:** `CONFIG_MTK=y`, `CONFIG_SYS_CLOCK_TICKS_PER_SEC=13000`.
- **Dependencies:** Shared MTK platform infrastructure.
- **Integration role:** Board entry point plus timing standardization.
- **Risks/study notes:** Consistency with other MTK tick-override boards should be maintained.

### `sources/multimedia/sof/app/boards/native_sim_libfuzzer.conf`
- **Purpose:** Native POSIX/libFuzzer target config for fuzz testing.
- **Important symbols/config:** POSIX arch + trap-on-fatal, assertions/debug exceptions on, big-only heap, native drivers, `ARCH_POSIX_LIBFUZZER=y`, fuzz tick pacing, Zephyr log off.
- **Dependencies:** Requires Zephyr POSIX + libFuzzer toolchain integration.
- **Integration role:** Dedicated harness environment for fuzz-driven testing.
- **Risks/study notes:** Logging disabled favors speed but reduces triage context unless external crash artifacts are captured.

### `sources/multimedia/sof/app/boards/qemu_xtensa_dc233c.conf`
- **Purpose:** QEMU Xtensa dc233c test config (kernel/test oriented).
- **Important symbols/config:** IPC4 on, ztest + memory manager driver + native drivers, reboot enabled so QEMU exits on shutdown/panic.
- **Dependencies:** Depends on QEMU Xtensa environment and ztest framework.
- **Integration role:** CI/automation-friendly emulated test target.
- **Risks/study notes:** Emulation coverage may miss hardware-specific behavior.

### `sources/multimedia/sof/app/boards/qemu_xtensa_dc233c_mmu.conf`
- **Purpose:** QEMU Xtensa mmu/userspace test variant.
- **Important symbols/config:** IPC4, `CONFIG_USERSPACE=y`, ztest + userspace test, MM driver + native drivers, reboot-on-fatal behavior.
- **Dependencies:** Requires userspace/MMU support in emulated platform.
- **Integration role:** Validates userspace + memory protection flows in CI.
- **Risks/study notes:** Useful for isolation regressions; still limited relative to real silicon timing/interrupt behavior.

