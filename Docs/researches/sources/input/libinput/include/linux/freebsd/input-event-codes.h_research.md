# Research: sources/input/libinput/include/linux/freebsd/input-event-codes.h

Source group: `group-022662-5ae9ac982892`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/libinput/include/linux/freebsd/input-event-codes.h`

**Purpose**
- Defines the numeric input event ABI constants (properties, event types, key/button codes, axes, switches, LEDs, repeat, sound).
- Serves as a pure macro header for both C and devicetree consumers (explicitly “comments and defines only”).

**Important symbols/configuration**
- Device properties: `INPUT_PROP_*` with `INPUT_PROP_MAX/CNT`.
- Event families: `EV_*`, `SYN_*`, `KEY_*`, `BTN_*`, `REL_*`, `ABS_*`, `SW_*`, `MSC_*`, `LED_*`, `REP_*`, `SND_*`, each with `*_MAX` and `*_CNT`.
- Many aliases map synonymous names to same value (example pattern: legacy/alternate labels).
- Reserved compatibility markers: `REL_RESERVED` and `ABS_RESERVED` are intentionally defined to preserve userspace interpretation.
- `KEY_MIN_INTERESTING`, `KEY_MAX`, `KEY_CNT` bound key-space expectations.

**Dependencies**
- No internal includes; this is the base constant layer.
- Included by `input.h` and expected by evdev/libinput-facing code.

**Integration role**
- Canonical numeric contract between kernel-style event producers and userspace parsers.
- Any consumer decoding `struct input_event { type, code, value }` depends on these exact values.

**Risks**
- ABI break risk if numbers are changed/reordered.
- Alias-heavy map can hide semantic differences during review.
- Adding new codes requires preserving ranges and `*_MAX/*_CNT` conventions.

**Study notes**
- Treat as immutable ABI table, not business logic.
- Focus on families + ranges, not memorizing every `KEY_*`.
- Pay attention to comments that define reserved/compat behavior and intended usage constraints.

---

### FILE: `sources/input/libinput/include/linux/freebsd/input.h`

**Purpose**
- Defines evdev-style UAPI data structures and ioctl interfaces for input devices, plus force-feedback protocol types.
- Bridges event codes (`input-event-codes.h`) with concrete userspace interaction (`read` events + `ioctl` control paths).

**Important symbols/configuration**
- Core event payload: `struct input_event` (`time`, `type`, `code`, `value`) and `EV_VERSION`.
- Device/query structs: `input_id`, `input_absinfo`, `input_keymap_entry`, `input_mask`.
- Ioctl surface: `EVIOCG*`/`EVIOCS*`, `EVIOCGBIT`, `EVIOCGABS/EVIOCSABS`, `EVIOCGMASK/EVIOCSMASK`, `EVIOCSCLOCKID`, grab/revoke, FF upload/delete/effect-count.
- Bus IDs: `BUS_*`; MT tool IDs: `MT_TOOL_*`.
- Force feedback model: `ff_replay`, `ff_trigger`, `ff_envelope`, effect-specific structs, `ff_effect` union, `FF_*` type/waveform/property constants.

**Dependencies**
- Userspace path includes FreeBSD headers: `<sys/time.h>`, `<sys/ioccom.h>`, `<sys/types.h>`.
- Requires `input-event-codes.h` for type/code namespaces.
- Uses ioctl construction macros (`_IOR`, `_IOW`, `_IOC`, `_IOWR`, `_IOWINT`) from system headers.

**Integration role**
- Primary ABI contract for libinput/evdev-compatible clients on this FreeBSD compatibility path.
- Governs capability discovery, keymap handling, multitouch slot access, event masking, and force-feedback control.

**Risks**
- Struct layout/time handling compatibility is critical (`struct timeval` path is hardwired by `#if 1` here).
- `input_mask.codes_ptr` is a userspace pointer encoded as `uint64_t`; 32/64-bit boundary handling must be correct.
- Ioctl number/shape drift from Linux expectations can break portability assumptions in consumers.

**Study notes**
- Read this as ABI spec: binary layout + ioctl contracts matter more than style.
- For debugging input issues, correlate three layers: event-code constants, `input_event` stream, then ioctl capability/state queries.
- FF support is substantial; clients often need only a subset (query caps before using advanced paths).

