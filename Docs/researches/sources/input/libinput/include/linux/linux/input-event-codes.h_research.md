# Research: sources/input/libinput/include/linux/linux/input-event-codes.h

Source group: `group-022663-6be94e41dc0a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libinput/include/linux/linux/input-event-codes.h`

**Purpose**
Defines Linux input UAPI numeric constants for event properties, event types, key/button codes, axes, switches, LEDs, repeat, and sound. This is the canonical code table shared between kernel and userspace.

**Important symbols/configuration**
- Device properties: `INPUT_PROP_*` (`POINTER`, `DIRECT`, `ACCELEROMETER`, etc.), plus `*_MAX`/`*_CNT`.
- Event families: `EV_*` (`EV_KEY`, `EV_ABS`, `EV_REL`, …), `EV_MAX`, `EV_CNT`.
- Synchronization: `SYN_*` (`SYN_REPORT`, `SYN_DROPPED`).
- Large key/button namespace: `KEY_*`, `BTN_*`, with extensive aliases (`KEY_SCREENLOCK` = `KEY_COFFEE`, `BTN_A` = `BTN_SOUTH`, etc.).
- Axis namespaces:
  - Relative: `REL_*` including reserved compatibility slot `REL_RESERVED`.
  - Absolute: `ABS_*`, multitouch `ABS_MT_*`, and `ABS_RESERVED`.
- Other event code sets: `SW_*`, `MSC_*`, `LED_*`, `REP_*`, `SND_*`.
- Range sentinels used for bitmaps and array sizing: `*_MAX`/`*_CNT` are ABI-significant.

**Dependencies**
- No functional dependencies; macro-only by design.
- Header note is critical: must remain “comments + defines” because it is also included by devicetree sources.

**Integration role**
Acts as the shared numeric contract used by:
- Kernel input drivers emitting events.
- Userspace consumers (libinput, evdev clients, compositors, tooling) decoding/encoding events.
- IOCTL bitmasks in `input.h` (`EVIOCGBIT`, mask sizing, etc.) via these constants.

**Risks**
- Any renumbering/reuse breaks userspace ABI.
- Alias misuse can cause semantic confusion in higher layers.
- Ignoring reserved codes (`REL_RESERVED`, `ABS_RESERVED`) can regress compatibility handling for older HID behaviors.
- Off-by-one errors around `*_MAX` vs `*_CNT` can break bitmap parsing.

**Study notes**
- Treat this file as an ABI registry, not logic.
- Focus on namespace grouping and ranges instead of memorizing all keycodes.
- For parser/tooling work, always derive buffer sizes from `*_CNT`, not hardcoded literals.


## `sources/input/libinput/include/linux/linux/input.h`

**Purpose**
Defines Linux input userspace ABI structures and ioctl interfaces (`/dev/input/event*`), including event records, device metadata, keymap handling, multitouch slot queries, per-fd event masks, and force-feedback effect upload/control.

**Important symbols/configuration**
- Core event payload: `struct input_event` with conditional timestamp layout:
  - `timeval` path vs `__sec/__usec` path depending on `__BITS_PER_LONG`, `__USE_TIME_BITS64`, and kernel/userspace context.
- Device/axis metadata:
  - `struct input_id`
  - `struct input_absinfo`
  - `struct input_keymap_entry` (`INPUT_KEYMAP_BY_INDEX`)
  - `struct input_mask` (for event filtering ioctls).
- IOCTL surface:
  - Discovery/state: `EVIOCGVERSION`, `EVIOCGID`, `EVIOCGNAME`, `EVIOCGBIT`, `EVIOCGABS`, `EVIOCGKEY`, etc.
  - Mutation/control: `EVIOCSREP`, `EVIOCSABS`, `EVIOCSKEYCODE_V2`, `EVIOCGRAB`, `EVIOCREVOKE`, `EVIOCSCLOCKID`.
  - Event mask API: `EVIOCGMASK`/`EVIOCSMASK` (per-client filtering semantics).
  - FF API: `EVIOCSFF`, `EVIOCRMFF`, `EVIOCGEFFECTS`.
- Bus and tool enums: `BUS_*`, `MT_TOOL_*`.
- Force-feedback structs and enums: `ff_*` types, `FF_*` constants, `FF_MAX_EFFECTS`.

**Dependencies**
- System headers: `<sys/time.h>`, `<sys/ioctl.h>`, `<sys/types.h>`, `<linux/types.h>`.
- Local dependency: `"input-event-codes.h"` for shared code constants and ranges.
- IOCTL macros `_IOR/_IOW/_IOC` from libc/kernel headers.

**Integration role**
- Primary ABI boundary between kernel input subsystem and userspace libraries/apps.
- libinput/evdev stacks rely on these structs/ioctls for capability probing, event decode, and optional device control.
- FF-capable apps use `ff_effect` upload/update/delete flows via ioctl.
- Per-fd filtering (`EVIOCSMASK`) enables selective event delivery without changing global device state.

**Risks**
- ABI/layout sensitivity:
  - Timestamp representation differences can cause incorrect parsing if build flags/time64 assumptions differ.
  - Pointer-bearing fields (`ff_periodic_effect.custom_data`, `input_mask.codes_ptr`) require careful userspace/kernel boundary handling.
- Event mask misuse may silently drop needed events.
- `EVIOCREVOKE`/device hot-unplug must be handled (ENODEV paths).
- FF ranges and semantics are partly device/driver-specific; unsupported effect types may fail despite compile-time availability.

**Study notes**
- Understand ioctl families by use-case: identify device, read capabilities, read events, optional control.
- Pay attention to comments documenting forward compatibility behavior (`EVIOCSMASK`) and failure modes.
- For portability audits, prioritize struct layout/time handling and 32/64-bit boundary behavior.

