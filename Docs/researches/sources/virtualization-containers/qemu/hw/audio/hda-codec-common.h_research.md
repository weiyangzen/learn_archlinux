# Research: sources/virtualization-containers/qemu/hw/audio/hda-codec-common.h

Source group: `group-036221-057b8e88df28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/audio/Kconfig`
- **Purpose:** Build-time feature switches for QEMU audio device models in `hw/audio`.
- **Important config symbols:** `SB16`, `ES1370`, `AC97`, `ADLIB`, `GUS`, `CS4231A`, `HDA`, `PCSPK`, `WM8750`, `PL041`, `CS4231`, `ASC`, `VIRTIO_SND`.
- **Dependencies:** ISA devices depend on `ISA_BUS`; PCI audio depends on `PCI` and often `PCI_DEVICES`; `PCSPK` requires `I8254`; `WM8750` requires `I2C`; `VIRTIO_SND` requires `VIRTIO`.
- **Integration role:** Gates which emulated sound devices are compiled/available per machine bus topology.
- **Risks / study notes:** Defaults are broad (`default y` on many legacy devices), so feature surface is large; verify board configs to avoid unintended device exposure.

## FILE: `sources/virtualization-containers/qemu/hw/audio/ac97.c`
- **Purpose:** Full Intel 82801AA AC’97 PCI audio controller + codec emulation (mixer registers, bus-master DMA engines, IRQs, migration).
- **Important symbols/config:** `AC97LinkState`, `AC97BusMasterRegs`, stream indices `PI/PO/MC`, register bit masks (`SR_*`, `CR_*`, `GS_*`), BD flags (`BD_IOC`, `BD_BUP`), type `TYPE_AC97`.
- **Dependencies:** QEMU PCI core, DMA helpers (`pci_dma_read/write`), audio backend (`audio_be_*`), QOM device model, VMState migration APIs.
- **Integration role:** Exposes two BAR I/O regions (`NAM` codec mixer, `NABM` bus-master engine), wires guest DMA buffers to host audio streams, asserts PCI IRQs via status/control rules.
- **Risks:** Complex state machine around descriptor handling and IRQ clear/set paths; underrun/BUP behavior is subtle; many codec regs are stubbed/RO; unaligned casts from byte arrays and bounds assumptions deserve scrutiny.
- **Study notes:** Start from `ac97_realize` -> BAR ops -> `transfer_audio`; then read `update_sr` and VMState (`ac97_post_load`) to understand interrupt and restore correctness.

## FILE: `sources/virtualization-containers/qemu/hw/audio/ac97.h`
- **Purpose:** Register map/constants for AC’97 codec-facing mixer interface.
- **Important symbols:** Register offsets (`AC97_Master_Volume_Mute`, `AC97_PCM_Front_DAC_Rate`, etc.), capability bits `EACS_VRA`/`EACS_VRM`, `MUTE_SHIFT`.
- **Dependencies:** Shared by `ac97.c`; no runtime logic.
- **Integration role:** Canonical numeric contract for NAM read/write handlers and mixer reset defaults.
- **Risks / study notes:** Minimal; correctness depends on matching AC’97 spec semantics in `ac97.c`.

## FILE: `sources/virtualization-containers/qemu/hw/audio/adlib.c`
- **Purpose:** ISA AdLib (YM3812/OPL2) device wrapper around `fmopl` synthesizer core.
- **Important symbols/config:** `AdlibState`, `TYPE_ADLIB`, IO handlers `adlib_read/write`, audio callback `adlib_callback`, properties `iobase` and `freq`.
- **Dependencies:** ISA I/O plumbing, QEMU audio backend, `fmopl.h` (`OPLCreate`, `OPLWrite`, `YM3812UpdateOne`).
- **Integration role:** Emulates OPL register ports and continuously generates FM PCM into backend output voice.
- **Risks:** Timer emulation is simplified (state flags only), potential underrun/stall behavior if backend returns 0 repeatedly; fixed `SHIFT` assumptions tightly couple sample math.
- **Study notes:** Trace lifecycle `adlib_realizefn` -> port writes -> synth update loop in `adlib_callback`.

