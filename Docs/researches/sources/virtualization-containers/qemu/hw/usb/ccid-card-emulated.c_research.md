# Research: sources/virtualization-containers/qemu/hw/usb/ccid-card-emulated.c

Source group: `group-036337-1197f9c0052f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/usb/Kconfig`
- **Purpose:** Build-time feature graph for QEMU USB host controllers and USB device classes.
- **Key symbols/config:** `USB` root bool; controller toggles (`USB_UHCI/OHCI/EHCI/XHCI`, `*_PCI`, `*_SYSBUS`, `USB_DWC2/DWC3`, `USB_CHIPIDEA`); device-class toggles (`USB_HID`, `USB_AUDIO`, `USB_STORAGE_*`, `USB_SMARTCARD`, `USB_CANOKEY`, etc.).
- **Dependencies/selects:** Heavy use of `select` to pull base features (`USB`, `SCSI`, `REGISTER`) and bus/platform gates (`depends on PCI`).
- **Integration role:** Governs whether real implementations (vs stubs) are compiled and whether module types with `module_kconfig(USB)` can load.
- **Risks:** `select` can force-enable lower layers unexpectedly; default-`y` options may broaden attack/test surface unless trimmed in build configs.
- **Study notes:** Track symbols referenced by `module_kconfig(...)` in device files to map runtime availability.

## `sources/virtualization-containers/qemu/hw/usb/bus-stub.c`
- **Purpose:** Fallback implementation when USB support is not built.
- **Important symbols:** `usbdevice_create()` and `qmp_x_query_usb()` return errors/null.
- **Dependencies:** QMP/error infra (`qapi`, `error_setg`, `error_report`), monitor/system headers.
- **Integration role:** Keeps CLI/QMP entry points linkable even without USB core.
- **Risks:** User-facing behavior is hard failure at runtime; callers must handle `NULL`.
- **Study notes:** Pair with Kconfig to understand when this file is selected.

## `sources/virtualization-containers/qemu/hw/usb/bus.c`
- **Purpose:** Core USB bus/device object model glue: bus registration, port allocation, attach/detach, legacy `-usbdevice`, QMP listing.
- **Important symbols/config:** `TYPE_USB_BUS`, `TYPE_USB_DEVICE`; `usb_props` (`port`, `serial`, `msos-desc`, `pcap`); `vmstate_usb_device`; global `busses` list and `legacy_usb_factory`.
- **Dependencies:** QOM/qdev bus APIs, migration VMState, monitor/QMP, tracing, USB core helpers.
- **Integration role:** Central coordinator between host controllers, USB devices, hotplug, migration, and monitor observability.
- **Risks:** Auto-hub insertion in `usb_claim_port()` is convenient but implicit; port claim/release sequencing is assertion-heavy; pcap open failure triggers unwind paths that must stay correct.
- **Study notes:** Good entry point for lifecycle flow: realize -> claim port -> device realize -> attach -> packet path via `core.c`.

## `sources/virtualization-containers/qemu/hw/usb/canokey.c`
- **Purpose:** QEMU USB device wrapper for CanoKey emulation via external `libcanokey-qemu`.
- **Important symbols/config:** `TYPE_CANOKEY`; vendor/product IDs; endpoint state machine (`CANOKEY_EP_IN_*`); `file=` property required.
- **Dependencies:** External API (`canokey-qemu.h`), USB descriptor helpers (`desc.h`), USB packet path callbacks.
- **Integration role:** Bridges lib-side emulation loop (`canokey_emu_*`) with QEMU control/data tokens and wakeups.
- **Risks:** `memcpy` into `ep_in` accumulators lacks explicit bound checks in this file; several CTAPHID-specific quirks alter normal flow and may affect control/CCID behavior.
- **Study notes:** Read with `canokey.h` first; then follow control vs bulk/interrupt paths (`canokey_handle_control`, `canokey_handle_data`).

## `sources/virtualization-containers/qemu/hw/usb/canokey.h`
- **Purpose:** State definition for CanoKey USB device.
- **Important symbols/config:** `TYPE_CANOKEY`; `CANOKEY_EP_NUM=3`; `CANOKEY_EP_IN_BUFFER_SIZE=2048`; `CanoKeyEPState`; `file` property.
- **Dependencies:** USB base type (`USBDevice` via qdev/usb headers).
- **Integration role:** Shared contract between CanoKey device callbacks and lib bridge functions.
- **Risks:** Fixed-size endpoint buffers make length discipline critical.
- **Study notes:** Comments explain `ep_in_size` vs `ep_in_pos`, which is key to understanding segmented IN transfers.

