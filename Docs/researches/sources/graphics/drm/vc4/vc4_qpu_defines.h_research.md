# Research: sources/graphics/drm/vc4/vc4_qpu_defines.h

Source group: `group-020547-789aed346f85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/drm/vc4/libdrm_vc4.pc.in`
- **Purpose:** Template for generating `libdrm_vc4` pkg-config metadata in Autotools-style builds.
- **Important symbols/configuration:** `prefix`, `exec_prefix`, `libdir`, `includedir`, `Version=@PACKAGE_VERSION@`, `Requires.private: libdrm`.
- **Dependencies:** Declares private dependency on `libdrm`; consumers linking statically must pull it in.
- **Integration role:** Exposes discovery metadata so external builds can locate/install/use VC4 userspace DRM interface headers/libs.
- **Risks:** If substituted paths/version are wrong at configure/install time, downstream pkg-config resolution breaks silently.
- **Study notes:** This file’s content is functionally mirrored by Meson `pkg.generate(...)` in the same directory.

### FILE: `sources/graphics/drm/vc4/meson.build`
- **Purpose:** Meson packaging/install logic for VC4 userspace interface headers and pkg-config entry.
- **Important symbols/configuration:** `install_headers('vc4_packet.h', 'vc4_qpu_defines.h', subdir : 'libdrm')`; `pkg.generate(name: 'libdrm_vc4', requires_private: 'libdrm', description: ...)`.
- **Dependencies:** Uses Meson’s `pkg` module/context and references `libdrm` as private requirement.
- **Integration role:** Ensures VC4 protocol/QPU definition headers are installed and discoverable as `libdrm_vc4`.
- **Risks:** Header install path (`libdrm` subdir) is ABI-facing; changing it breaks include expectations in dependents.
- **Study notes:** Confirms this VC4 component is mostly header/API definition packaging, not a compiled library unit here.

### FILE: `sources/graphics/drm/vc4/vc4_packet.h`
- **Purpose:** Defines VC4 command list packet opcodes, packet sizes, and bitfields for constructing/parsing GPU command streams.
- **Important symbols/configuration:**  
  - `enum vc4_packet` opcodes (`VC4_PACKET_*`) including control, binning, rendering, shader-state, primitive packets, plus pseudo-packet `VC4_PACKET_GEM_HANDLES`.  
  - `VC4_PACKET_*_SIZE` constants encode expected byte lengths per packet.  
  - Generic field helpers: `VC4_MASK`, `VC4_SET_FIELD`, `VC4_GET_FIELD`.  
  - Extensive flags/fields for tile buffer load/store, render/bin configs, primitive formats, and texture descriptor words (`VC4_TEX_P*_*`).
  - `enum vc4_texture_data_type` texture format IDs.
- **Dependencies:** Requires C types/assert support from including translation units (`uint32_t`, `assert`); no direct includes in this header.
- **Integration role:** Core shared contract between userspace command emitters and VC4 kernel/firmware expectations; used to build binary command buffers correctly.
- **Risks:**  
  - Bitfield misuse can generate invalid command streams or undefined GPU behavior.  
  - `VC4_SET_FIELD` relies on GNU statement-expression extension (compiler portability constraint).  
  - Enum/size mismatch against hardware or kernel ABI would cause subtle rendering/runtime faults.
- **Study notes:** Treat as ABI/spec header; focus first on opcode groups and `*_SHIFT/*_MASK` pairs, then packet-size constraints and texture descriptor layout.

### FILE: `sources/graphics/drm/vc4/vc4_qpu_defines.h`
- **Purpose:** Encodes VC4 QPU ISA-level enums and instruction bitfield layout for packing/unpacking 64-bit QPU instructions.
- **Important symbols/configuration:**  
  - Operation enums: `qpu_op_add`, `qpu_op_mul`.  
  - Register/address enums: `qpu_raddr`, `qpu_waddr`.  
  - Control enums: `qpu_sig_bits`, `qpu_mux`, `qpu_cond`, `qpu_pack_*`, `qpu_unpack`.  
  - Bitfield helpers/macros: `QPU_MASK`, `QPU_SET_FIELD`, `QPU_GET_FIELD`, `QPU_UPDATE_FIELD`.  
  - Instruction layout constants (`QPU_*_SHIFT`, `QPU_*_MASK`, flags like `QPU_PM`, `QPU_SF`, `QPU_WS`).
- **Dependencies:** Assumes `uint64_t`/`uint32_t` and `assert` are provided by includers; GNU statement-expression extension used again.
- **Integration role:** Low-level assembler/encoder reference for generating legal QPU machine instructions from userspace compiler/driver code.
- **Risks:**  
  - Incorrect field packing leads to invalid shader execution or hard-to-debug GPU faults.  
  - Portability risk from GCC/Clang-specific macro style.  
  - Enum value drift from hardware spec would corrupt emitted binaries.
- **Study notes:** Best read as an encoding map: start with top-level instruction fields (`SIG`, `UNPACK`, `PACK`, `COND`, opcodes, addr muxes), then map enums to those field slots.

