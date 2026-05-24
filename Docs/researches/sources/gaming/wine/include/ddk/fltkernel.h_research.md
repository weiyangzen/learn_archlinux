# Research: sources/gaming/wine/include/ddk/fltkernel.h

Source group: `group-019973-9a44a0b7ca4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/include/ddk/bthguid.h`
- **Purpose:** Declares Bluetooth device property keys used by device-property APIs.
- **Important symbols/config:** `DEVPKEY_Bluetooth_DeviceAddress`, `...ClassOfDevice`, `...LastConnectedTime`, `...ServiceGUID` with explicit property types in comments.
- **Dependencies:** Requires `DEFINE_DEVPROPKEY` and DEVPROP infrastructure from broader Windows/Wine headers.
- **Integration role:** Shared constants for querying Bluetooth metadata on device nodes.
- **Risks/study notes:** Property IDs/GUID tuple must match Windows exactly; any mismatch breaks property lookups silently.

## FILE: `sources/gaming/wine/include/ddk/compstui.h`
- **Purpose:** Public constants/types/prototypes for Common Property Sheet UI (printer/property-sheet stack).
- **Important symbols/config:** Reason codes (`PROPSHEETUI_REASON_*`), CPS function indices (`CPSFUNC_*`), header flags (`PSUIHDRF_*`), extensive icon/string resource IDs, error codes (`ERR_CPSUI_*`), callback/data types (`PFNCOMPROPSHEET`, `PROPSHEETUI_INFO`), APIs `CommonPropertySheetUIA/W`.
- **Dependencies:** Win32 UI types (`HWND`, `HANDLE`, `LPARAM`, `LONG_PTR`) and ANSI/Unicode dual-entry pattern.
- **Integration role:** Contract between print UI clients and CPSUI host for page creation, result routing, and resource retrieval.
- **Risks/study notes:** Numeric IDs and callback signatures are ABI-critical; many constants imply high compatibility burden and low tolerance for off-by-one index errors.

## FILE: `sources/gaming/wine/include/ddk/csq.h`
- **Purpose:** Declares callback signatures for cancel-safe IRP queue integration.
- **Important symbols/config:** `PIO_CSQ_*` function pointer typedefs (`ACQUIRE_LOCK`, `RELEASE_LOCK`, `INSERT_IRP`, `PEEK_NEXT_IRP`, `REMOVE_IRP`, `COMPLETE_CANCELED_IRP`).
- **Dependencies:** Includes `ddk/ntddk.h` for kernel types (`PIRP`, `PKIRQL`, `KIRQL`).
- **Integration role:** Lets drivers provide locking/queue semantics used by CSQ helper logic.
- **Risks/study notes:** This header only provides callback types (no struct/function declarations here); implementation must enforce IRQL/locking correctness.

## FILE: `sources/gaming/wine/include/ddk/d3dkmthk.h`
- **Purpose:** Large user/kernel thunk API surface for WDDM/D3DKMT operations.
- **Important symbols/config:** Adapter/device open/close/create structs, allocation/resource/open/query structs, sync/keyed mutex structs, query enums (`KMTQUERYADAPTERINFOTYPE`, driver versions), statistics unions, escape codes including Wine-specific `D3DKMT_ESCAPE_*_WINE`, and many `D3DKMT*` function prototypes.
- **Dependencies:** `d3dukmdt.h`, `winternl.h`, and many graphics/DDI base types.
- **Integration role:** Central ABI for graphics runtime ↔ kernel-mode display driver interactions in Wine’s Windows compatibility layer.
- **Risks/study notes:** Extremely ABI-sensitive (bitfields, unions, reserved fields, versioned structs); even layout/packing drift can break drivers/runtime interop.

## FILE: `sources/gaming/wine/include/ddk/fltkernel.h`
- **Purpose:** Defines key minifilter manager types/callback contracts for filesystem filtering.
- **Important symbols/config:** Context flags/types, teardown/operation flags, `FLT_PARAMETERS` and `FLT_CALLBACK_DATA`, callback typedefs (`PFLT_PRE_OPERATION_CALLBACK`, etc.), registration structs (`FLT_CONTEXT_REGISTRATION`, `FLT_OPERATION_REGISTRATION`, `FLT_REGISTRATION`), and APIs `FltRegisterFilter`, `FltStartFiltering`, `FltUnregisterFilter`.
- **Dependencies:** Includes `ddk/ntifs.h`; relies on many kernel FS object types.
- **Integration role:** Primary interface for registering filter drivers and handling IRP/fast I/O paths.
- **Risks/study notes:** Massive unioned parameter surface is easy to misuse; callback return semantics directly affect I/O correctness and deadlock risk.

