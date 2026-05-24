# Research: sources/multimedia/libcamera/include/linux/media/v4l2-isp.h

Source group: `group-025370-1ff7cc7cbc0e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/include/linux/media/v4l2-isp.h`

### Purpose
Defines a UAPI-style generic container format for V4L2 ISP parameter delivery from userspace to kernel drivers: versioned parameter buffer + extensible per-block headers.

### Important symbols / configuration
- `enum v4l2_isp_params_version`
  - `V4L2_ISP_PARAMS_VERSION_V0 = 0`
  - `V4L2_ISP_PARAMS_VERSION_V1 = 1`
  - Notes explicitly state V0 and V1 are intentionally identical for compatibility; future format revisions should start at `2`.
- Block flag bits:
  - `V4L2_ISP_PARAMS_FL_BLOCK_DISABLE` (`bit 0`)
  - `V4L2_ISP_PARAMS_FL_BLOCK_ENABLE` (`bit 1`)
  - `V4L2_ISP_PARAMS_FL_DRIVER_FLAGS(n)` reserves bits `8+` for driver-specific block flags.
- `struct v4l2_isp_params_block_header` (8-byte aligned):
  - `type` (`__u16`): driver-defined block type ID.
  - `flags` (`__u16`): generic + driver-specific flags.
  - `size` (`__u32`): total block size including header.
- `struct v4l2_isp_params_buffer`:
  - `version` (`__u32`): selected format version.
  - `data_size` (`__u32`): effective byte size of payload.
  - `data[]`: packed sequence of block structures, each beginning with `v4l2_isp_params_block_header`; annotated `__counted_by(data_size)`.

### Dependencies
- Linux kernel UAPI types/macros from:
  - `<linux/stddef.h>` (for `__counted_by`)
  - `<linux/types.h>` (`__u8/__u16/__u32`)
- Assumes driver-specific headers define block type values and block payload structs.

### Integration role
This header is the generic ABI contract layer between ISP-aware userspace (e.g., camera stacks) and specific V4L2 ISP drivers:
- Userspace serializes selected ISP config blocks into one contiguous buffer.
- Driver interprets according to `version`, then walks block-by-block using `size/type/flags`.
- Enables extensibility without fixed monolithic structs.

### Risks / pitfalls
- Version handling ambiguity if implementations treat V0 and V1 differently despite spec saying identical.
- Unsafe parsing risk if driver does not validate:
  - `data_size` bounds,
  - each block `size` (non-zero, aligned/expected minimum),
  - cumulative size not exceeding buffer.
- Possible semantic conflict if both enable/disable flags are set simultaneously (policy must be driver-defined/validated).
- Driver flag namespace starts at bit 8; misuse of lower bits could collide with generic flags.

### Study notes
- This file provides framing, not concrete ISP algorithms/blocks; real meaning of `type` and payload layout lives in driver-specific headers/docs.
- Key mental model: TLV-like packed block stream with explicit size and per-block flags.
- For research follow-up, inspect driver-side parser code to confirm validation strategy and exact block registry.

