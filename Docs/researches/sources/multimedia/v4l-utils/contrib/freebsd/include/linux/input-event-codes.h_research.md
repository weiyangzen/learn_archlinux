# Research: sources/multimedia/v4l-utils/contrib/freebsd/include/linux/input-event-codes.h

Source group: `group-026247-e6f8f5c44687`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/v4l-utils/contrib/freebsd/include/linux/input-event-codes.h`

- **Purpose**
  - Canonical numeric namespace for Linux input subsystem event/property/type/code constants (`EV_*`, `KEY_*`, `BTN_*`, `ABS_*`, etc.).
  - Designed as a pure macro header: comments + `#define` only, explicitly usable from C and devicetree sources.

- **Important symbols/configuration**
  - Event families and bounds: `EV_*` + `*_MAX`/`*_CNT` patterns (`EV_MAX`, `KEY_MAX`, `ABS_MAX`, ...).
  - Large key/button space with aliases for compatibility (`KEY_HANGUEL` -> `KEY_HANGEUL`, `KEY_SCREENLOCK` -> `KEY_COFFEE`, etc.).
  - Reserved codes explicitly documented (`REL_RESERVED`, `ABS_RESERVED`) to preserve userspace behavior around historical HID usage.

- **Dependencies**
  - No structural dependencies beyond preprocessor; consumed by `input.h` and any code parsing evdev semantics.

- **Integration role**
  - Foundation table for all evdev/uinput/V4L input event interpretation.
  - Keeps FreeBSD contrib layer numerically aligned with Linux UAPI so tools can decode events correctly.

- **Risks**
  - Any numeric drift vs kernel headers breaks ABI assumptions.
  - Alias/deprecated names can hide semantic intent if used in new code.
  - Consumers must honor `*_MAX`/`*_CNT` instead of hardcoding ranges.

- **Study notes**
  - Treat this as an ABI registry, not logic.
  - Focus on family boundaries (`*_MAX`) and reserved values when writing bitmask handling.

---

## `sources/multimedia/v4l-utils/contrib/freebsd/include/linux/input.h`

- **Purpose**
  - Primary evdev/uapi contract: event struct layout, input device IDs, keymap/abs metadata, ioctl numbers, bus IDs, and force-feedback data structures.

- **Important symbols/configuration**
  - `struct input_event` has time layout variants depending on `__BITS_PER_LONG`, `__USE_TIME_BITS64`, kernel/userspace context.
  - FreeBSD portability shim defines Linux integer typedefs when missing and maps `_IOC_READ/_IOC_WRITE`.
  - Core ioctl API: `EVIOCG*`/`EVIOCS*`, `EVIOCGBIT`, `EVIOCGRAB`, `EVIOCREVOKE`, event masks (`EVIOCGMASK`/`EVIOCSMASK`), clock source (`EVIOCSCLOCKID`).
  - Force feedback model: `struct ff_effect` plus type/waveform constants (`FF_*`), limits (`FF_MAX_EFFECTS`).

- **Dependencies**
  - Includes system headers (`stdint.h`, `sys/time.h`, `sys/ioctl.h`, `sys/types.h`) and `input-event-codes.h`.
  - Linux-only types path via `<linux/types.h>` outside FreeBSD branch.

- **Integration role**
  - Used by userspace tools/drivers in v4l-utils ecosystem whenever they query/input device capabilities or send/receive evdev events.
  - Bridges Linux ABI expectations into FreeBSD contrib builds.

- **Risks**
  - ABI-sensitive struct packing/time fields: wrong compile-time macros can corrupt event parsing.
  - Ioctl compatibility depends on correct `_IOC_*` semantics on FreeBSD.
  - FF APIs require strict request/response sequencing; misuse causes blocked callbacks or invalid effects.

- **Study notes**
  - Validate time64 behavior early in cross-platform builds.
  - When implementing clients, zero reserved fields and follow ioctl-specific buffer sizing rules (notably `EVIOCGMTSLOTS` and masks).

---

## `sources/multimedia/v4l-utils/contrib/freebsd/include/linux/ivtv.h`

- **Purpose**
  - Legacy ivtv driver-specific public API for private V4L2 ioctls (DMA frame push and passthrough control).

- **Important symbols/configuration**
  - `struct ivtv_dma_frame`: source/destination rectangles, pixel format, optional Y/UV pointers, explicit mode switch via `y_source == NULL`.
  - Private ioctls:
    - `IVTV_IOC_DMA_FRAME`
    - `IVTV_IOC_PASSTHROUGH_MODE`
  - Deprecated VBI sliced-type aliases mapped to `videodev2.h` constants.

- **Dependencies**
  - Requires `<linux/videodev2.h>` and V4L2 types (`enum v4l2_buf_type`, `struct v4l2_rect`).

- **Integration role**
  - Specialized escape hatch for ivtv hardware behavior not fully represented by generic V4L2 at the time.
  - Maintains compatibility for older applications in contrib environment.

- **Risks**
  - Mode exclusivity (`EBUSY`) and implicit mode transitions are easy to misuse.
  - Pointer-based DMA API has portability/safety constraints.
  - Deprecated defines indicate technical debt and eventual migration pressure.

- **Study notes**
  - Treat as compatibility layer, not modern design target.
  - If touching ivtv paths, document required call sequence around DMA mode switching.

---

## `sources/multimedia/v4l-utils/contrib/freebsd/include/linux/uinput.h`

- **Purpose**
  - Userspace virtual input device creation/injection API (`/dev/uinput`): define device capabilities, create/destroy device, and optional FF callback protocol.