## FILE: `sources/virtualization-containers/qemu/hw/audio/asc.c`
- **Purpose:** Apple Sound Chip (ASC/EASC) sysbus audio device with FIFO and wavetable modes.
- **Important symbols/config:** `ASCState`/`ASCFIFOState` usage, register constants (`ASC_MODE`, `ASC_FIFOIRQ`, `ASC_WAVETABLE`), CD-XA decompression path, `ASC_FIFO_CYCLE_TIME`.
- **Dependencies:** SysBus MMIO/IRQ, QEMU timer/clock, audio backend, migration VMState, optional EASC ext-reg subregions.
- **Integration role:** Provides MMIO register block + FIFO RAM windows; produces U8 stereo audio from FIFO/wavetable engines and drives guest IRQ semantics.
- **Risks:** FIFO interrupt timing is behavior-critical (explicit MacOS freeze workaround); mixed-mode/state transitions can be fragile; decompressor/filter logic is easy to regress.
- **Study notes:** Focus first on `asc_write` mode transitions, then `generate_fifo`, then IRQ clear path in `ASC_FIFOIRQ` read.

## FILE: `sources/virtualization-containers/qemu/hw/audio/cs4231.c`
- **Purpose:** Minimal Sun CS4231 sysbus register/DMA-controller-side model (not full PCM pipeline).
- **Important symbols/config:** `CSState`, `CS_RAP` indirect register selector, version constants `CS_VER`/`CS_CDC_VER`.
- **Dependencies:** SysBus MMIO, VMState migration, tracing.
- **Integration role:** Exposes big-endian MMIO registers and codec indirect register behavior needed by SPARC platforms.
- **Risks:** Emulation scope is intentionally narrow; many behaviors are pass-through or RO stubs, so guest feature expectations may exceed implementation.
- **Study notes:** This file is mostly register protocol; compare with `cs4231a.c` for actual ISA playback/DMA/audio behavior.

## FILE: `sources/virtualization-containers/qemu/hw/audio/cs4231a.c`
- **Purpose:** ISA Crystal CS4231A audio emulation with DMA-fed playback and format conversion.
- **Important symbols/config:** `CSState`, indirect regs (`FS_And_Playback_Data_Format`, `Interface_Configuration`), format tables (`freqs`, µ-law/A-law tables), DMA callback `cs_dma_read`.
- **Dependencies:** ISA bus + ISA DMA APIs, QEMU audio backend, IRQ signaling, VMState migration.
- **Integration role:** Implements 4-port I/O programming model, configures audio voice from codec format bits, streams DMA data to backend, raises playback interrupts.
- **Risks:** Large behavioral gaps called out (ADC/timer/ADPCM/loopback); many warnings for unsupported paths; conversion/shift logic is dense and error-prone.
- **Study notes:** Read `cs_write` register semantics first, then `cs_reset_voices`, then DMA flow `cs_dma_read`/`cs_write_audio`.

## FILE: `sources/virtualization-containers/qemu/hw/audio/es1370.c`
- **Purpose:** PCI Ensoniq ES1370 emulation with two DAC streams + one ADC stream and frame-count based DMA.
- **Important symbols/config:** `ES1370State`, per-channel `struct chan`, control/status bitfields (`CTRL_*`, `STAT_*`, `SCTRL_*`), `es1370_update_voices`, `es1370_transfer_audio`.
- **Dependencies:** PCI device model, QEMU audio backend, PCI DMA helpers, migration VMState, tracing.
- **Integration role:** Maps legacy ES1370 register set, configures stream formats/rates dynamically, transfers buffers via PCI DMA, and manages per-channel IRQ pending bits.
- **Risks:** Known missing features (MIDI, non-looping mode, some serial controls); tight coupling between control bits and runtime voice state can cause edge-case IRQ/audio desync.
- **Study notes:** Start from `es1370_write` register handlers; then inspect `es1370_run_channel` to understand real-time transfer/interrupt cadence.

