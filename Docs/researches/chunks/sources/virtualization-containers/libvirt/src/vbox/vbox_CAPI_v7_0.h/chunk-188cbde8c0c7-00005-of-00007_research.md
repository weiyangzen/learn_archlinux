## `sources/virtualization-containers/libvirt/src/vbox/vbox_CAPI_v7_0.h` (chunk `00005/00007`)

### Purpose
This chunk is a generated VirtualBox C API header segment defining COM/XPCOM-style interfaces and call macros for device config, VM runtime config, extension packs, and a large event model. It is interface contract only (no implementation).

### Important symbols / configuration
- `VBOX_WITH_GLUE`: switches between two ABI layouts:
  - non-glue: `struct ..._vtbl *vtbl` with inherited vtbl embedding
  - glue: `CONST_VTBL struct ...Vtbl *lpVtbl` plus convenience macros (`IThing_GetX`, `IThing_put_X`, etc.)
- IID constants per interface (`..._IID_STR`, `..._IID`, `IID_I...`) are COM identity anchors.
- Core calling types: `nsresult`, `nsISupports`, `PRUint32/PRBool/PRUnichar`, `nsrefcnt`.
- Extensive `GetInternalAndReservedAttribute*` and `InternalAndReservedMethod*` slots indicate ABI forward-compat padding.

### Key interface groups in this chunk
- USB/audio/runtime config:
  - `IHostUSBDeviceFilter`, `IUSBProxyBackend`, `IAudioAdapter`, `IHostAudioDevice`, `IAudioSettings`
- Remote display and sharing:
  - `IVRDEServer`, `ISharedFolder`
- VM session/control and storage:
  - `ISession`, `IStorageController`
- Metrics/telemetry:
  - `IPerformanceMetric`, `IPerformanceCollector`
- NAT networking:
  - `INATEngine` (`SetNetworkSettings`, redirect add/remove, DNS knobs)
- Extension pack management:
  - `IExtPackPlugIn`, `IExtPackBase`, `IExtPack`, `IExtPackFile`, `IExtPackManager`
- Bandwidth and debug:
  - `IBandwidthGroup`, `IBandwidthControl`, `IGuestDebugControl`
- Client/event backbone:
  - `IVirtualBoxClient`, `IEventSource`, `IEventListener`, `IEvent`, `IReusableEvent`
- Event hierarchy (partial): machine/session/media/snapshot/input/clipboard/DnD/CPU/device change events, with many typed leaf interfaces.

### Dependencies and integration role
- Depends on VirtualBox COM/XPCOM type universe and interface graph (`IMachine`, `IConsole`, `IProgress`, `INetworkAdapter`, `IMedium`, etc.).
- libvirt’s VirtualBox driver uses these definitions as compile-time ABI contracts to invoke host VirtualBox APIs via vtable function pointers.
- Event interfaces are central for async state propagation; configuration interfaces map to VM XML/device operations.

### Risks / caveats
- ABI fragility: wrong `VBOX_WITH_GLUE` mode or structure layout mismatch can break calls at runtime.
- String/memory ownership is non-obvious (`PRUnichar**`, arrays of interface pointers); leak/UAF risk if caller conventions are wrong.
- Enum-heavy `PRUint32` fields (state/type/mode) are weakly typed in C wrappers; invalid values can pass compile-time checks.
- Generated naming quirks/typos exist (`GetMachinId`, `progess`), so wrappers should follow exact exported signatures, not “corrected” names.
- Partial chunk ends mid-interface (`IGuestMultiTouchEvent`), so full event set/details are incomplete here.

### Study notes
- Treat this header as IDL output: read inheritance chains first (`IEvent` → specialized events) to understand data access.
- For practical work, pair each interface with where libvirt actually consumes it; many methods are reserved/no-op for callers.
- Build a small map of “config plane” interfaces (NAT/audio/storage/VRDE) vs “notification plane” (`IEventSource` + event leaves) to speed debugging.
