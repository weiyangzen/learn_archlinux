# Research: sources/multimedia/v4l-utils/include/linux/media-bus-format.h

Source group: `group-026272-06ca9c83a341`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/v4l-utils/include/linux/bpf_common.h`

- **Purpose:** Defines classic BPF opcode bit layout helpers and constants shared by userspace/kernel UAPI consumers.
- **Important symbols/config:** `BPF_CLASS`, `BPF_SIZE`, `BPF_MODE`, `BPF_OP`, `BPF_SRC`; instruction classes (`BPF_LD`…`BPF_MISC`), ALU/JMP ops (`BPF_ADD`…`BPF_JSET`), source selectors (`BPF_K`, `BPF_X`), `BPF_MAXINSNS` default `4096`.
- **Dependencies:** Standalone macros only; no includes.
- **Integration role:** Low-level compatibility header for code that inspects/constructs BPF bytecode encodings.
- **Risks:** Easy to mix classic BPF vs eBPF semantics (commented-out `BPF_DW` shows partial overlap); override behavior of `BPF_MAXINSNS` can diverge between build environments.
- **Study notes:** Treat this as bitfield grammar for 8-bit opcode space, not a full verifier or program model.

## FILE: `sources/multimedia/v4l-utils/include/linux/cec-funcs.h`

- **Purpose:** Inline builders/parsers for HDMI-CEC messages (`struct cec_msg`) across nearly all CEC features.
- **Important symbols/config:** Hundreds of `cec_msg_*` encode helpers and `cec_ops_*` decode helpers; shared operand structs such as `cec_op_digital_service_id`, `cec_op_record_src`, `cec_op_tuner_device_info`, `cec_op_ui_command`.
- **Dependencies:** Requires `<linux/cec.h>` for opcodes/constants/types; uses `strlen`, `memcpy` from C string helpers.
- **Integration role:** Practical userspace API layer so apps can compose/decompose CEC frames without hand-packing bytes.
- **Risks:**  
  - Length and optional-operand correctness is caller-sensitive (`msg->len` drives parsing).  
  - Fixed-size truncation paths (e.g., OSD/program title/vendor payload limits) can silently clip data.  
  - Broadcast/reply semantics must match transport rules.  
  - A few helpers look internally inconsistent and worth audit (e.g., `cec_msg_cdc_hec_set_state` opcode assignment; `cec_ops_cdc_hec_report_state` bit extraction for `enc_func_state`).
- **Study notes:** Read in feature blocks (One Touch Play, Routing, Timer, Audio, CDC, etc.) and pair each `cec_msg_*` with its `cec_ops_*` counterpart.

## FILE: `sources/multimedia/v4l-utils/include/linux/cec.h`

- **Purpose:** Core CEC UAPI: message container (`struct cec_msg`), status bits, logical/physical addressing, capabilities, events, ioctls, and the full opcode/operand constant registry.
- **Important symbols/config:**  
  - `CEC_MAX_MSG_SIZE` (16-byte frame cap).  
  - `struct cec_msg`, `struct cec_caps`, `struct cec_log_addrs`, `struct cec_event`, `struct cec_connector_info`.  
  - ioctls: `CEC_TRANSMIT`, `CEC_RECEIVE`, `CEC_DQEVENT`, `CEC_ADAP_G_*`, `CEC_ADAP_S_*`.  
  - helper inlines: `cec_msg_init`, `cec_msg_set_reply_to`, `cec_msg_status_is_ok`, device classifiers (`cec_is_switch`, etc.).
- **Dependencies:** `<linux/types.h>`, `<linux/string.h>`.
- **Integration role:** Canonical ABI contract for userspace CEC stacks; `cec-funcs.h` builds on this file.
- **Risks:**  
  - ABI is strict; struct layout/field semantics must not be reinterpreted.  
  - Reply-timeout/status behavior is subtle and easy to misuse.  
  - Legacy and CEC 2.0 symbols coexist; feature gating is needed in apps.
- **Study notes:** Separate understanding into (1) transport mechanics (`cec_msg` + ioctls) and (2) protocol vocabulary (opcode/operand constants).

## FILE: `sources/multimedia/v4l-utils/include/linux/fb.h`

- **Purpose:** Legacy Linux framebuffer UAPI: ioctls, screen info structs, color maps, blanking, vblank, and cursor/accel definitions.
- **Important symbols/config:** `FBIO*` ioctls, `fb_fix_screeninfo`, `fb_var_screeninfo`, `fb_cmap`, `fb_vblank`, `fb_cursor`; many `FB_TYPE_*`, `FB_VISUAL_*`, `FB_ACCEL_*`, sync/vmode flags.
- **Dependencies:** `<linux/types.h>`, `<linux/i2c.h>`, `<linux/vesa.h>`.
- **Integration role:** Compatibility interface for fbdev tools/drivers; still used by utilities touching legacy display stacks.
- **Risks:**  
  - `unsigned long` fields in UAPI structs can differ between 32/64-bit userspace/kernel compat paths.  
  - Very large enum/macro surface includes obsolete hardware IDs; easy to rely on legacy semantics accidentally.
- **Study notes:** Distinguish fixed hardware properties (`fb_fix_screeninfo`) from mutable mode state (`fb_var_screeninfo`).

## FILE: `sources/multimedia/v4l-utils/include/linux/ivtv.h`

- **Purpose:** Private-ish UAPI extensions for ivtv encoder/decoder cards (DMA frame submission and passthrough mode).
- **Important symbols/config:** `struct ivtv_dma_frame`, `IVTV_IOC_DMA_FRAME`, `IVTV_IOC_PASSTHROUGH_MODE`; deprecated sliced VBI aliases mapped to V4L2 constants.
- **Dependencies:** `<linux/types.h>`, `<linux/videodev2.h>`.
- **Integration role:** Bridge for legacy ivtv userspace workflows not fully covered by generic V4L2 APIs.
- **Risks:**  
  - Mode-switch behavior is stateful and order-dependent (`y_source == NULL` path).  
  - Comments explicitly describe temporary API design; portability across non-ivtv drivers is poor.
- **Study notes:** Treat as driver-specific control plane layered on normal V4L2 types.

## FILE: `sources/multimedia/v4l-utils/include/linux/lirc.h`

- **Purpose:** Infrared remote control UAPI for LIRC: pulse/space encoding, capability bits, ioctls, decoded scancode format, and protocol enum.
- **Important symbols/config:** `LIRC_MODE2_*`, `LIRC_*_MASK`, `LIRC_CAN_*` capability flags, `LIRC_SET_*`/`LIRC_GET_*` ioctls, `struct lirc_scancode`, `enum rc_proto`.
- **Dependencies:** `<linux/types.h>`, `<linux/ioctl.h>`.
- **Integration role:** Enables userspace IR send/receive in raw/mode2/scancode forms with feature negotiation.
- **Risks:**  
  - Multiple data modes with different packet semantics are easy to mismatch.  
  - Some feature flags are explicitly stubs (`0`) for compatibility, which can mislead capability handling.
- **Study notes:** First negotiate with `LIRC_GET_FEATURES`, then choose mode/ioctls accordingly.

## FILE: `sources/multimedia/v4l-utils/include/linux/media-bus-format.h`

- **Purpose:** Numeric registry of media bus pixel/metadata format codes used on links between subdevices.
- **Important symbols/config:** `MEDIA_BUS_FMT_*` constants across RGB, YUV/grey, Bayer, JPEG, vendor-specific, HSV, and metadata formats; `MEDIA_BUS_FMT_FIXED`, `MEDIA_BUS_FMT_METADATA_FIXED`.
- **Dependencies:** None.
- **Integration role:** Shared format namespace for media controller/V4L2 subdev negotiation.
- **Risks:**  
  - Similar names with different packing/endianness/padding (`BE/LE`, `PADHI/PADLO`, `1X/2X/3X`) are error-prone.  
  - Numeric values are ABI-stable; local redefinition is unsafe.
- **Study notes:** Parse names as structured descriptors: colorspace + component depth + bus sample layout + ordering.

## FILE: `sources/multimedia/v4l-utils/include/linux/media.h`

- **Purpose:** Media Controller UAPI: topology graph entities/pads/links/interfaces, device metadata, and request API ioctls.
- **Important symbols/config:**  
  - Core structs: `media_device_info`, `media_entity_desc`, `media_pad_desc`, `media_link_desc`, `media_links_enum`.  
  - v2 topology structs: `media_v2_entity/interface/pad/link/topology`.  
  - ioctls: `MEDIA_IOC_DEVICE_INFO`, `MEDIA_IOC_ENUM_*`, `MEDIA_IOC_SETUP_LINK`, `MEDIA_IOC_G_TOPOLOGY`, `MEDIA_IOC_REQUEST_ALLOC`, request fd ioctls.
- **Dependencies:** `<linux/ioctl.h>`, `<linux/types.h>`.
- **Integration role:** Central graph-discovery and link-configuration API for complex multimedia pipelines.
- **Risks:**  
  - Mixed legacy/new symbols and version-gated behavior (`MEDIA_V2_*`) require compatibility handling.  
  - Link flag semantics (`IMMUTABLE`, `DYNAMIC`, link type bits) must be respected to avoid invalid reconfiguration.
- **Study notes:** Prefer v2 topology model for new code; keep legacy entity type aliases only for old userspace compatibility.

## FILE: `sources/multimedia/v4l-utils/include/linux/v4l2-common.h`

- **Purpose:** Shared V4L2/common definitions, mainly selection targets/flags and EDID container struct.
- **Important symbols/config:** `V4L2_SEL_TGT_*`, `V4L2_SEL_FLAG_*`, `struct v4l2_edid`, plus backward-compat aliases for old subdev selection names.
- **Dependencies:** `<linux/types.h>`.
- **Integration role:** Small cross-header glue used by both `videodev2.h` and subdev APIs.
- **Risks:** Backward-compat aliases are marked for eventual removal; new code should use canonical `V4L2_SEL_*` names.
- **Study notes:** Focus on selection target semantics (crop vs compose, default vs bounds vs active/current) when mapping pipeline geometry.

