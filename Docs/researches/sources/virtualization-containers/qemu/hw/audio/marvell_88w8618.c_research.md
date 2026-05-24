# Research: sources/virtualization-containers/qemu/hw/audio/marvell_88w8618.c

Source group: `group-036222-ab54f704bbcd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/audio/intel-hda-defs.h`
- **Purpose:** Central constant/spec header for Intel HDA controller + codec verbs/capability bitfields (mostly mirrored from Linux HDA headers).
- **Important symbols/config:** `ICH6_REG_*` MMIO offsets, `SD_*` stream bits, CORB/RIRB limits (`ICH6_MAX_*_ENTRIES`), codec verb IDs (`AC_VERB_*`), parameter IDs (`AC_PAR_*`), pin/widget capability masks.
- **Dependencies:** Consumed by `intel-hda.c` and codec-side HDA code (`hda-codec.c` etc.).
- **Integration role:** Defines guest-visible register/bit semantics for HDA emulation consistency.
- **Risks:** Large macro surface with overlapping meanings (example: bit reuse for `AC_PINCAP_LR_SWAP` vs `AC_PINCAP_HDMI`) makes misuse easy; hardcoded limits can diverge from newer hardware variants.
- **Study notes:** Treat as protocol dictionary; tracing any HDA behavior starts by mapping register/verb values here.

## `sources/virtualization-containers/qemu/hw/audio/intel-hda.c`
- **Purpose:** Full Intel HDA controller emulation (PCI device, register model, CORB/RIRB command path, DMA stream transport, IRQs, migration).
- **Important symbols/config:** `IntelHDAState`, `IntelHDAStream`, `regtab[]` register metadata, `intel_hda_corb_run()`, `intel_hda_response()`, `intel_hda_xfer()`, `intel_hda_set_st_ctl()`, MSI property (`msi`/`old_msi_addr`).
- **Dependencies:** QEMU PCI/MSI/memory APIs, `intel-hda-defs.h`, `intel-hda.h` bus/device abstractions, migration (`vmstate`), audio model registration.
- **Integration role:** Controller side of HDA stack; codecs attach on `TYPE_HDA_BUS` and exchange verbs/audio via callbacks.
- **Risks:** Spec fidelity is approximate (fixed 8 streams, hardcoded CORB/RIRB sizes); DMA descriptor parsing uses raw pointer casts from byte buffers; interrupt edge cases depend on precise status-clear ordering.
- **Study notes:** Read flow in order: MMIO write → `intel_hda_reg_write` → handler → command/DMA/IRQ updates; migration restore re-parses BDL in `post_load`.

## `sources/virtualization-containers/qemu/hw/audio/intel-hda.h`
- **Purpose:** Public interface for HDA bus + codec device classes.
- **Important symbols/config:** `HDACodecBus`, `HDACodecDevice`, class hooks `init/exit/command/stream`, transport callbacks `hda_codec_response_func` and `hda_codec_xfer_func`.
- **Dependencies:** QOM/qdev core.
- **Integration role:** Decouples controller implementation from codec implementations.
- **Risks:** Callback contracts are implicit (ordering/lifetime assumptions not documented in-header).
- **Study notes:** Use this first when adding a new virtual HDA codec.

## `sources/virtualization-containers/qemu/hw/audio/lm4549.c`
- **Purpose:** Emulates LM4549 AC’97-like codec used by PL041 path.
- **Important symbols/config:** Register enum (`LM4549_*`), `lm4549_reset()`, sample-rate validation in `lm4549_write()`, FIFO/audio transfer (`lm4549_write_samples`, `lm4549_audio_transfer`), migration `vmstate_lm4549_state`.
- **Dependencies:** QEMU audio backend APIs, logging, vmstate.
- **Integration role:** Codec backend for `pl041.c`; exposes register read/write + sample ingestion API.
- **Risks:** Playback-only model (no record path), fixed 16-bit host path despite 20-bit input semantics; rate re-open behavior can cause timing discontinuities.
- **Study notes:** Observe how callback-driven refill (`data_req_cb`) ties codec consumption back to PL041 FIFO draining.

## `sources/virtualization-containers/qemu/hw/audio/lm4549.h`
- **Purpose:** State and API declaration for LM4549 emulation.
- **Important symbols/config:** `lm4549_state`, `LM4549_BUFFER_SIZE`, init/read/write/sample functions, vmstate extern.
- **Dependencies:** QEMU audio types + `hwaddr`.
- **Integration role:** Shared contract used primarily by PL041.
- **Risks:** Minimal abstraction; callers can misuse offsets/ordering without stronger typing.
- **Study notes:** Buffer is stereo sample storage (`uint16_t`) with level tracked in samples, not bytes.

