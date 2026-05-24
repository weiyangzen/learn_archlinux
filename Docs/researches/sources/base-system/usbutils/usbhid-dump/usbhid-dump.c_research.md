# Research: sources/base-system/usbutils/usbhid-dump/usbhid-dump.c

Source group: `group-009218-02fba0668611`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/usbutils/usbhid-dump/NEWS`
- **Purpose:** Change log for behavioral and compatibility changes across releases `1.0` to `1.4`.
- **Important history points:** Shift to dump-all default in `1.2`, device/interface filters added, stream timeout safety added, report descriptor retrieval fix in `1.4`.
- **Integration role:** Explains why current code emphasizes broad device scanning, timeout defaults, and HID descriptor-length handling.
- **Risks signaled by history:** Default “dump all” can detach active input devices; device-specific descriptor quirks required explicit fixes.
- **Study notes:** Useful for mapping code paths to regressions (especially descriptor retrieval and CLI parsing fixes).

## FILE: `sources/base-system/usbutils/usbhid-dump/README.md`
- **Purpose:** User-facing build/install/usage guide with warnings and examples.
- **Important symbols/config:** CLI flags (`--address`, `--model`, `--interface`, `--entity`, `--stream-timeout`, `--stream-paused`, `--stream-feedback`), default `--entity=descriptor`, timeout `60000ms`.
- **Dependencies:** `libusb 1.0`; optional `hidrd-convert`, `xxd`, shell pipeline tools for descriptor decoding.
- **Integration role:** Documents expected output format (`BUS:DEV:IFACE:ENTITY timestamp` + hex dump) and signal controls (`USR1/USR2`) that match `main`.
- **Risks:** Superuser + unfiltered scan can detach USB keyboard; stream mode can lock user interaction until timeout/termination.
- **Study notes:** README examples align directly with `dump()` output and parse helpers; good baseline for validating behavior.

## FILE: `sources/base-system/usbutils/usbhid-dump/dev.c`
- **Purpose:** Minimal wrapper for opening/closing a single `libusb_device` into `uhd_dev`.
- **Important symbols:** `uhd_dev_valid`, `uhd_dev_open`, `uhd_dev_close`.
- **Dependencies:** `libusb_open`, `libusb_close`, heap allocation.
- **Integration role:** Foundation used by device list builder before interface discovery.
- **Risks:** Hard failure on open error (caller decides policy); no richer metadata cached in `uhd_dev`.
- **Study notes:** `uhd_dev_open(..., pdev=NULL)` acts like probe-open-then-close utility pattern.

## FILE: `sources/base-system/usbutils/usbhid-dump/dev.h`
- **Purpose:** Public interface and struct for opened devices.
- **Important symbols/config:** `struct uhd_dev { next, handle }`; singly linked-list model.
- **Dependencies:** `stdbool.h`, `libusb.h`.
- **Integration role:** Shared type contract for `dev_list` and `iface` layers.
- **Risks:** No ownership/refcount semantics beyond manual close/free.
- **Study notes:** API is intentionally narrow; most behavior lives in list and interface modules.

## FILE: `sources/base-system/usbutils/usbhid-dump/dev_list.c`
- **Purpose:** Enumerate libusb devices, filter, open matching devices, return linked list.
- **Important symbols/config:** `uhd_dev_list_open`, wildcard constants (`UHD_*_ANY`), `UHD_DEV_LIST_FOR_EACH`.
- **Dependencies:** `libusb_get_device_list`, bus/address getters, device descriptor retrieval.
- **Integration role:** Entry pipeline from selection criteria (`bus/dev`, `vid/pid`) to open handles for interface scan.
- **Risks:** Any open/descriptor error aborts entire enumeration; partial matches are discarded on failure. List prepend reverses discovery order.
- **Study notes:** Cleanup logic is careful (`libusb_free_device_list`, close partial list); good template for resource unwinding.

## FILE: `sources/base-system/usbutils/usbhid-dump/dev_list.h`
- **Purpose:** Device-list API and iteration macro definitions.
- **Important symbols:** `uhd_dev_list_valid`, `uhd_dev_list_close`, `uhd_dev_list_open`, `UHD_DEV_LIST_FOR_EACH`.
- **Dependencies:** `dev.h`, fixed-width integer types.
- **Integration role:** Declares filtering API consumed by `run()` in `usbhid-dump.c`.
- **Risks:** Macro iteration assumes stable `next` pointers; caller must avoid mutation hazards.
- **Study notes:** Header docs define `0` as wildcard for device filters, matching CLI parsing behavior.

## FILE: `sources/base-system/usbutils/usbhid-dump/iface.c`
- **Purpose:** Manage HID interface objects and per-interface libusb operations.
- **Important symbols/config:** `uhd_iface_new/free`, detach/attach, claim/release, `set_idle`, `set_protocol`, `clear_halt`, state flags (`detached`, `claimed`, `submitted`).
- **Dependencies:** `libusb_control_transfer`, kernel-driver attach/detach APIs.
- **Integration role:** Encapsulates interface lifecycle used before descriptor/stream dumping.
- **Risks:** `LIBUSB_ERROR_PIPE` is intentionally ignored for unsupported HID requests; this improves compatibility but can hide capability issues. `submitted` flag is acknowledged as hackish for single-transfer assumption.
- **Study notes:** Address string fixed to `BBB:DDD:III` (`12` bytes incl. NUL), used consistently in error/output prefixes.

## FILE: `sources/base-system/usbutils/usbhid-dump/iface.h`
- **Purpose:** Interface struct and operation declarations.
- **Important symbols/config:** `struct uhd_iface` fields for endpoint address/max packet size/report descriptor length and runtime flags.
- **Dependencies:** `dev.h`, `stdint.h`, `libusb` types via transitive include.
- **Integration role:** Core shared type between interface discovery (`iface_list`) and runtime dumping (`usbhid-dump.c`).
- **Risks:** `submitted` state in core struct couples transport behavior to object model.
- **Study notes:** API docs explicitly call out tolerance for unsupported HID requests.

## FILE: `sources/base-system/usbutils/usbhid-dump/iface_list.c`
- **Purpose:** Build/filter/free linked list of HID interfaces from opened devices.
- **Important symbols/config:** `uhd_iface_list_new`, `uhd_iface_list_fltr_by_num`, HID descriptor parsing via `uhd_hid_descriptor*`, fallback `UHD_MAX_DESCRIPTOR_SIZE`.
- **Dependencies:** Active config descriptors from libusb; endpoint/interface descriptor scanning.
- **Integration role:** Converts generic opened devices into actionable interrupt-IN HID interfaces for dumping.
- **Risks:** Assumes `num_altsetting == 1`; skips interfaces with alternates. HID extra-descriptor parsing is pointer-heavy and endian-sensitive (`wDescriptorLength` read directly). First matching interrupt-IN endpoint only.
- **Study notes:** If HID descriptor parsing fails to find report length, defaults to max buffer; this aligns with NEWS fix context.

## FILE: `sources/base-system/usbutils/usbhid-dump/iface_list.h`
- **Purpose:** Interface-list API and helpers.
- **Important symbols:** `uhd_iface_list_empty`, `uhd_iface_list_len`, `uhd_iface_list_new`, `uhd_iface_list_fltr_by_num`, `UHD_IFACE_LIST_FOR_EACH`.
- **Dependencies:** `dev_list.h`, `iface.h`.
- **Integration role:** Contract used by main flow to discover and optionally restrict interfaces.
- **Risks:** Filter-by-number mutates/frees non-matching nodes in place; callers must not retain stale pointers.
- **Study notes:** `UHD_IFACE_NUM_ANY` contract (from `misc.h`) is central for optional filtering.

## FILE: `sources/base-system/usbutils/usbhid-dump/misc.h`
- **Purpose:** Shared constants and packed HID descriptor structs.
- **Important symbols/config:** `UHD_MAX_DESCRIPTOR_SIZE=4096`, `UHD_IO_TIMEOUT=1000`, wildcard constants, packed `uhd_hid_descriptor{,_extra}`.
- **Dependencies:** None beyond stdint; consumed widely.
- **Integration role:** Defines parsing and selection conventions used across device/interface modules and CLI.
- **Risks:** `#pragma pack(1)` + direct field reads assume expected layout and host endianness.
- **Study notes:** Wildcard values (`0` or `UINT8_MAX`) explain CLI “any” semantics.

## FILE: `sources/base-system/usbutils/usbhid-dump/usbhid-dump.c`
- **Purpose:** Main program: CLI parsing, signal handling, device/interface discovery, descriptor dump, async stream dump lifecycle.
- **Important symbols/config:** `run()`, `dump()`, `dump_iface_list_descriptor()`, `dump_iface_list_stream()` with libusb transfers/callback; globals `exit_signum`, `stream_paused`, `stream_feedback`; macros for guarded error/cleanup.
- **Dependencies:** `libusb`, POSIX signals, getopt, stdlib/string/ctype parsing.
- **Integration role:** Orchestrates all other modules end-to-end and restores interfaces on cleanup.
- **Risks:**  
  - CLI parse quirks: `parse_iface_num`/`parse_timeout` do not fully reject trailing garbage; `--entity=` empty string matches by `strncmp(..., strlen(optarg))`.  
  - In stream cancellation, code may intentionally leak transfer memory if still “submitted” to avoid corruption.  
  - Comment says “Make stdout buffered” but `setbuf(stdout, NULL)` makes it unbuffered.
- **Study notes:** Strong cleanup discipline (release/reattach interfaces, close devices, exit libusb). Stream callback resubmits on success, enabling continuous capture until signal/timeout/error.