## FILE: `sources/virtualization-containers/qemu/hw/audio/fmopl.c`
- **Purpose:** Software YM3812/OPL FM synthesis core used by AdLib emulation.
- **Important symbols/config:** Core structs (`FM_OPL`, `OPL_CH`, `OPL_SLOT` from header), tables (`TL_TABLE`, `SIN_TABLE`, `ENV_CURVE`, `AMS/VIB`), key APIs `OPLWrite`, `OPLRead`, `YM3812UpdateOne`.
- **Dependencies:** `math.h`, memory allocators, internal global/static synthesis tables; consumed by `adlib.c`.
- **Integration role:** Converts OPL register writes into evolving operator state and renders PCM samples each callback.
- **Risks:** Heavy global static state (`cur_chip`, table locks) and manual memory management; old code style, implicit assumptions, and fixed-point math can hide overflow/portability bugs.
- **Study notes:** Follow high-level flow: table init (`OPLOpenTable`) -> register writes (`OPLWriteReg`) -> per-sample render (`YM3812UpdateOne`).

## FILE: `sources/virtualization-containers/qemu/hw/audio/fmopl.h`
- **Purpose:** Public interface and state layout for FM OPL synth core.
- **Important symbols:** `FM_OPL`, `OPL_CH`, `OPL_SLOT`, callback type `OPL_TIMERHANDLER`, APIs `OPLCreate/Destroy`, `OPLWrite/Read`, `YM3812UpdateOne`.
- **Dependencies:** Shared by OPL core and wrappers (`adlib.c`).
- **Integration role:** Defines the contract between QEMU device glue and the synthesizer.
- **Risks / study notes:** Contains many internal fields despite “private” comment; external misuse can break invariants, so treat as semi-internal ABI.

## FILE: `sources/virtualization-containers/qemu/hw/audio/gus.c`
- **Purpose:** ISA Gravis Ultrasound (GF1) device wrapper integrating GUSEMU core, ISA DMA, IRQ, and audio output.
- **Important symbols/config:** `GUSState`, `GUS_callback`, DMA channel callback `GUS_read_DMA`, IRQ callbacks `GUS_irqrequest/GUS_irqclear`, 1MB `himem`.
- **Dependencies:** ISA bus/DMA/IRQ APIs, QEMU audio backend, `gusemu.h` functions.
- **Integration role:** Bridges emulated GUS registers/mixer engine to host audio callback and guest DMA/interrupt signaling.
- **Risks:** Legacy emu core assumptions, IRQ counting (`irqs`) bookkeeping, and DMA mode edge cases may cause guest timing quirks.
- **Study notes:** Understand wrapper flow first (`gus_realizefn`), then inspect `gusemu_hal.c` and `gusemu_mixer.c` for core behavior.

## FILE: `sources/virtualization-containers/qemu/hw/audio/gusemu.h`
- **Purpose:** API contract for GUSEMU bus/mixer engine and required host callbacks.
- **Important symbols:** `GUSEmuState`, callbacks `GUS_irqrequest`, `GUS_irqclear`, `GUS_dmarequest`, bus APIs `gus_read/gus_write`, mixer APIs `gus_mixvoices/gus_irqgen`.
- **Dependencies:** Included by wrapper (`gus.c`) and core files.
- **Integration role:** Separates GF1 logic from platform-specific bus/audio wiring.
- **Risks / study notes:** Comments define timing/granularity expectations; violating them can degrade audio or IRQ correctness.