## `sources/virtualization-containers/qemu/hw/audio/marvell_88w8618.c`
- **Purpose:** Emulates Marvell 88w8618 audio controller (MusicPal lineage).
- **Important symbols/config:** MMIO regs (`MP_AUDIO_*`), playback mode bits, `mv88w8618_audio_callback()`, clock calculation in `mv88w8618_audio_clock_update()`.
- **Dependencies:** SysBus, IRQ, physical memory read, `wm8750` codec interface.
- **Integration role:** Feeds guest memory PCM blocks into attached WM8750 DAC path; raises IRQ on half/full milestones.
- **Risks:** Fixed local temp buffer (4096) with early-return on bigger threshold; only playback path modeled.
- **Study notes:** Conversion logic branches by mono/stereo and 8/16-bit sample mode; good target for format-bug checks.

## `sources/virtualization-containers/qemu/hw/audio/meson.build`
- **Purpose:** Build wiring for hw/audio objects under feature flags.
- **Important symbols/config:** `system_ss.add(when: 'CONFIG_*', if_true: files(...))`.
- **Dependencies:** QEMU Meson feature config.
- **Integration role:** Determines which audio devices compile into system emulators.
- **Risks:** Feature dependency mismatches can silently exclude models.
- **Study notes:** Quick map of device-to-config key (`CONFIG_HDA`, `CONFIG_PL041`, `CONFIG_VIRTIO_SND`, etc.).

## `sources/virtualization-containers/qemu/hw/audio/model.c`
- **Purpose:** Global registration/selection layer for user-selectable audio models (`-audio model=...` style flow).
- **Important symbols/config:** `audio_model` table, `audio_register_model(_with_cb)`, `audio_set_model()`, `audio_model_init()`.
- **Dependencies:** qdev creation, monitor/qdev helpers, error reporting.
- **Integration role:** Bridges CLI/model name to concrete QOM device instantiation.
- **Risks:** Static capacity (`audio_models[9]`) and hard exit-on-error behavior.
- **Study notes:** Two registration modes: direct `typename` or custom init callback.

## `sources/virtualization-containers/qemu/hw/audio/pcspk.c`
- **Purpose:** PC speaker ISA emulation based on PIT channel 2 waveform synthesis.
- **Important symbols/config:** `PCSpkState`, `generate_samples()`, `pcspk_callback()`, port 0x61 read/write behavior, PIT gate/data interactions.
- **Dependencies:** ISA, PIT (`i8254`), QEMU audio backend, tracepoints.
- **Integration role:** Legacy beep output for x86 machine types.
- **Risks:** Approximation model (precomputed waveform loop), mode assumptions (mode 3 only).
- **Study notes:** `data_on` + gate control active state; frequency clamped by sample-rate reproducibility.

## `sources/virtualization-containers/qemu/hw/audio/pl041.c`
- **Purpose:** ARM PrimeCell PL041 AACI controller emulation, hardwired to LM4549 codec.
- **Important symbols/config:** `PL041State`, FIFO/channel structs, `pl041_fifo1_write/transmit`, slot register transactions (`sl1tx/sl2tx`), IRQ synthesis (`pl041_isr1_update`).
- **Dependencies:** SysBus/MMIO/IRQ, `lm4549` codec API, vmstate.
- **Integration role:** SoC-facing audio controller for Versatile/VExpress-style boards.
- **Risks:** Explicit limitations (single playback channel, no record), compact-mode constraints, FIFO behavior simplified.
- **Study notes:** Control path and data path are intertwined: register writes may immediately push FIFO to codec and update IRQ state.

## `sources/virtualization-containers/qemu/hw/audio/pl041.h`
- **Purpose:** PL041 register-file type and bit definitions.
- **Important symbols/config:** macro-generated `pl041_regfile`, `PL041_*` offsets, `TX*`, `RX*`, `ISR/INTCLR/MAINCR` bits.
- **Dependencies:** Includes generated register list from `pl041.hx`.
- **Integration role:** Shared symbolic layer for PL041 implementation.
- **Risks:** Macro-generated fields obscure exact layout if `pl041.hx` changes.
- **Study notes:** Keep this open when tracing `pl041_write()` state transitions.

## `sources/virtualization-containers/qemu/hw/audio/pl041.hx`
- **Purpose:** Single-source register catalog for PL041 via `REGISTER(name, offset)` macro expansion.
- **Important symbols/config:** All core AACI register names/offsets (`rxcr*`, `txcr*`, `sr*`, slot regs, data regs).
- **Dependencies:** Included by `pl041.h` and debug-name mapping in `pl041.c`.
- **Integration role:** Prevents duplicated register maps across declaration/use sites.
- **Risks:** Editing order/entries affects multiple generated structures/enums simultaneously.
- **Study notes:** Acts like a table-driven schema; verify offsets here first when debug logs look inconsistent.

