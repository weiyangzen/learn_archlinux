# Research: sources/virtualization-containers/qemu/include/hw/audio/virtio-snd.h

Source group: `group-036374-691bc38084d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/virtualization-containers/qemu/include/hw/audio/asc.h`

**Purpose**
Defines the QEMU device state for Apple Sound Chip emulation (`ASC`/`EASC`), including MMIO layout, FIFO state, IRQ, and audio backend wiring.

**Important symbols/configuration**
- `ASC_FREQ 22257`: fixed device audio rate constant.
- Chip type enum: `ASC_TYPE_ASC`, `ASC_TYPE_EASC`.
- MMIO map constants:
  - FIFO: `ASC_FIFO_OFFSET`/`ASC_FIFO_SIZE`
  - Registers: `ASC_REG_OFFSET`/`ASC_REG_SIZE`
  - Extended registers: `ASC_EXTREG_OFFSET`/`ASC_EXTREG_SIZE`
- `ASCFIFOState`: per-channel FIFO buffer, pointers/counters, interrupt status, extregs, plus XA-related decode/accumulator fields.
- `ASCState`: SysBus device object with memory regions, backend voice/mix buffers, FIFO-empty timestamp (`fifo_empty_ns`), IRQ, two FIFOs, register array.
- QOM type: `TYPE_ASC`, `OBJECT_DECLARE_SIMPLE_TYPE(ASCState, ASC)`.

**Dependencies**
- `hw/core/sysbus.h` for `SysBusDevice`, IRQ/memory-mapped device integration.
- `qemu/audio.h` for `AudioBackend`, `SWVoiceOut`, audio settings/types.

**Integration role**
Acts as the state contract between ASC implementation `.c` files and QEMU core subsystems (QOM, SysBus, memory regions, IRQ, audio backend).

**Risks**
- FIFO/ring pointer correctness and interrupt signaling races.
- Potential underflow/latency behavior around `fifo_empty_ns`.
- Mixed signed/unsigned/sample-width fields (`int16_t`, `uint8_t`, `int`) can hide conversion bugs.
- XA path fields imply codec-specific logic that can drift from hardware behavior.

**Study notes**
Trace how `fifos[2]` map to stereo or channels, and inspect how `shift`, `samples`, and `mixbuf` are derived at runtime to understand sample format conversion.

---

## File: `sources/virtualization-containers/qemu/include/hw/audio/model.h`

**Purpose**
Declares the generic API for registering/selecting QEMU audio “models” and initializing model registry.

**Important symbols/configuration**
- `audio_register_model_with_cb(name, descr, init_audio_model)`
- `audio_register_model(name, descr, typename)`
- `audio_model_init()`
- `audio_print_available_models()`
- `audio_set_model(name, audiodev)`

**Dependencies**
No local includes in header; relies on implementation-side linkage and core QEMU object/audio infrastructure.

**Integration role**
Provides the entry points machine code or startup code uses to expose selectable audio device models and bind them to an `audiodev`.

**Risks**
- Name collisions or inconsistent model naming.
- Callback-vs-typename registration paths may diverge in behavior if not kept aligned.
- Runtime failures if `audio_set_model()` is called with unknown names or invalid `audiodev`.

**Study notes**
Check implementation for registry data structure, duplicate handling, and whether model selection is machine-defaulted or user-config-only.

---

## File: `sources/virtualization-containers/qemu/include/hw/audio/pcspk.h`

**Purpose**
Minimal type declaration for ISA PC speaker device identity.

**Important symbols/configuration**
- `TYPE_PC_SPEAKER "isa-pcspk"`.

**Dependencies**
None in this header.

**Integration role**
Serves as shared canonical QOM type string for creating/looking up the PC speaker device.

**Risks**
Very low in-header risk; main risk is type-name mismatch between declaration and implementation/board wiring.

**Study notes**
Locate where `"isa-pcspk"` is instantiated in machine init to confirm default enablement and backend connection behavior.

