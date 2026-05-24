## `sources/virtualization-containers/libvirt/src/vbox/vbox_CAPI_v7_0.h` (chunk `00001/00007`)

### Purpose
Generated C binding header for VirtualBox Main API (v7.0), vendored into libvirt’s VirtualBox driver with minimal local edits. This chunk establishes platform/ABI glue, base COM/XPCOM types, error codes, event/thread primitives, and the beginning of the large interface/enum surface used by callers.

### Important symbols and configuration
- Platform split:
  - `WIN32`: uses native COM headers (`ObjBase.h`, `oaidl.h`, `VirtualBox.h`), `BSTR`, COM-style helpers.
  - non-`WIN32`: uses XPCOM/NSPR-compatible typedefs and APIs (`PR*`, `nsresult`, `nsISupports`-style vtables).
- Export/import and ABI macros:
  - `VBOXCAPI_DECL`, `PR_EXPORT/PR_IMPORT`, `VBOX_EXTERN_CONST`, `VBOX_WINAPI`.
- Build-mode switches:
  - `IN_VBOXCAPI` controls internal C++ inclusion and symbol export behavior.
  - `VBOX_WITH_GLUE` toggles alternate vtable layout + convenience call macros.
  - `VBOX_WITH_XPCOM_NAMESPACE_CLEANUP` renames many `PR_*`/`PL_*` symbols to avoid namespace collisions.
- COM/XPCOM compatibility aliases:
  - `HRESULT -> nsresult`, `SUCCEEDED/FAILED`, `IUnknown/nsISupports`, `IErrorInfo/nsIException`.
- Core interface bases:
  - `nsISupports`, `nsIException`, `nsIStackFrame`, `nsIEventTarget`, `nsIEventQueue`.
- VirtualBox-specific error constants:
  - `VBOX_E_*` (e.g., `VBOX_E_OBJECT_NOT_FOUND`, `VBOX_E_INVALID_VM_STATE`, `VBOX_E_TIMEOUT`).
- Large enum block begins here:
  - VM/session/runtime (`MachineState`, `SessionState`, `CPUPropertyType`, `HWVirtExPropertyType`, etc.).
  - Device/network/storage/audio/input/event taxonomies.
  - Many enum IID strings + typedef aliases (`*_T` as `PRUint32`).

### Dependencies
- External headers/libraries:
  - Windows COM stack (`Windows.h`, `ObjBase.h`, `oaidl.h`) on Windows.
  - NSPR/XPCOM-like primitives on non-Windows (threads, monitors, event queues, nsresult model).
- Generated from VirtualBox XIDL (`VirtualBox.xidl`), so interface shapes and enum values are upstream-defined contracts.

### Integration role
- Serves as the canonical ABI contract for libvirt’s VirtualBox driver C-side bindings.
- Enables uniform caller code across COM (Windows) and XPCOM-like (non-Windows) builds via macros and typedef normalization.
- The forward declarations and vtables in this chunk start the object model used later by concrete VirtualBox interfaces (`IVirtualBoxErrorInfo`, `INATNetwork`, `IDHCP*`, etc.).

### Risks / gotchas
- File is generated and explicitly marked “do not edit/regenerate in libvirt context”; local manual changes are high-risk for ABI drift.
- Heavy macro indirection (`VBOX_WITH_GLUE`, platform switches) can change call-site semantics and struct layout expectations.
- Enum numeric values are protocol/ABI-significant; remapping or assumptions can break compatibility.
- Apparent generated typo in glue macros for `nsIStackFrame` (`GetLanguge` spelling) is a potential compile/runtime hazard if those macros are used directly.
- Chunk is partial (ends mid-`IDHCPIndividualConfig`), so full interface completeness and later method sets are not yet visible.

### Study notes
- Treat this header as schema, not implementation.
- For behavior, trace where libvirt wraps these vtables/macros in the `vbox` driver sources.
- When debugging, first confirm active compile path (`WIN32` vs non-`WIN32`, `VBOX_WITH_GLUE`, `IN_VBOXCAPI`).
- Keep a map of high-impact enums (`MachineState`, `VBoxEventType`, networking/DHCP enums) since they drive state/event handling logic.