## `sources/virtualization-containers/qemu/hw/audio/sb16.c`
- **Purpose:** ISA Sound Blaster 16 DSP+mixer+DMA emulation.
- **Important symbols/config:** `SB16State`, command parser (`command()/complete()`), DMA engines (`dma_cmd*`, `SB_read_DMA`), mixer regs, port I/O map, migration `vmstate_sb16`.
- **Dependencies:** ISA DMA/PIC/timer/audio subsystems, QOM properties.
- **Integration role:** Legacy DOS/Win9x-compatible audio device model.
- **Risks:** Very stateful command machine; many unimplemented commands/logged behaviors; migration complexity is high (large mutable internal state).
- **Study notes:** Best read by functional lanes: DSP command ingestion, DMA/audio pump, mixer control, then IRQ/ack semantics.

## `sources/virtualization-containers/qemu/hw/audio/trace-events`
- **Purpose:** Tracepoint declarations for audio device diagnostics.
- **Important symbols/config:** Events for cs4231/es1370/hda/pcspk/via-ac97/asc/virtio-snd.
- **Dependencies:** QEMU tracing backend codegen.
- **Integration role:** Runtime observability hooks without invasive logging.
- **Risks:** Not all devices instrumented equally (coverage gaps).
- **Study notes:** Pair with source files using `trace_*` calls to identify key execution points.

## `sources/virtualization-containers/qemu/hw/audio/trace.h`
- **Purpose:** Local include shim for generated audio trace header.
- **Important symbols/config:** `#include "trace/trace-hw_audio.h"`.
- **Dependencies:** Trace code generation during build.
- **Integration role:** Stable include path for hw/audio sources.
- **Risks:** Build break if trace generation is disabled/misconfigured.
- **Study notes:** No runtime logic; purely wiring.

## `sources/virtualization-containers/qemu/hw/audio/via-ac97.c`
- **Purpose:** VIA AC97 southbridge audio function emulation (currently basic playback SGD channel).
- **Important symbols/config:** `codec_*` helpers, descriptor parsing macros (`CLEN_*`), `out_cb()` DMA pump, SGD MMIO handlers, AC97 command register at `0x80`.
- **Dependencies:** PCI, ISA southbridge glue (`vt82c686`), `ac97.h`, audio backend, tracing.
- **Integration role:** Audio function inside VIA chipset emulation; also defines related MC97 function.
- **Risks:** Explicitly incomplete feature set; frequent `LOG_UNIMP` paths; only one playback channel modeled.
- **Study notes:** Descriptor lifecycle (`base/curr/addr/clen`) is central; tracepoints are useful for guest DMA debugging.

## `sources/virtualization-containers/qemu/hw/audio/virtio-snd-pci.c`
- **Purpose:** PCI transport wrapper for `virtio-snd` device.
- **Important symbols/config:** `VirtIOSoundPCI`, properties (`ioeventfd`, `vectors`), `virtio_snd_pci_realize()`.
- **Dependencies:** `virtio-pci`, `virtio-snd` core, audio model registration.
- **Integration role:** Exposes virtio-snd as `virtio-sound-pci` and registers model name `"virtio"`.
- **Risks:** Minimal wrapper; correctness mostly inherited from virtio core and virtio-snd implementation.
- **Study notes:** Useful entrypoint when tracing device creation from CLI/model selection.

## `sources/virtualization-containers/qemu/hw/audio/virtio-snd.c`
- **Purpose:** Main virtio-snd device implementation (control/event/tx/rx virtqueues, PCM stream lifecycle, backend I/O callbacks).
- **Important symbols/config:** `VirtIOSoundPCMStream`, `virtio_snd_handle_*` request handlers, format/rate bitmasks, queue processing (`cmdq`, per-stream queues), default stream params in `realize`.
- **Dependencies:** Virtio core, QEMU iov/locking/runstate APIs, audio backend, tracing.
- **Integration role:** Paravirtual modern audio device for guests; decoupled from legacy chipset models.
- **Risks:** Migration disabled (`.unmigratable = 1`); jack/chmap/event support unimplemented; concurrency-sensitive queue handling around callbacks and control operations.
- **Study notes:** Read in protocol order: control commands (`PCM_INFO`, `SET_PARAMS`, `PREPARE`, `START/STOP`, `RELEASE`) then data queues (`TX`/`RX`) and callback return paths.

## `sources/virtualization-containers/qemu/hw/audio/wm8750.c`
- **Purpose:** WM8750 I2C audio codec emulation with ADC/DAC voices and register-driven routing/volume/rate behavior.
- **Important symbols/config:** `WM8750State`, register command decode in `wm8750_tx()`, rate table `wm_rate_table`, format/clock updates (`wm8750_set_format`, `wm8750_clk_update`), helper APIs (`wm8750_dac_buffer`, `wm8750_set_bclk_in`).
- **Dependencies:** I2C framework, QEMU audio backend, vmstate.
- **Integration role:** Codec component consumed by board/controllers (e.g., Marvell audio path).
- **Risks:** Many mixer/path controls are TODO/no-op approximations; model simplifies routing and channel mapping.
- **Study notes:** External BCLK input can override internal rates; power/interface registers gate voice open/close behavior.