## FILE: `sources/gaming/wine/include/ddk/hidclass.h`
- **Purpose:** HID class-driver IOCTL/GUID definitions and basic transfer structures.
- **Important symbols/config:** `GUID_DEVINTERFACE_HID`, `HID_*_CTL_CODE` macros, `IOCTL_HID_*` command set, `HID_COLLECTION_INFORMATION`, `HID_XFER_PACKET`.
- **Dependencies:** Needs core IOCTL macros/types (`CTL_CODE`, device constants).
- **Integration role:** Shared contract for HID class device communication across kernel/user boundaries.
- **Risks/study notes:** IOCTL method/direction bits must match expected buffering semantics exactly.

## FILE: `sources/gaming/wine/include/ddk/hidpddi.h`
- **Purpose:** HID parser DDI structures for collection/report metadata extraction.
- **Important symbols/config:** `HIDP_COLLECTION_DESC`, `HIDP_REPORT_IDS`, `HIDP_DEVICE_DESC`, debug block `HIDP_GETCOLDESC_DBG`, APIs `HidP_GetCollectionDescription` / `HidP_FreeCollectionDescription`.
- **Dependencies:** `hidusage.h` and `ddk/hidpi.h`.
- **Integration role:** Converts raw HID report descriptors into parsed object model consumable by drivers.
- **Risks/study notes:** Allocation ownership is explicit (must free with companion API); parser output lengths drive downstream buffer sizing.

## FILE: `sources/gaming/wine/include/ddk/hidpi.h`
- **Purpose:** HID parser API and core capability/data structures.
- **Important symbols/config:** Report/caps structs (`HIDP_CAPS`, `HIDP_BUTTON_CAPS`, `HIDP_VALUE_CAPS`, `HIDP_DATA`, `HIDP_LINK_COLLECTION_NODE`), report types enum, many `HidP_*` getters/setters/translators, HIDP status code macros.
- **Dependencies:** Requires `USAGE`, NT types, preparsed-data abstraction.
- **Integration role:** Core library contract for interpreting and building HID reports.
- **Risks/study notes:** Buffer length and report-ID correctness are central; many APIs return HID-specific `NTSTATUS` codes that callers must handle precisely.

## FILE: `sources/gaming/wine/include/ddk/hidport.h`
- **Purpose:** HID port/minidriver registration and low-level HID descriptor/device types.
- **Important symbols/config:** `HID_MINIDRIVER_REGISTRATION`, `HidRegisterMinidriver`, `HID_DEVICE_EXTENSION`, `HID_DEVICE_ATTRIBUTES`, packed `HID_DESCRIPTOR`, HID string ID constants, HID port IOCTLs (`IOCTL_HID_GET_DEVICE_DESCRIPTOR`, etc.).
- **Dependencies:** Includes `ddk/hidclass.h`.
- **Integration role:** Entry contract for HID transport minidrivers integrating with HID class stack.
- **Risks/study notes:** `#pragma pack(push,1)` around `HID_DESCRIPTOR` is layout-critical for wire compatibility.

## FILE: `sources/gaming/wine/include/ddk/hidsdi.h`
- **Purpose:** User-mode HID support API declarations (`HidD_*` family).
- **Important symbols/config:** `HIDD_ATTRIBUTES`, feature/input/output report APIs, string retrieval APIs, preparsed-data acquire/free, GUID retrieval.
- **Dependencies:** Includes `hidusage.h` and `ddk/hidpi.h`; locally defines `NTSTATUS` if missing.
- **Integration role:** Convenience layer for applications/services talking to HID devices.
- **Risks/study notes:** Mixed boolean-return APIs hide detailed failure reason unless paired with additional error retrieval paths.

## FILE: `sources/gaming/wine/include/ddk/hidtypes.h`
- **Purpose:** Minimal HID auxiliary type declarations.
- **Important symbols/config:** `HID_STRING_TYPE` enum with `HID_STRING_INDEXED`.
- **Dependencies:** None beyond basic C types.
- **Integration role:** Lightweight shared enum for HID string handling categories.
- **Risks/study notes:** Tiny scope; main relevance is consistency with other HID headers.