## FILE: `sources/virtualization-containers/qemu/hw/audio/gusemu_hal.c`
- **Purpose:** GUSEMU “hardware abstraction layer” implementing GUS port I/O and DMA transfer behavior.
- **Important symbols/config:** `gus_read`, `gus_write`, `gus_dma_transferdata`, dense register-offset macros via `gustate.h`.
- **Dependencies:** `gusemu.h`, `gustate.h`, wrapper-provided callbacks for IRQ/DMA requests.
- **Integration role:** Emulates register protocol, hidden regs, IRQ status queues, DMA control, and DRAM access window.
- **Risks:** Very stateful and macro-heavy; many magic offsets/bit operations; DMA split/TC semantics are explicitly fragile.
- **Study notes:** Keep `gustate.h` open while reading; trace per-port switch cases (`0x20x`, `0x30x`) before touching logic.

## FILE: `sources/virtualization-containers/qemu/hw/audio/gusemu_mixer.c`
- **Purpose:** GUSEMU voice mixer and timer/IRQ generation engine.
- **Important symbols/config:** `gus_mixvoices`, `gus_irqgen`, per-voice playback/loop/volume-ramp logic, pseudo IRQ bitmaps `voicewavetableirq` / `voicevolrampirq`.
- **Dependencies:** Register layout macros from `gustate.h`, state from `GUSEmuState`.
- **Integration role:** Produces stereo 16-bit mixed samples and updates IRQ-related state used by HAL/wrapper.
- **Risks:** Complex fixed-point and loop/ramp transitions; potential clipping and precision artifacts; correctness sensitive to elapsed-time pacing.
- **Study notes:** Validate assumptions on sample format (“right then left interleaved”), loop direction toggles, and IRQ flag transitions.

## FILE: `sources/virtualization-containers/qemu/hw/audio/gustate.h`
- **Purpose:** Central register/state offset map for GUSEMU persistent memory block.
- **Important symbols:** Byte/word offsets for voice regs and global regs (`VSR*`, `GUS41DMACtrl`, `IRQStatReg2x6`, etc.), `gusdataend`.
- **Dependencies:** Used by both HAL and mixer via pointer arithmetic macros.
- **Integration role:** Shared binary layout that all GUSEMU components interpret identically.
- **Risks / study notes:** High coupling to host endianness/alignment assumptions (“host byte order”); any offset drift breaks whole emulation stack.

## FILE: `sources/virtualization-containers/qemu/hw/audio/hda-codec-common.h`
- **Purpose:** Parameterized descriptor template for HDA codec topologies (output/duplex/micro), with and without software mixer emulation.
- **Important symbols/config:** Macro-driven IDs (`QEMU_HDA_ID_*`), amp capability macro `QEMU_HDA_AMP_CAPS`, static descriptor arrays `*_params_*`, `*_nodes_*`, `*_` codec objects.
- **Dependencies:** Included twice by `hda-codec.c` with different `PARAM`/`HDA_MIXER` definitions.
- **Integration role:** Data-only source of HDA node graphs and capabilities consumed by runtime command handler.
- **Risks / study notes:** Macro metaprogramming can obscure generated symbol names; ensure dual include ordering and undef cleanup remain intact.

## FILE: `sources/virtualization-containers/qemu/hw/audio/hda-codec.c`
- **Purpose:** QEMU HDA codec device implementation (output/duplex/micro variants), command verb handling, stream setup, ring-buffered audio I/O, and migration.
- **Important symbols/config:** `HDAAudioState`, `HDAAudioStream`, verb handler `hda_audio_command`, timer-driven sync (`hda_audio_input_timer`, `hda_audio_output_timer`), descriptors from `hda-codec-common.h`.
- **Dependencies:** Intel HDA device framework (`HDACodecDevice`), QEMU audio backend, timers/clock, VMState migration, HDA spec constants.
- **Integration role:** Binds HDA controller stream lifecycle to backend voices, translates guest verbs into codec behavior, supports mixer on/off mode selection.
- **Risks:** Timing and buffering correctness are subtle (overrun/underrun handling, `buft_start` adjustments); verb coverage is intentionally partial; format parsing assumes PCM path.
- **Study notes:** Read in this order: descriptor selection (`hda_audio_init_*`) -> command dispatch -> stream run/stop callbacks -> timer data pump -> VMState restore path.

