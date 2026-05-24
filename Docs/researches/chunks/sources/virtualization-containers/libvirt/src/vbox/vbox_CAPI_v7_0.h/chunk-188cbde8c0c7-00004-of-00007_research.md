## CHUNK: `sources/virtualization-containers/libvirt/src/vbox/vbox_CAPI_v7_0.h` (786432–1048576)

**Purpose**
- This chunk defines a large mid-file slice of the VirtualBox 7.0 C API ABI surface used by libvirt’s VirtualBox backend.
- It is interface-definition code (not implementation): COM/XPCOM-style `interface` structs, vtables, IIDs, and call macros.

**Important symbols / configuration**
- Dual ABI layout controlled by `VBOX_WITH_GLUE`:
  - `*_vtbl` style (non-glue).
  - `*Vtbl` + `lpVtbl` + convenience macros (glue mode).
- Common COM patterns: `QueryInterface`, `AddRef`, `Release`, `nsresult`, `nsIID`, `PRUnichar`, `PRUint32`, etc.
- IID constants for every interface (`*_IID_STR`, `*_IID`, `IID_*` extern).
- Heavy use of `GetInternalAndReservedAttribute*` / `InternalAndReservedMethod*` placeholders for binary compatibility.

**Major interface groups in this chunk**
- Guest/guest-control: `IGuestFile`, `IFsInfo`, `IFsObjInfo`, `IGuestFsInfo`, `IGuestFsObjInfo`, `IGuest`.
- Async/progress: `IProgress`.
- VM state/storage: `ISnapshot`, `IMediumAttachment`, `IMedium`, `IMediumFormat`, `IMediumIO`, `IToken`, `IDataStream`.
- Input/display: `IKeyboard`, `IMousePointerShape`, `IMouse`, `IDisplaySourceBitmap`, `IFramebuffer`, `IFramebufferOverlay`, `IGuestScreenInfo`, `IDisplay`.
- Device config: `INetworkAdapter`, `ISerialPort`, `IParallelPort`.
- Debugging: `IMachineDebugger`.
- USB stack: `IUSBDeviceFilters`, `IUSBController`, `IUSBDevice`, `IUSBDeviceFilter`, start of `IHostUSBDevice`.

**Dependencies**
- Depends on many other COM interfaces referenced as parameters/returns: e.g. `IEventSource`, `IGuestSession`, `IAdditionsFacility`, `IMachine`, `IBandwidthGroup`, `IVFSExplorer`, `INATEngine`, `IUSBDeviceFilter`.
- Requires strict ABI agreement with VirtualBox SDK headers/runtime.

**Integration role**
- Acts as the contract layer enabling libvirt’s VirtualBox driver to invoke guest operations, medium lifecycle, display/input control, networking, serial/parallel, USB filtering, and debugger hooks via COM method dispatch.

**Risks**
- ABI/version drift risk is high: reordered/changed vtable entries would break calls.
- Memory ownership complexity (`**`, `***`, array out-params) can cause leaks or invalid frees if caller rules are wrong.
- Wide-string and integer-width handling (`PRUnichar`, `PRInt64`, `PRUint32`) must match exactly across toolchains.
- Some methods are sensitive/powerful (`SetCredentials`, `ReadPhysicalMemory`, `WriteVirtualMemory`, storage encryption ops), so misuse can create security and stability issues.
- Macro wrappers can obscure true signatures and make debugging call mismatches harder.

**Study notes**
- Treat this file as generated ABI metadata; prioritize tracing where libvirt actually consumes these interfaces.
- For practical understanding, group by subsystem (guest control, storage, display, devices, debugger) rather than reading sequentially.
- In later chunks, verify continuity of unfinished interfaces (e.g., `IHostUSBDevice`) and whether additional version-guarded differences appear.
