# Research: sources/virtualization-containers/qemu/hw/misc/xlnx-versal-pmc-iou-slcr.c

Source group: `group-036279-b31c9d10dec3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/misc/xlnx-versal-cframe-reg.c`
- **Purpose:** Models Versal Configuration Frame Control (CFRAME) and a CFRAME broadcast helper device; handles frame write/read flows, command sequencing, and CFRAME interrupt masking.
- **Important symbols/configuration:**  
  `CFRAME_CMD_*`, `cfrm_cmd_post_write`, `cfrm_fdri_post_write`, `cfrm_frcnt_post_write`, `cfrm_far_sfr_post_write`; frame store is `GTree *cframes` keyed by frame address; staged frame data via `fifo32 new_f_data`; props `blktype0..6-frames` and `cfu-fdro`.
- **Dependencies:** QEMU register framework (`RegisterAccessInfo` callbacks), `XlnxCfiIf` packet interface, GLib `GTree`, fifo32, migration VMState.
- **Integration role:** Receives CFI packets (from CFU/broadcast), stores/reads frame payloads, and sends readback packets to CFU FDRO endpoint (`cfu-fdro` link). Exposes two MMIO windows: register block + FDRI keyhole stream.
- **Risks/limitations:** Heavy use of `assert()` for blocktype bounds can terminate on bad guest/programming state; unsupported reads log guest errors; frame DB can grow unbounded; traversal comment notes current readback lookup is not optimal on older GLib.
- **Study notes:** The command gates are stateful (`row_configured`, `rowon`, `wcfg`, `rcfg`), so command ordering matters; write path commits one full `FRAME_NUM_WORDS` frame at a time after accumulating 128-bit chunks.

## FILE: `sources/virtualization-containers/qemu/hw/misc/xlnx-versal-cfu.c`
- **Purpose:** Models Versal CFU APB + stream ingestion + SFR sideband + FDRO readout path.
- **Important symbols/configuration:**  
  Shared helper `update_wfifo()` (used by multiple devices), `cfu_stream_write` packet decode (`packet_type`, `row_addr`, `reg_addr`), `CFU_FDRI_CNT` handling, `CFRAME_BROADCAST_ROW=0x1F`; properties `cframe0..14` and SFR link to `cfu`.
- **Dependencies:** `XlnxCfiIf` transport to CFRAME devices, sysbus MMIO regions (APB + two stream windows + SFR + FDRO), fifo32 for FDRO buffering, VMState migration.
- **Integration role:** Main fanout bridge from CFU bitstream packets to row-targeted CFRAME instances; FDRO device is the reverse CFI sink for CFRAME readback data.
- **Risks/limitations:** Compressed bitstreams explicitly unsupported; FDRI count “multiple of 25” only logs error (not enforced); unsupported reads/writes mostly log guest errors; FDRO drops packets on FIFO full.
- **Study notes:** There are two distinct packet classes in stream mode: CFRAME control packets and CFRAME FDRI data bursts; `fdri_row_addr` is latched from the setup packet and reused for subsequent data words.

## FILE: `sources/virtualization-containers/qemu/hw/misc/xlnx-versal-crl.c`
- **Purpose:** Models Versal/Versal2 CRL clock-reset block with interrupt mask logic and peripheral reset fanout.
- **Important symbols/configuration:**  
  `versal_decode_periph_rst` / `versal2_decode_periph_rst`, `crl_rst_cpu_prew`, `crl_rst_dev_prew`; large per-SoC register tables (`crl_regs_info`, `versal2_crl_regs_info`); class hook `decode_periph_rst`.
- **Dependencies:** ARM power-control helpers (`arm_set_cpu_off`, `arm_set_cpu_on_and_reset`, `arm_cpu_mp_affinity`), device links (`rpu`, `adma`, `sdma`, `uart`, `gem`, `usb`, `can`), QEMU register + resettable frameworks.
- **Integration role:** Converts MMIO reset bit transitions into CPU power state transitions or `device_cold_reset()` on linked peripherals; also exposes CRL interrupt line via IR status/mask registers.
- **Risks/limitations:** Original Versal decode path uses `g_assert_not_reached()` for unknown reset register addresses (hard abort risk); many clock registers are state-only (no clock-tree propagation behavior here).
- **Study notes:** CPU reset path compares previous/new bits and acts only on edges; device reset path similarly checks bit0 transitions before pulsing resets across one-or-many linked devices.

## FILE: `sources/virtualization-containers/qemu/hw/misc/xlnx-versal-pmc-iou-slcr.c`
- **Purpose:** Models Versal PMC IOU SLCR register block, including MIO/bank config state and two interrupt domains (normal + parity).
- **Important symbols/configuration:**  
  Very large `REG32/FIELD` map + `pmc_iou_slcr_regs_info`; IRQ helpers `imr_update_irq` and `parity_imr_update_irq`; pre-write side effects in `sd0_ctrl_reg_prew`, `sd1_ctrl_reg_prew`, `ospi_qspi_iou_axi_mux_sel_prew`.
- **Dependencies:** QEMU register block infra, sysbus IRQs, GPIO outputs (`sd-emmc-sel[2]`, `qspi-ospi-mux-sel`, `ospi-mux-sel`), VMState.
- **Integration role:** Supplies software-visible control/status for IOU SLCR and drives mux/select GPIO lines consumed by SD and OSPI/QSPI-related models.
- **Risks/limitations:** Most registers are passive state mirrors (limited behavioral emulation beyond a few hooks); interrupt sources are largely software-manipulated via ISR/ITR semantics; behavior fidelity depends on reserved/reset mask correctness across many registers.
- **Study notes:** Reset-hold explicitly drives default OSPI/QSPI mux outputs (`ospi_mux_sel=0`, `qspi_ospi_mux_sel=1`), which is important board-level wiring state.