---

## File: `sources/virtualization-containers/qemu/include/hw/audio/virtio-snd.h`

**Purpose**
Defines core data structures for QEMU VirtIO sound device implementation aligned to VirtIO 1.2 sound spec concepts (control, PCM streams, TX/RX buffers, queues, command lifecycle).

**Important symbols/configuration**
- QOM type/macros: `TYPE_VIRTIO_SND`, `VIRTIO_SND(obj)`.
- Forward declarations mirror spec structs from `virtio_snd.h` (`virtio_snd_hdr`, `virtio_snd_pcm_info`, etc.).
- `VirtIOSoundPCMBuffer`: queue entry + owned `VirtQueueElement`, dynamic trailing `data[]`, `offset`, `populated` for lazy TX copy.
- `VirtIOSoundPCM`: pending `pcm_params` and stream pointer array.
- `VirtIOSoundPCMStream`: stream info/params, channel positions, voice union (`SWVoiceIn`/`SWVoiceOut`), mutex, queue, active/latency state.
- `VirtIOSound`: `VirtIODevice` parent, virtqueues, feature bits, audio backend, vmstate hook, command queue + mutex, invalid-buffer scratch queue.
- `virtio_snd_ctrl_command`: deferred control command container (request/response headers, payload metadata, queue link).

**Dependencies**
- `hw/virtio/virtio.h` for virtio core/device/queue types.
- `qemu/audio.h` for backend and software voice types.
- Linux standard headers: `virtio_ids.h`, `virtio_snd.h` for protocol IDs/layouts.
- QEMU queue/mutex primitives (`QSIMPLEQ`, `QTAILQ`, `QemuMutex`).

**Integration role**
This is the central interface contract for the virtio-sound device implementation: it binds virtqueue processing, guest protocol handling, host audio backend I/O, and command/state sequencing.

**Risks**
- Concurrency complexity: per-stream queue mutex + global cmd queue mutex.
- Lifecycle/state machine violations across `SET_PARAMS/PREPARE/START/STOP/RELEASE`.
- Memory ownership hazards around `VirtIOSoundPCMBuffer` and `VirtQueueElement` lifetime.
- Deferred control completion can cause stalls if processing flags/queues are mishandled.
- Invalid queue is documented as callback-scoped; misuse can leak stale error state.

**Study notes**
Read `virtio_snd_handle_ctrl()` and `process_cmd()` implementations first, then TX/RX callbacks, to verify lock ordering, deferred completion semantics, and stream state transitions.

---

## File: `sources/virtualization-containers/qemu/include/hw/audio/wm8750.h`

**Purpose**
Declares API and type identifiers for WM8750 codec emulation and a related Marvell audio device type.

**Important symbols/configuration**
- Type names: `TYPE_WM8750`, `TYPE_MV88W8618_AUDIO`.
- Callback typedef: `data_req_cb(void *opaque, int free_out, int free_in)`.
- Public API:
  - `wm8750_data_req_set(...)`
  - `wm8750_dac_dat(...)`
  - `wm8750_adc_dat(...)`
  - `wm8750_dac_buffer(...)`
  - `wm8750_dac_commit(...)`
  - `wm8750_set_bclk_in(...)`

**Dependencies**
Uses `DeviceState` (not included here), so callers need QEMU device headers in implementation units.

**Integration role**
Provides codec-facing data pump/control hooks for platform audio devices to feed DAC samples, read ADC samples, manage buffering, and set input bit-clock frequency.

**Risks**
- Clocking (`wm8750_set_bclk_in`) mismatch can desync audio rate/timing.
- Buffer lifecycle and commit ordering (`dac_buffer`/`dac_commit`) are easy integration failure points.
- `void *opaque` API requires strict caller discipline for type safety.

**Study notes**
Inspect implementations to map callback trigger conditions (`free_out`, `free_in`) and expected sample format/endianness for `wm8750_dac_dat` and ADC reads.