## FILE: `sources/gaming/wine/include/ddk/mountmgr.h`
- **Purpose:** Mount Point Manager device names, IOCTLs, and data structures.
- **Important symbols/config:** `MOUNTMGR_DEVICE_NAME`, base IOCTL set (`CREATE_POINT`, `QUERY_POINTS`, etc.), mount point structs, helper macros `MOUNTMGR_IS_DRIVE_LETTER` / `MOUNTMGR_IS_VOLUME_NAME`; Wine-only extension block (`WINE_MOUNTMGR_EXTENSIONS`) adds Unix drive/shell-folder/credential/DHCP/symbol operations.
- **Dependencies:** Includes `ifdef.h`; relies on `CTL_CODE` and core NT types.
- **Integration role:** Volume-letter/mountpoint orchestration contract; Wine extensions bridge Unix-specific mapping logic.
- **Risks/study notes:** Offset/length-in-buffer struct patterns are error-prone; conditional Wine extensions can create portability divergence.

## FILE: `sources/gaming/wine/include/ddk/ndis.h`
- **Purpose:** Subset of NDIS protocol/packet/request definitions and registration APIs.
- **Important symbols/config:** `NDIS_PACKET`, `NDIS_REQUEST`, `NDIS_PROTOCOL_CHARACTERISTICS`, callback typedef matrix (open/close/send/receive/pnp), `NDIS_STATUS_FAILURE`, APIs `NdisAllocateMemoryWithTag`, `NdisAllocateSpinLock`, `NdisRegisterProtocol`, `NdisSystemProcessorCount`.
- **Dependencies:** Includes `ntddndis.h`; depends on kernel types (`MDL`, `KSPIN_LOCK`, `UNICODE_STRING`).
- **Integration role:** Base compatibility layer for network protocol drivers in Wine.
- **Risks/study notes:** Structure layout includes reserved arrays sized by pointer width; architecture differences can break binary expectations if misdeclared.

## FILE: `sources/gaming/wine/include/ddk/ntddcdvd.h`
- **Purpose:** DVD class IOCTLs and CSS/region/descriptor data structures.
- **Important symbols/config:** `IOCTL_DVD_*`, `DVD_KEY_TYPE`, packed copy-protection/session structs (`DVD_COPY_PROTECT_KEY`, `DVD_RPC_KEY`, `DVD_ASF`, `DVD_REGION`), `DVD_READ_STRUCTURE`, descriptor types.
- **Dependencies:** Uses storage/device constants and `C_ASSERT`.
- **Integration role:** Optical media control/data-path contract for DVD key exchange and metadata reads.
- **Risks/study notes:** Packed bitfields and fixed-size key payloads are protocol-critical; key/session semantics require strict sequence correctness.

## FILE: `sources/gaming/wine/include/ddk/ntddk.h`
- **Purpose:** Core kernel DDK surface (Wine variant), layering over `wdm.h`.
- **Important symbols/config:** System/config enums (`BUS_DATA_TYPE`, `CONFIGURATION_TYPE`), tree/table structs (`RTL_SPLAY_LINKS`, `RTL_GENERIC_TABLE`, `RTL_AVL_TABLE`), notify callback typedefs, process/image structs, many kernel utility prototypes (`Ps*`, `Io*`, `Rtl*`, `Ke*`, `Mm*`, etc.).
- **Dependencies:** Includes `ddk/wdm.h`, `excpt.h`, `ntstatus.h`.
- **Integration role:** Foundational include for many other DDK headers in this group.
- **Risks/study notes:** Broad API breadth means high compatibility surface; inline helpers/macros assume exact pointer and struct semantics.

## FILE: `sources/gaming/wine/include/ddk/ntddser.h`
- **Purpose:** Serial port IOCTL/control/status definitions.
- **Important symbols/config:** Extensive `IOCTL_SERIAL_*` list, serial config structs (`SERIAL_BAUD_RATE`, `SERIAL_HANDFLOW`, `SERIAL_TIMEOUTS`, `SERIAL_COMMPROP`, etc.), and many flag/bitmask constants for modem/flow/error/events.
- **Dependencies:** Standard device/IOCTL macros and NT scalar types.
- **Integration role:** Contract for serial class drivers and user/kernel control paths.
- **Risks/study notes:** Many overlapping bitmasks and legacy constants; invalid combinations are easy to produce without validation.

## FILE: `sources/gaming/wine/include/ddk/ntddtape.h`
- **Purpose:** Tape device IOCTL definitions.
- **Important symbols/config:** `IOCTL_TAPE_*` command set for erase/prepare/position/params/write marks/check status.
- **Dependencies:** Depends on device control macros/constants.
- **Integration role:** Minimal control contract for tape class interactions.
- **Risks/study notes:** Header is intentionally sparse (IOCTL-only here); implementation/structure details must be sourced elsewhere.