## `sources/virtualization-containers/qemu/hw/usb/ccid-card-emulated.c`
- **Purpose:** Emulated smartcard backend for CCID using libcacard virtual reader/cert options.
- **Important symbols/config:** `TYPE_EMULATED_CCID`; backends `nss-emulated` and `certificates`; threads `event_thread`/`handle_apdu_thread`; event queues + notifier.
- **Dependencies:** `libcacard`, QEMU thread/mutex/cond/notifier primitives, CCID API (`ccid.h`).
- **Integration role:** Converts guest APDUs to libcacard operations and converts reader/card events back to CCID guest-visible state.
- **Risks:** Multi-threaded queues/locks are correctness-sensitive; backend init is process-global-ish (`wrap_vcard_emul_init` static state) and warns mixed modes unsupported.
- **Study notes:** Map flow by event types (`EMUL_*`) and where they cross thread boundaries.

## `sources/virtualization-containers/qemu/hw/usb/ccid-card-passthru.c`
- **Purpose:** CCID backend that tunnels APDU/events over a chardev using VSCard protocol.
- **Important symbols/config:** `TYPE_CCID_PASSTHRU`; `PassthruState` input reassembly buffer (`64KiB`); `chardev` and `debug` properties; VMState for migration.
- **Dependencies:** libcacard protocol structs/enums, chardev frontend, CCID API.
- **Integration role:** Allows external smartcard service/process to back guest CCID device.
- **Risks:** `qemu_chr_fe_write_all()` is explicitly blocking (TODO in code); malformed/oversized framed input drops connection.
- **Study notes:** Protocol decode loop (`ccid_card_vscard_read`) is the key parser/state machine.

## `sources/virtualization-containers/qemu/hw/usb/ccid.h`
- **Purpose:** Common interface between USB CCID reader and pluggable card backends.
- **Important symbols/config:** `TYPE_CCID_CARD`; `CCIDCardClass` callbacks (`get_atr`, `apdu_from_guest`, `realize`, `unrealize`); helper APIs to signal insert/remove/error/APDU.
- **Dependencies:** QOM/device base types.
- **Integration role:** Decouples CCID transport device from backend implementation (`emulated`, `passthru`, etc.).
- **Risks:** Backend implementations must honor callback contract and threading expectations.
- **Study notes:** Treat this as the backend ABI.

## `sources/virtualization-containers/qemu/hw/usb/chipidea.c`
- **Purpose:** Chipidea USB block model built as a `TYPE_SYS_BUS_EHCI` derivative with extra register windows.
- **Important symbols/config:** `TYPE_CHIPIDEA`; extra regions `.misc`, `.endpoints`, `.dc`; EHCI offsets (`capsbase=0x100`, `opregbase=0x140`).
- **Dependencies:** SysBus EHCI framework, memory region APIs.
- **Integration role:** Reuses EHCI core while exposing Chipidea-specific register layout enough for guest drivers.
- **Risks:** Many read/write handlers are stubs (mostly return 0 / ignore writes), so software depending on richer device-side behavior may fail.
- **Study notes:** Compare reported registers (`DCIVERSION`, `DCCPARAMS`) with real hardware expectations.

## `sources/virtualization-containers/qemu/hw/usb/combined-packet.c`
- **Purpose:** Combines split IN packets to enable endpoint input pipelining while preserving completion semantics.
- **Important symbols/config:** `USBCombinedPacket`; `usb_ep_combine_input_packets`; `usb_combined_input_packet_complete`; cancel/remove helpers.
- **Dependencies:** USB packet queue model, QEMUIOVector concat/copy, endpoint `pipeline` behavior.
- **Integration role:** Performance/ordering layer on top of core packet engine for large pipelined IN transfers.
- **Risks:** Lifetime is delicate (`combined` freed when last packet removed); correctness depends on strict queue/state invariants.
- **Study notes:** Follow state transitions for first vs trailing packets and short packet handling.

## `sources/virtualization-containers/qemu/hw/usb/core.c`
- **Purpose:** USB transport core: attach/detach/reset, control transfer state machine, packet queueing, async completion/cancel, endpoint metadata.
- **Important symbols/config:** setup states (`SETUP/ACK/DATA/PARAM`), `usb_handle_packet`, `usb_packet_complete`, `usb_cancel_packet`, endpoint init/setters.
- **Dependencies:** USB device class callbacks from `bus.c`/device models; tracing; iovec utilities.
- **Integration role:** Main execution engine every USB device model relies on.
- **Risks:** Assertion-heavy invariants can hard-fail on bad device behavior; async + pipeline interactions are complex and easy to regress.
- **Study notes:** Trace a full EP0 control transfer here before debugging device-specific control handlers.

