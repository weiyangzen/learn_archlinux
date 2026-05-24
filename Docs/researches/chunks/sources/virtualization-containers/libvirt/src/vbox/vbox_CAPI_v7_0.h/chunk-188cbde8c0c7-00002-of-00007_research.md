## `sources/virtualization-containers/libvirt/src/vbox/vbox_CAPI_v7_0.h` (chunk `188cbde8c0c7-00002-of-00007`)

### Purpose
This chunk is generated VirtualBox 7.0 C API surface (COM/XPCOM style) used by libvirt’s VirtualBox driver. It defines interface IDs, vtables, and call macros for core VM management, appliance import/export, unattended install, firmware/security, PCI, recording, and remote display info.

### Important symbols/configuration
- `VBOX_WITH_GLUE` switch:
  - `#ifndef VBOX_WITH_GLUE`: vtable structs embed `nsISupports_vtbl`.
  - `#else`: explicit `QueryInterface/AddRef/Release` and `lpVtbl` call macros.
- IID constants for each interface (`*_IID_STR`, `*_IID`, `VBOX_EXTERN_CONST(nsIID, IID_...)`).
- Major interfaces in this chunk:
  - `IVirtualBox`: top-level object model and object creation (`CreateMachine`, `OpenMachine`, `CreateAppliance`, `CreateUnattendedInstaller`, network objects, firmware checks).
  - `IMachine`: very large per-VM control plane (hardware config, storage/network attach, snapshots, encryption, launch/save/clone/move, guest properties, logs).
  - Supporting configuration/feature interfaces: `IGraphicsAdapter`, `IBIOSSettings`, `ITrustedPlatformModule`, `INvramStore`, `IUefiVariableStore`, `IRecordingSettings`, `IRecordingScreenSettings`, `IPCIAddress`, `IPCIDeviceAttachment`, `IEmulatedUSB`, `IVRDEServerInfo`.
  - Import/export path: `IAppliance`, `IVirtualSystemDescription`, `IVFSExplorer`, `ICertificate`.
  - Unattended install path: `IUnattended` with many getter/setter properties and staged methods (`DetectIsoOS`, `Prepare`, `ConstructMedia`, `ReconfigureVM`, `Done`).
- Repeated `GetInternalAndReservedAttribute*` / `InternalAndReservedMethod*` slots indicate ABI reservation.

### Dependencies
- XPCOM/NSPR types and COM patterns: `nsresult`, `nsrefcnt`, `nsID/nsIID`, `PRUnichar`, `PRBool`, `PRUint32`, pointer-to-array conventions.
- Heavy cross-interface coupling via forward-declared VirtualBox objects (`IHost`, `IMedium`, `IProgress`, `ISession`, etc.).

### Integration role
- Acts as the ABI contract layer for libvirt’s VirtualBox backend: wrappers call these macros/functions instead of C++ APIs.
- `IVirtualBox` + `IMachine` form the primary orchestration path; other interfaces are sub-objects returned by getters for specialized domains (UEFI vars, recording, PCI passthrough, appliances).

### Risks
- ABI fragility: vtable order/signatures must exactly match VirtualBox 7.0.
- Memory-management hazards: many out-params with `***`/`**` arrays and binary buffers require correct allocation/free conventions.
- Encoding/secret handling risks: `PRUnichar*` strings include passwords/keys/product keys and must be handled safely.
- API drift risk: this is version-pinned (`v7_0`); mixing with different VBox runtime headers/binaries can break.
- Partial chunk: ends mid-`IVRDEServerInfo` macro region; full behavior requires neighboring chunks.

### Study notes
- Trace key workflows through interface boundaries:
  - VM lifecycle: `IVirtualBox::Create/Open/RegisterMachine` -> `IMachine::*` config -> `LockMachine/LaunchVMProcess/SaveSettings`.
  - Appliance flow: `CreateAppliance` -> `IAppliance::Read/Interpret/ImportMachines` and `IMachine::ExportTo`.
  - Secure boot flow: `INvramStore::GetUefiVariableStore` -> `IUefiVariableStore` key/signature enrollment methods.
- For implementation review, prioritize wrappers around:
  - `IMachine` (largest error surface),
  - array/buffer-returning APIs,
  - methods carrying credentials or key material.