- **Important symbols/configuration**
  - Protocol/version constants: `UINPUT_VERSION`, `UINPUT_MAX_NAME_SIZE`.
  - Device setup path:
    - `UI_SET_*BIT` capability ioctls
    - `UI_DEV_SETUP` (`struct uinput_setup`)
    - `UI_ABS_SETUP` (`struct uinput_abs_setup`)
    - `UI_DEV_CREATE` / `UI_DEV_DESTROY`
  - Legacy fallback struct: `struct uinput_user_dev` (write-based setup).
  - FF userspace handshake: `UI_BEGIN_FF_UPLOAD`/`UI_END_FF_UPLOAD`, `UI_BEGIN_FF_ERASE`/`UI_END_FF_ERASE`.
  - Uinput-specific event type `EV_UINPUT` and codes `UI_FF_UPLOAD`, `UI_FF_ERASE`.

- **Dependencies**
  - Includes `<linux/input.h>`; therefore depends on all evdev/FF types and code constants.

- **Integration role**
  - Enables test harnesses, virtual devices, remappers, and synthetic input generators.
  - Reuses the same event ABI as physical devices, so downstream tools remain unchanged.

- **Risks**
  - Kernel feature variance: `UI_DEV_SETUP`/`UI_ABS_SETUP` may require fallback for older kernels.
  - FF callback flow is blocking and stateful; wrong request-id handling can deadlock interactions.
  - Capability bits must be set before creation; misordering yields incomplete virtual devices.

- **Study notes**
  - Prefer modern ioctl setup path but keep legacy fallback for compatibility.
  - For robust clients: query `UI_GET_VERSION`, zero structs, and strictly sequence create/destroy lifecycle.

---

## `sources/multimedia/v4l-utils/contrib/freebsd/include/linux/v4l2-common.h`

- **Purpose**
  - Shared V4L2/V4L2-subdev common definitions centered on selection (crop/compose) targets and flags, plus EDID transport struct.

- **Important symbols/configuration**
  - Selection targets: `V4L2_SEL_TGT_CROP*`, `V4L2_SEL_TGT_COMPOSE*`, `V4L2_SEL_TGT_NATIVE_SIZE`.
  - Selection flags: `V4L2_SEL_FLAG_GE`, `V4L2_SEL_FLAG_LE`, `V4L2_SEL_FLAG_KEEP_CONFIG`.
  - `struct v4l2_edid` for EDID block transfer.
  - Backward-compat aliases for old subdev target/flag names.

- **Dependencies**
  - Uses fixed-width integer types via `sys/types.h` in this compat copy.

- **Integration role**
  - Normalizes geometry-selection vocabulary across capture/output and subdevice APIs.
  - Supports legacy userland via alias macros while steering to current names.

- **Risks**
  - Backward-compat symbols are marked for removal; new code should avoid depending on them.
  - Misuse of selection flags can produce unexpected negotiation outcomes.

- **Study notes**
  - Use through `videodev2.h` or `v4l2-subdev.h` as intended, not direct ad-hoc inclusion.
  - Distinguish “current/default/bounds/padded” targets when reviewing crop/compose behavior.

---

## `sources/multimedia/v4l-utils/contrib/freebsd/include/linux/v4l2-controls.h`

- **Purpose**
  - Massive V4L2 control-ID registry plus associated enums/structs for user controls, camera/FM/flash/JPEG/image pipeline controls, stateful codec controls, and stateless decode metadata (H.264/HEVC/VP8/VP9/AV1/FWHT/MPEG-2/HDR10).

- **Important symbols/configuration**
  - Class namespaces: `V4L2_CTRL_CLASS_*` and per-class base IDs (`V4L2_CID_*_CLASS_BASE`).
  - Stateful codec controls (`V4L2_CID_MPEG_*`, `V4L2_CID_CODEC_*`) including many profile/level/rate/RC knobs.
  - Stateless control families:
    - H.264: SPS/PPS/scaling/slice/decode params
    - HEVC: SPS/PPS/slice/scaling/decode + SPS extension arrays
    - VP8/VP9: frame + entropy/loop-filter/quantization/segmentation payloads
    - AV1: sequence/frame/tile-group/film-grain and auxiliary structs
  - Extensive flag macros and helper predicates (`V4L2_H264_SPS_HAS_CHROMA_FORMAT`, frame-type checks, segmentation feature masks).
  - Compatibility aliases preserving old MPEG naming.

- **Dependencies**
  - Includes `<linux/const.h>` and `<linux/types.h>`.
  - Uses bit helpers (`GENMASK`, `_BITUL` fallback).
  - Semantically tied to `videodev2.h` control ioctl infrastructure.

- **Integration role**
  - Single source of truth for numeric control ABI across drivers and userspace tooling.
  - Enables userland to pass parsed codec headers/metadata to stateless hardware decoders.

- **Risks**
  - Version skew risk is high: kernel/user mismatches can produce unsupported CIDs or struct size/layout mismatches.
  - Many structs require zeroing reserved fields and exact array sizing; mistakes can cause `EINVAL` or undefined behavior.
  - Numerous deprecated/alias symbols and historical typos (kept intentionally) can confuse new implementations.
  - Dynamic-array controls (e.g., HEVC slice/ext SPS sets) need strict element-count handling.

- **Study notes**
  - Don’t treat as “all controls always available”; capabilities are driver-specific.
  - For stateless codecs, map each struct directly to bitstream syntax and verify per-driver required subset.
  - Keep a kernel-version compatibility matrix for any tool that sets advanced codec controls.

