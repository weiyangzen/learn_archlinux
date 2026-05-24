# Research: sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl9097tex.h

Source group: `group-021670-4fa67b705657`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl85c0.h` (`GT214_COMPUTE`, class `0x85C0`)
- **Purpose:** Auto-generated method/field map for the GT214 compute engine class, used to build pushbuffer commands.
- **Important symbols/config:** Context DMA bindings (`SET_CTX_DMA_*`), program/stack/thread memory base+size (`SET_CTA_PROGRAM_*`, `SET_SHADER_THREAD_*`), launch controls (`LAUNCH`, `SET_LAUNCH_*`, CTA dimensions/resources), constant loading (`LOAD_CONSTANT*`, constant buffer table), cache control/invalidate methods, semaphores/reporting, perf counter controls, and global memory window descriptors (`SET_GLOBAL_MEM_*`).
- **Dependencies:** Includes `nvtypes.h`; relies on NVIDIA-style bitfield macros elsewhere in the tree that interpret `31:0` style definitions.
- **Integration role:** Core register contract for Nouveau compute command emission on this GPU class; other code translates API/IR state into these method writes.
- **Risks:** High risk of wrong hi/lo address packing, incorrect enum selection for size/throttle/cache modes, and ordering hazards around invalidate/semaphore/launch. Many `SPARE_NOOP*`/legacy-looking methods should not be assumed functional.
- **Study notes:** Read as a pipeline: bind DMA contexts -> configure program/resources/constants/textures -> optional cache/barrier ops -> set launch gating/reference/semaphore -> `LAUNCH`.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl866f.h` (`GT21A_CHANNEL_GPFIFO`, class `0x866F`)
- **Purpose:** Channel/GPFIFO control interface and packet format definitions for command submission.
- **Important symbols/config:** User control struct (`Put/Get/Reference/PutHi/GetHi/GPGet/GPPut`), notifier indices/status codes, semaphore methods, memory op methods (`MEM_OP_A/B`), and GPFIFO entry plus DMA packet header layouts.
- **Dependencies:** Includes `nvtypes.h`; assumes FIFO/PBDMA command builder code uses these constants for packet encoding.
- **Integration role:** Defines how Nouveau submits and synchronizes work to engines via FIFO channels for this class generation.
- **Risks:** Packet-format confusion (legacy vs tertiary/secondary op encodings), off-by-bits in `GET`/`LENGTH`, and semaphore misuse can stall queues or break ordering.
- **Study notes:** Compare with `cl906f.h` to understand evolution of channel features and stricter opcode modeling.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl902d.h` (`FERMI_TWOD_A`, class `0x902D`)
- **Purpose:** Large register/method definition set for Fermi 2D engine operations (blits, fills, CPU upload, memory sampling, ROP/blend-style ops).
- **Important symbols/config:** Massive typed register layout struct (`fermi_twod_a_t`) plus method macros for dst/src format/layout/offset/extent, clipping, color key, pattern and solid primitive rendering, pixels-from-CPU, pixels-from-memory transform/filter controls, MME/Falcon method interface, and sync/notify/render-enable gating.
- **Dependencies:** Uses `NvU32`/`Nv*` types (from surrounding include context, typically `nvtypes.h`).
- **Integration role:** Hardware ABI for Nouveau 2D acceleration and copy/composite style paths on Fermi-class engines.
- **Risks:** Very large state surface area; easy to misconfigure format/layout pairing, endian controls, or source/destination geometry. Struct offset correctness is critical.
- **Study notes:** Break into functional clusters: control/notify, dst setup, src setup, raster/ROP/pattern, CPU upload path, memory sampling path, MME macro path.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl9039.h` (`FERMI_MEMORY_TO_MEMORY_FORMAT_A`, class `0x9039`)
- **Purpose:** Auto-generated M2MF (memory-to-memory format) engine command definitions for DMA-style copies and layout conversions.
- **Important symbols/config:** Source/destination block dimensions and extents, in/out offsets and pitches, line length/count, `LAUNCH_DMA` flags (inline source, layout modes, completion/interrupt behavior, semaphore structure size), inline payload load, semaphore and render-enable gating.
- **Dependencies:** Includes `nvtypes.h`; consumed by pushbuffer emitters implementing copy paths.
- **Integration role:** Primary low-level copy/resolve path for buffer/image transfers where 2D/3D engines are unnecessary or less optimal.
- **Risks:** Incorrect blocklinear vs pitch selection, wrong line/pitch geometry, or bad completion mode can corrupt memory or desynchronize producer/consumer ordering.
- **Study notes:** Trace minimum launch recipe: set src/dst geometry/layout + offsets/pitches + line params -> configure completion/semaphore -> `LAUNCH_DMA`.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl906f.h` (`GF100_CHANNEL_GPFIFO`, class `0x906F`)
- **Purpose:** Fermi-era channel GPFIFO interface with richer control and packet/opcode definitions than older channel headers.
- **Important symbols/config:** User control registers (`Put/Get/Reference/TopLevelGet` etc.), semaphore ops with extra flags (acquire switch, release WFI/size), memory ops including MMU TLB/L2 operations, CRC/yield hooks, GP entry format (`FETCH`, `SYNC`, opcode), and expanded DMA packet encodings (incr/non-incr/one-incr/immediate/end-segment/subdevice mask ops).
- **Dependencies:** Includes `nvtypes.h`; header comments reference `dev_pbdma.ref`/`dev_ram.ref` docs for semantics.
- **Integration role:** Central submission/synchronization contract for GF100-class FIFO channels in Nouveau.
- **Risks:** Opcode-family mixing, privilege/subdevice misuse, or wrong memory-op flags can cause hangs, stale mappings, or ordering bugs.
- **Study notes:** Treat as two layers: queue control (Put/Get/entries) and pushbuffer packet ISA (DMA op formats).

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl9097tex.h`
- **Purpose:** Auto-generated texture header and sampler bitfield definitions (descriptor word layout), including legacy and “Version 2” header variants.
- **Important symbols/config:** Texture format/component-size enums, per-channel data type and swizzle source mapping, memory layout/blocklinear geometry, mip/LOD/aniso controls, texture type/dimensions/depth/mip limits, multisample/resource-view fields (v2), and sampler address/filter/depth-compare/border-color settings.
- **Dependencies:** Pure macro definitions; consumed by descriptor pack/unpack code in 3D engine state setup.
- **Integration role:** Defines binary descriptor ABI for textures/samplers used by Nouveau when programming 3D classes using `9097`-style state.
- **Risks:** Format and type mismatches (component size vs numeric type), wrong swizzle/source mapping, and confusion between v1/v2 header words can produce subtle rendering errors.
- **Study notes:** Build a compact cross-reference table for: format enum -> numeric type -> memory layout requirements -> sampler filter/address compatibility.