## `sources/virtualization-containers/qemu/hw/usb/desc-msos.c`
- **Purpose:** Builds Microsoft OS compatibility/property descriptors (vendor request `'Q'`) for Windows driver binding/registry hints.
- **Important symbols/config:** compat index `0x0004`, property index `0x0005`; properties include `CompatibleID`, `Label`, `SelectiveSuspendEnabled`.
- **Dependencies:** `USBDescMSOS` metadata in `desc.h`, endian helpers, USB control path caller.
- **Integration role:** Optional descriptor extension used when `msos-desc` flag is enabled.
- **Risks:** Manual binary layout/length arithmetic is error-prone; fixed temporary buffer (4096) assumes descriptor data remains small.
- **Study notes:** Cross-check with `desc.c` vendor request handling and per-device `desc->msos` population.

## `sources/virtualization-containers/qemu/hw/usb/desc.c`
- **Purpose:** Descriptor serialization + standard USB request handling for devices that use generic descriptor emulation.
- **Important symbols/config:** builders for device/config/interface/endpoint/BOS/MSOS; runtime functions `usb_desc_init`, `usb_desc_handle_control`, `usb_desc_set_config/interface`.
- **Dependencies:** Descriptor data structures from `desc.h`, USB core callbacks (`usb_device_set_interface`), tracing.
- **Integration role:** Shared protocol layer used by many USB device models (`hid`, `audio`, `hub`, etc.).
- **Risks:** `usb_desc_set_config()` logic looks suspicious (loop/return condition likely prevents proper invalid-config rejection); descriptor correctness depends on many hand-built fields.
- **Study notes:** This is the canonical place for standard request behavior; device models usually delegate here first.

## `sources/virtualization-containers/qemu/hw/usb/desc.h`
- **Purpose:** Descriptor schema and helper API declarations for USB descriptor generation/handling.
- **Important symbols/config:** packed `USBDescriptor` union layouts; `USBDesc*` model structs; `USBDescMSOS`; flags (`USB_DESC_FLAG_SUPER`); helper prototypes.
- **Dependencies:** USB core types and `<wchar.h>`.
- **Integration role:** Shared type contract across descriptor producer/consumer code.
- **Risks:** Packed binary structs and manual byte fields are sensitive to misuse; callers must enforce size bounds.
- **Study notes:** Keep handy when decoding static descriptor tables in device files.

## `sources/virtualization-containers/qemu/hw/usb/dev-audio.c`
- **Purpose:** Emulated USB Audio Class output device (stereo or multichannel) wired to QEMU audio backend.
- **Important symbols/config:** `TYPE_USB_AUDIO`; descriptor sets (`desc_audio`, `desc_audio_multi`); altsettings (`OFF`, `STEREO`, `5.1`, `7.1`); properties `audio`, `debug`, `buffer`, `multi`.
- **Dependencies:** USB descriptor/control helpers, QEMU audio backend APIs, VMState (marked unmigratable).
- **Integration role:** Guest USB audio sink endpoint -> ring buffer -> host audio output voice.
- **Risks:** Device is `unmigratable`; fixed 48kHz/16-bit assumptions; buffer sizing and overrun behavior can drop data.
- **Study notes:** Focus on `usb_audio_set_output_altset`, `streambuf_*`, and class-specific volume/mute control mapping.

## `sources/virtualization-containers/qemu/hw/usb/dev-hid.c`
- **Purpose:** USB HID mouse/tablet/keyboard implementations with USB1/USB2 descriptor variants.
- **Important symbols/config:** `TYPE_USB_HID` abstract + concrete `usb-mouse`, `usb-tablet`, `usb-kbd`; HID report descriptors; property `usb_version` (+ display/head binding where relevant).
- **Dependencies:** HID core (`hw/input/hid.h`), USB descriptor helpers, input console binding.
- **Integration role:** Bridges QEMU input events to USB interrupt IN reports; handles HID class control requests.
- **Risks:** Event-driven NAK behavior is normal but timing-sensitive; wrong `usb_version` property errors out at realize.
- **Study notes:** Use this file to understand how USB class-specific requests layer on top of `usb_desc_handle_control`.

## `sources/virtualization-containers/qemu/hw/usb/dev-hub.c`
- **Purpose:** Emulated USB hub with per-port status/change bits, control requests, and downstream port management.
- **Important symbols/config:** `TYPE_USB_HUB`; `USBHubPort` status/change fields; properties `ports` (1..8), `port-power`; hub descriptor synthesis.
- **Dependencies:** USB core/desc helpers, timers, VMState, port ops callbacks (`attach/detach/wakeup/complete`).
- **Integration role:** Fan-out bridge in USB topology; propagates downstream device attach/reset state to upstream controller/guest.
- **Risks:** Downstream speed mask is low/full only; no USB2 split transaction implementation (explicitly noted); hub-chain depth capped at 5.
- **Study notes:** Control request handling (`GetPortStatus`, `Set/ClearPortFeature`) mirrors USB hub spec behavior and is useful for protocol debugging.

