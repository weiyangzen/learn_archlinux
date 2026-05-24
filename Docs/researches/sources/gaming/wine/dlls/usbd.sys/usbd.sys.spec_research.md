# Research: sources/gaming/wine/dlls/usbd.sys/usbd.sys.spec

Source group: `group-019538-7c003f09cbf9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/usbd.sys/Makefile.in`
- **Purpose**: Build definition for Wine’s `usbd.sys` module (USB driver support DLL/driver shim).
- **Important configuration**
  - `MODULE = usbd.sys`: names the produced binary as a native-style system module.
  - `IMPORTLIB = usbd`: generates import library name used by linkers/consumers.
  - `IMPORTS = ntoskrnl`: depends on kernel exports (e.g., pool allocation APIs used in C code).
  - `EXTRADLLFLAGS = -Wl,--subsystem,native`: links as native subsystem, matching kernel/driver context expectations.
  - `SOURCES`: `usbd.c` and `usbd.sys.spec`.
- **Dependencies**: Wine build system + `ntoskrnl` import surface.
- **Integration role**: Wiring layer that turns implemented/stubbed USBD entry points into a loadable Wine module with expected binary identity.
- **Risks**
  - Native subsystem + kernel import assumptions can expose runtime incompatibilities if called from unexpected context.
  - Only two source inputs: behavior breadth is limited by many spec stubs.
- **Study notes**
  - This file confirms scope: mostly compatibility surface, not full USB stack implementation.
  - Pair with `usbd.sys.spec` to understand exported ABI completeness.

---

### `sources/gaming/wine/dlls/usbd.sys/usbd.c`
- **Purpose**: Partial implementation of Windows USBD helper APIs for descriptor parsing, URB construction, and minimal driver entry/version reporting.
- **Important symbols / behavior**
  - `USBD_CreateConfigurationRequest`:
    - Builds an interface list from config descriptors, delegates to `...RequestEx`, returns URB and size.
  - `USBD_CreateConfigurationRequestEx`:
    - Computes variable URB size based on interface/endpoint counts.
    - Fills `URB_SELECT_CONFIGURATION`, `USBD_INTERFACE_INFORMATION`, and per-pipe fields (packet size, endpoint, interval, type).
    - Updates caller `InterfaceList[i].Interface` pointers into URB.
  - `USBD_ParseDescriptors`:
    - Generic linear descriptor scanner by descriptor type from `StartPosition`.
  - `USBD_ParseConfigurationDescriptorEx` / `USBD_ParseConfigurationDescriptor`:
    - Interface descriptor lookup with optional wildcard filters (`-1`).
  - `USBD_ValidateConfigurationDescriptor`:
    - Marked `partial stub`; performs only coarse checks.
  - `USBD_GetInterfaceLength`:
    - Accumulates descriptor lengths until next interface descriptor or `BufferEnd`.
  - `USBD_GetUSBDIVersion`:
    - Hardcodes USBDI `0x300` and USB `0x200`.
  - `DriverEntry`:
    - Traces and returns success; no dispatch/init setup.
- **Dependencies**
  - WDM/DDK headers: `ddk/wdm.h`, `ddk/usb.h`, `ddk/usbdlib.h`.
  - Kernel-like alloc/free APIs: `ExAllocatePool`, `ExFreePool`.
  - Wine debug infra: `WINE_DEFAULT_DEBUG_CHANNEL`, `TRACE`, `FIXME`.
- **Integration role**
  - Acts as compatibility shim for drivers/components expecting core USBD helper routines, especially descriptor parsing and URB layout generation.
  - Not a full controller/stack implementation; enables partial functionality in Wine’s driver emulation environment.
- **Risks / correctness concerns**
  - **Descriptor traversal safety**: loops advance by `common->bLength` without explicit zero-length guard; malformed descriptors could risk non-termination/out-of-bounds behavior.
  - **Validation is shallow**: `USBD_ValidateConfigurationDescriptor` lacks deep structural checks (declared as partial stub).
  - **Potential size edge cases**:
    - `size += (interfaceCount - 1) * sizeof(...)` assumes at least one interface in list.
    - `(bNumEndpoints - 1)` math relies on descriptor values being sane.
  - **Behavioral fidelity**: hardcoded USBDI/USB versions and comments indicate known uncertainty vs real Windows behavior.
  - **DriverEntry minimalism**: no registration/dispatch setup, so module is mostly API-export provider.
- **Study notes**
  - Focus on how Wine models packed variable-length URBs and interface pipe arrays.
  - Compare exported helpers vs real Windows semantics when debugging driver compatibility issues.
  - `FIXME` and comments are strong indicators of intentionally incomplete emulation zones.

---

### `sources/gaming/wine/dlls/usbd.sys/usbd.sys.spec`
- **Purpose**: Export table/ABI contract for `usbd.sys`; maps callable entry points and marks unimplemented ones.
- **Important symbols/configuration**
  - Implemented exports include:
    - `USBD_CreateConfigurationRequest(Ex)`
    - `USBD_ParseConfigurationDescriptor(Ex)`
    - `USBD_ParseDescriptors`
    - `USBD_GetInterfaceLength`
    - `USBD_GetUSBDIVersion`
    - `USBD_ValidateConfigurationDescriptor`
  - Decorated alias exports (stdcall name-mangled forms) redirect to implemented functions, improving binary compatibility with callers expecting decorated names.
  - Many entries are `@ stub` (device lifecycle, controller registration, mutex/power/registry helpers, etc.).
- **Dependencies**: Tied directly to function implementations in `usbd.c`; unresolved behaviors deferred via stubs.
- **Integration role**
  - Defines what external modules can link/call.
  - Enables partial compatibility by exporting expected symbols even when behavior is not implemented.
- **Risks**
  - Large stub surface can cause runtime failures or no-op behavior in consumers requiring full USBD functionality.
  - ABI availability may mask functional absence, shifting failures to runtime path execution.
- **Study notes**
  - Treat this as the authoritative compatibility matrix for this module.
  - Prioritize stubbed exports by call frequency from target drivers when planning implementation work.