## FILE: `sources/gaming/wine/include/ddk/ntifs.h`
- **Purpose:** NT IFS/kernel FS support extensions on top of `ntddk.h`.
- **Important symbols/config:** FS filter callback data (`FS_FILTER_PARAMETERS`, `FS_FILTER_CALLBACK_DATA`, `FS_FILTER_CALLBACKS`), reparse point buffers (`REPARSE_DATA_BUFFER`, `REPARSE_GUID_DATA_BUFFER`), compression constants, and APIs (`FsRtlGetFileSize`, `IoGetAttachedDevice`, `Ob*`, `PsLookup*`, attach/detach process helpers).
- **Dependencies:** Includes `ntddk.h`.
- **Integration role:** Shared primitives for filesystem filters, reparse handling, and process/object lookups.
- **Risks/study notes:** Reparse structures use variable trailing buffers and offsets; strict bounds checking is mandatory.

## FILE: `sources/gaming/wine/include/ddk/usb.h`
- **Purpose:** USB driver URB model, function codes, statuses, and transfer structure definitions.
- **Important symbols/config:** `URB_FUNCTION_*` codes, `USBD_STATUS_*`, success/error macros (`USBD_SUCCESS`), pipe/interface/version structs, all major URB payload structs and `URB` union.
- **Dependencies:** Includes `ddk/usb200.h` (which chains to descriptor types), uses MDL and kernel types.
- **Integration role:** Core transport contract for USB stack requests in Wine.
- **Risks/study notes:** URB union/length/function fields are strict ABI; malformed lengths or wrong function-specific struct usage can corrupt processing.

## FILE: `sources/gaming/wine/include/ddk/usb100.h`
- **Purpose:** USB 1.0 descriptor type constants and packed descriptor structs.
- **Important symbols/config:** Device/config/interface/endpoint/string/common/hub descriptors, endpoint type masks.
- **Dependencies:** Basic Windows scalar types.
- **Integration role:** Fundamental USB descriptor schema used by higher USB headers/APIs.
- **Risks/study notes:** `#pragma pack(push,1)` ensures wire-format compatibility; any packing drift breaks descriptor parsing.

## FILE: `sources/gaming/wine/include/ddk/usb200.h`
- **Purpose:** USB 2.0 compatibility wrapper.
- **Important symbols/config:** Only includes `ddk/usb100.h`.
- **Dependencies:** `usb100.h`.
- **Integration role:** Versioned include path stability without duplicating definitions.
- **Risks/study notes:** No additional symbols; changes flow through included header.

## FILE: `sources/gaming/wine/include/ddk/usbdlib.h`
- **Purpose:** USBD helper API declarations for descriptor parsing and configuration request URB creation.
- **Important symbols/config:** `USBD_INTERFACE_LIST_ENTRY`, `USBD_CreateConfigurationRequest(Ex)`, `USBD_ParseDescriptors`, `USBD_ParseConfigurationDescriptor(Ex)`, `USBD_ValidateConfigurationDescriptor`, version query/get interface length helpers.
- **Dependencies:** Requires USB descriptor/URB/USBD types from other USB headers.
- **Integration role:** Utility layer simplifying common USB stack setup and descriptor traversal.
- **Risks/study notes:** Parsing helpers depend on caller-provided buffer boundaries; validation should precede complex traversal.

## FILE: `sources/gaming/wine/include/ddk/usbioctl.h`
- **Purpose:** Defines internal USB IOCTL for URB submission.
- **Important symbols/config:** `IOCTL_INTERNAL_USB_SUBMIT_URB` via `CTL_CODE(FILE_DEVICE_USB, USB_SUBMIT_URB, METHOD_NEITHER, FILE_ANY_ACCESS)`.
- **Dependencies:** Includes `ddk/usbiodef.h`.
- **Integration role:** Bridge constant used by internal USB stack/device-driver dispatch paths.
- **Risks/study notes:** `METHOD_NEITHER` requires careful pointer validation and context handling in drivers.

## FILE: `sources/gaming/wine/include/ddk/usbiodef.h`
- **Purpose:** Minimal USB IOCTL base constants.
- **Important symbols/config:** `USB_SUBMIT_URB` function code `0`, `FILE_DEVICE_USB` aliased to `FILE_DEVICE_UNKNOWN`.
- **Dependencies:** Needs core device-type constants/macros available from broader headers.
- **Integration role:** Shared low-level numeric definitions consumed by `usbioctl.h`.
- **Risks/study notes:** Very small header but central to IOCTL numeric stability across stack components.