## FILE: `sources/virtualization-containers/qemu/hw/misc/xlnx-versal-trng.c`
- **Purpose:** Non-cryptographic functional model of Versal TRNG/PRNG control plane with interrupting status and test/fault injection features.
- **Important symbols/configuration:**  
  `trng_reseed`, `trng_regen`, `trng_core_out_postr`, `trng_fault_event_set`; properties `forced-prng`, `hw-version`, `fips-fault-events`; version behavior split via `trng_older_than_v2`.
- **Dependencies:** GLib `GRand`, guest entropy API (`qemu_guest_getrandom_nofail`), register callbacks, VMState migration.
- **Integration role:** Emulates firmware-visible TRNG programming sequence (`CTRL.PRNGSTART`, modes, reset bits), provides random words via `CORE_OUTPUT`, and signals `TRNG_ISR`/IRQ on core events.
- **Risks/limitations:** Explicitly not crypto-strength; readback of seed/personalization registers is blocked (reads return `STATUS`), which can surprise software tests; behavior changes by `hw-version`; forced PRNG mode is emulation-only.
- **Study notes:** In auto mode, output regenerates when half-empty; test mode supports serial seed shifting through `CTRL_4.SINGLEBITRAW`; fault injections only latch when TRSS is effectively enabled.

## FILE: `sources/virtualization-containers/qemu/hw/misc/xlnx-versal-xramc.c`
- **Purpose:** Models Versal XRAM controller registers plus backing RAM region sizing.
- **Important symbols/configuration:**  
  IRQ mask path (`xram_update_irq`, ISR/IMR/IEN/IDS callbacks), `xram_ctrl_realize` size-to-encoded mapping, property `size` (64KiB..1MiB only).
- **Dependencies:** QEMU RAM memory region creation, register framework, VMState.
- **Integration role:** Exposes two MMIO regions: controller registers and actual RAM storage; provides interrupt line for XRAM status bits.
- **Risks/limitations:** Unsupported `size` values fail realize; ECC/fault registers exist but no deep ECC datapath behavior is modeled in this file.
- **Study notes:** `XRAM_IMP.SIZE` is filled from encoded size during reset enter, so guests infer memory capacity from register state.

## FILE: `sources/virtualization-containers/qemu/hw/misc/xlnx-zynqmp-apu-ctrl.c`
- **Purpose:** Models ZynqMP APU control block: RVBAR programming, powerdown request signaling, and interrupt mask registers.
- **Important symbols/configuration:**  
  `zynqmp_apu_rvbar_post_write`, `zynqmp_apu_pwrctl_post_write`, `update_wfi_out`, GPIOs `wfi_out[4]`, `CPU_POWER_STATUS[4]`, input `wfi_in[4]`; linked CPU properties `cpu0..cpu3`.
- **Dependencies:** ARM CPU object property `rvbar`, QEMU GPIO/IRQ, register framework, VMState.
- **Integration role:** Bridges software writes into CPU boot-vector updates and PMU/interrupt-facing GPIO status; combines `cpu_pwrdwn_req` with runtime WFI inputs.
- **Risks/limitations:** Behavioral scope is focused on signaling, not full power-state machine; if CPU links are missing, RVBAR writes silently skip those CPUs.
- **Study notes:** `wfi_out` is asserted only when both powerdown request bit and corresponding `wfi_in` are set, matching handshake-style power gating behavior.

## FILE: `sources/virtualization-containers/qemu/hw/misc/xlnx-zynqmp-crf.c`
- **Purpose:** Models ZynqMP CRF (clock/reset for FPD) with interrupt mask logic and APU reset side effects.
- **Important symbols/configuration:**  
  `rst_fpd_apu_prew` toggles per-CPU state via bits in `RST_FPD_APU`; IR registers use standard ISR/IMR enable/disable callbacks.
- **Dependencies:** ARM power control (`arm_set_cpu_off`, `arm_set_cpu_on_and_reset`), QEMU register framework, VMState.
- **Integration role:** Accepts firmware CRF accesses, raises IR interrupt, and maps reset bit transitions to CPU power/reset actions.
- **Risks/limitations:** CPU control assumes fixed 4-CPU mapping (`CRF_MAX_CPU`); most non-APU resets are register-state only here.
- **Study notes:** Reset behavior is edge-triggered by comparing old/new register bits, preventing repeated redundant CPU power calls on unchanged values.

## FILE: `sources/virtualization-containers/qemu/hw/misc/zynq_slcr.c`
- **Purpose:** Legacy Zynq SLCR model with lock/unlock protection, large hand-coded register map, reset defaults, and basic clock derivation/propagation.
- **Important symbols/configuration:**  
  Lock keys `XILINX_LOCK_KEY` / `XILINX_UNLOCK_KEY`; access filter `zynq_slcr_check_offset`; PLL/clock math (`zynq_slcr_compute_pll`, `zynq_slcr_compute_clock`); soft reset via `PSS_RST_CTRL.SOFT_RST`; property `boot-mode`.
- **Dependencies:** QEMU clock framework (`ps_clk` in, UART ref clocks out), system reset API (`qemu_system_reset_request`), VMState with clock migration.
- **Integration role:** Central control register block for Zynq PS configuration; propagates UART reference clocks to connected UART models when relevant PLL/UART regs or `ps_clk` change.
- **Risks/limitations:** Many registers are modeled as storage-only; write attempts while locked produce guest errors; clock math is period-based and easy to misread if expecting Hz-based formulas.
- **Study notes:** Reset is split into enter/hold/exit phases to guarantee output clocks are forced off during reset hold and recomputed from inputs on reset exit.

