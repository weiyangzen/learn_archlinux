# Research: sources/multimedia/v4l-utils/contrib/freebsd/patches/v4l2-common-header.diff

Source group: `group-026249-5b552bd1afbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/v4l-utils/contrib/freebsd/patches/input-header.diff`
- **Purpose**: Makes `linux/input.h` consumable on FreeBSD by replacing Linux-only type/include assumptions with portable/freebsd-safe definitions.
- **Important symbols/configuration**:
  - Adds fallback integer typedefs (`__u64`, `__u32`, `__u16`, `__u8`, `__s64`, `__s32`, `__s16`, `__s8`) under `#ifndef HAVE_LINUX_INTEGER_TYPES`.
  - FreeBSD-specific compatibility macros: `__user`, `_IOC_READ`, `_IOC_WRITE`.
  - Conditional include: FreeBSD path avoids `<linux/types.h>`.
- **Dependencies**:
  - New: `<stdint.h>`, `<sys/time.h>`, `<sys/ioctl.h>`, `<sys/types.h>`.
  - Optional Linux path still depends on `<linux/types.h>` when not on FreeBSD.
- **Integration role**: Foundational compatibility layer for input/uinput APIs; enables other patched headers to compile without native Linux UAPI type headers.
- **Risks**:
  - Local redefinition of Linux-style integer aliases can drift from upstream expectations.
  - IOCTL semantic mapping (`IOC_OUT/IOC_IN`) assumes FreeBSD equivalents are behaviorally compatible.
  - Comment indicates transitional workaround; technical debt if never removed.
- **Study notes**:
  - Verify where `HAVE_LINUX_INTEGER_TYPES` is set in build system.
  - Check whether all consumers rely on `__user` annotation being a no-op.

### `sources/multimedia/v4l-utils/contrib/freebsd/patches/ivtv-header.diff`
- **Purpose**: Removes Linux type-header dependency in `ivtv.h` for FreeBSD builds.
- **Important symbols/configuration**:
  - Replaces `#include <linux/types.h>` with `<stdint.h>` and `<sys/types.h>`.
- **Dependencies**:
  - Keeps dependency on `<linux/videodev2.h>`, so compatibility still flows through V4L2 header patching.
- **Integration role**: Minimal patch to keep IVTV userspace API usable when Linux kernel type headers are unavailable.
- **Risks**:
  - If `ivtv.h` expects Linux-specific typedef names not supplied transitively, build breaks may still occur.
- **Study notes**:
  - Confirm `videodev2.h` patch provides all required `__u*`/`__s*` symbols for IVTV declarations.

### `sources/multimedia/v4l-utils/contrib/freebsd/patches/series`
- **Purpose**: Defines patch application order for FreeBSD portability patchset.
- **Important symbols/configuration**:
  - Ordered list:
    1. `input-header.diff`
    2. `uinput-header.diff`
    3. `ivtv-header.diff`
    4. `videodev2-header.diff`
    5. `v4l2-common-header.diff`
- **Dependencies**:
  - Ordering implies `uinput` depends on `input` changes; V4L2 family patches applied after core input/header adjustments.
- **Integration role**: Packaging/build-system control point (likely used by patch tooling) to ensure deterministic patch stacking.
- **Risks**:
  - Misordered or partial application can create include/type inconsistencies.
- **Study notes**:
  - Confirm packaging tool respects this file strictly (e.g., quilt/ports framework conventions).

### `sources/multimedia/v4l-utils/contrib/freebsd/patches/uinput-header.diff`
- **Purpose**: Simplifies `uinput.h` dependency chain to avoid direct Linux types include.
- **Important symbols/configuration**:
  - Removes `#include <linux/types.h>`.
  - Relies on `#include <linux/input.h>` for required type definitions.
- **Dependencies**:
  - Implicitly depends on `input-header.diff` to supply portable typedefs/macros.
- **Integration role**: Keeps uinput header aligned with the patched input header as single source of type compatibility.
- **Risks**:
  - Hidden dependency on include order; if `linux/input.h` is not patched/available, typedef failures can occur.
- **Study notes**:
  - Validate no uinput declarations need types absent from patched `input.h`.

### `sources/multimedia/v4l-utils/contrib/freebsd/patches/v4l2-common-header.diff`
- **Purpose**: Removes Linux-only type include from `v4l2-common.h`.
- **Important symbols/configuration**:
  - Replaces `<linux/types.h>` with `<sys/types.h>`.
- **Dependencies**:
  - Uses system types from BSD libc headers instead of Linux UAPI type header.
- **Integration role**: Part of V4L2 header portability cleanup; reduces direct Linux kernel header coupling.
- **Risks**:
  - If `v4l2-common.h` requires Linux alias typedefs (`__u32` etc.) not transitively provided, this patch alone is insufficient.
- **Study notes**:
  - Check actual symbol usage inside `v4l2-common.h` to ensure `sys/types.h` coverage is complete.

### `sources/multimedia/v4l-utils/contrib/freebsd/patches/videodev2-header.diff`
- **Purpose**: Ports `videodev2.h` for FreeBSD userspace by introducing portable type sources and conditional Linux-kernel includes.
- **Important symbols/configuration**:
  - Adds `<stdint.h>`, `<sys/types.h>`, `<sys/ioctl.h>`.
  - Adds same `HAVE_LINUX_INTEGER_TYPES` fallback typedef block as `input-header.diff`.
  - Gates Linux kernel-specific includes behind `#ifdef __KERNEL__` (`<linux/ioctl.h>`, `<linux/types.h>`).
- **Dependencies**:
  - Includes `<linux/v4l2-common.h>` and `<linux/v4l2-controls.h>`; depends on related FreeBSD patching for compatibility.
- **Integration role**: Central compatibility patch for V4L2 ABI structs/ioctls used by many multimedia tools; likely highest-impact header in this set.
- **Risks**:
  - Divergence from upstream UAPI header behavior if fallback typedefs/macros mismatch target platforms.
  - `__KERNEL__` guarding may hide declarations expected in some non-kernel build setups.
- **Study notes**:
  - Audit downstream compile units for reliance on kernel-only includes.
  - Compare with upstream `videodev2.h` revisions to detect obsolete workaround sections.

