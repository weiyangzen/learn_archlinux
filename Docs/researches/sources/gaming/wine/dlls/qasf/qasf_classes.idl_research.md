# Research: sources/gaming/wine/dlls/qasf/qasf_classes.idl

Source group: `group-019341-c3c4e8310ff2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/qasf/Makefile.in`
- **Purpose:** Build recipe for `qasf.dll` (Wine DirectShow ASF-related filters).
- **Important config/symbols:** `MODULE = qasf.dll`, `VER_PRODUCTVERSION = 9,0,0,4503`, and `SOURCES` includes `asfreader.c`, `dmowrapper.c`, `qasf_classes.idl`, `qasf_main.c`.
- **Dependencies:** Links against `strmbase`, `dmoguids`, `strmiids`, `uuid`, `ole32`, `oleaut32`, `wmvcore`, `msvcrt`.
- **Integration role:** Declares that this DLL sits at the intersection of DirectShow base classes (`strmbase`) and Windows Media reader/DMO APIs (`wmvcore`, DMO GUID/interface libs).
- **Risks:** Dependency drift can break ABI/runtime behavior if `wmvcore` or DirectShow-related imports change.
- **Study notes:** Use this file first to map component boundaries and external linkage expectations.

## FILE: `sources/gaming/wine/dlls/qasf/asfreader.c`
- **Purpose:** Implements `WMAsfReader` DirectShow source filter backed by `IWMReader` (ASF/WM media ingestion).
- **Important symbols/configuration:**  
  - `struct asf_reader`, `struct asf_stream`, `struct asf_callback`, local `struct buffer` (`INSSBuffer` wrapper over `IMediaSample`).  
  - `filter_ops`/`source_ops` drive strmbase lifecycle and pin behavior.  
  - `IFileSourceFilter` (`file_source_vtbl`) for `Load/GetCurFile`.  
  - Reader callback handles `WMT_OPENED`, `WMT_STARTED`, `WMT_STOPPED`, `WMT_END_OF_STREAMING`.
- **Dependencies:** `wine/strmbase` framework, DirectShow pins/allocators/samples, Windows Media SDK interfaces (`IWMReader*`, `IWMOutputMediaProps`, `IWMHeaderInfo`, `INSSBuffer`), synchronization (`CRITICAL_SECTION`, condition variable).
- **Integration role:** Converts asynchronous WM Reader output into push-based DirectShow samples and propagates seek/flush/segment control downstream.
- **Risks:**  
  - `file_source_Load()` returns `S_OK` even if `IWMReader_Open()` fails (`hr` is logged but not returned).  
  - In `media_seeking_ChangeCurrent()`, flush loops check `stream->source.pin.peer` while iterating `i`; this appears to gate all flush calls on the current stream’s connection state.  
  - Several seeking/advanced callback methods are stubs (`FIXME`/`E_NOTIMPL`), so behavior can diverge from native in complex graphs.  
  - Fixed max streams (`streams[16]`) truncates larger files.
- **Study notes:** Follow lifecycle in order: `asf_reader_create()` → `Load()`/`WMT_OPENED` pin setup → `filter_init_stream()` allocator/selection/start → callback `OnSample()` delivery → cleanup/stop paths.

## FILE: `sources/gaming/wine/dlls/qasf/dmowrapper.c`
- **Purpose:** Implements `DMOWrapperFilter` bridging DirectShow pins to `IMediaObject` (DMO) input/output processing.
- **Important symbols/configuration:**  
  - `struct dmo_wrapper` owns dynamic sink/source pin arrays and `DMO_OUTPUT_DATA_BUFFER` array.  
  - `IDMOWrapperFilter::Init()` instantiates target DMO and creates `inN`/`outN` pins.  
  - Input/output buffer adapters via local `struct buffer` implementing `IMediaBuffer`.  
  - `process_output()` loops while `DMO_OUTPUT_DATA_BUFFERF_INCOMPLETE`.
- **Dependencies:** `dshow`/`strmbase` pin framework, DMO APIs (`IMediaObject_*`), allocator/sample plumbing, passthrough seeking (`ISeekingPassThru`).
- **Integration role:** Enables DMOs to participate as normal DirectShow transforms with media type negotiation, timestamp propagation, EOS/flush handling.
- **Risks:**  
  - `dmo_wrapper_destroy()` frees `sinks` and `sources` but not `buffers` (leak risk).  
  - `IDMOWrapperFilter::Init()` allocation-failure branch returns `hr` without explicitly setting it in that branch.  
  - `IMediaBuffer` AddRef/Release are non-owning stubs (constant values); valid for internal wrapper usage but fragile if externally retained unexpectedly.
- **Study notes:** Critical flow is `sink Receive()` → `ProcessInput()` → `process_output()`; inspect this path when debugging timing, incomplete output, or downstream receive failures.

## FILE: `sources/gaming/wine/dlls/qasf/qasf.spec`
- **Purpose:** Declares exported entry points for the DLL.
- **Important symbols/configuration:** Private stdcall exports for `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** COM loader/registration conventions.
- **Integration role:** Makes classes activatable via COM and registrable in Wine.
- **Risks:** Export signature mismatches would break class activation/registration.
- **Study notes:** Pairs with `qasf_main.c` implementation and `qasf_classes.idl` CLSID definitions.

## FILE: `sources/gaming/wine/dlls/qasf/qasf_classes.idl`
- **Purpose:** Defines COM coclasses for registration/type metadata.
- **Important symbols/configuration:**  
  - `DMOWrapperFilter` CLSID `94297043-bd82-4dfd-b0de-8177739c6d20`.  
  - `WMAsfReader` CLSID `187463a0-5bb7-11d3-acbe-0080c75e246e` with helpstring `"WM ASF Reader"`.  
  - `threading(both)` for both coclasses.
- **Dependencies:** Includes `dmodshow.idl`; `#pragma makedep register` ties into registration build flow.
- **Integration role:** Source of canonical CLSIDs used by class factory dispatch.
- **Risks:** CLSID/threading metadata must remain aligned with runtime behavior and registration scripts.
- **Study notes:** Use this file as authoritative identity mapping for COM activation paths.

## FILE: `sources/gaming/wine/dlls/qasf/qasf_main.c`
- **Purpose:** DLL entry/class factory plumbing for `WMAsfReader` and `DMOWrapperFilter`.
- **Important symbols/configuration:**  
  - `struct class_factory` with function pointer `create_instance`.  
  - Static factories `asf_reader_cf`, `dmo_wrapper_cf`.  
  - `DllGetClassObject()` routes by CLSID.  
  - `DllMain()` disables thread notifications and releases typelibs on process detach.
- **Dependencies:** COM `IClassFactory`, GUID matching, `strmbase_release_typelibs()`.
- **Integration role:** Central activation gateway connecting COM class requests to concrete constructors (`asf_reader_create`, `dmo_wrapper_create`).
- **Risks:** `LockServer()` is stubbed; usually acceptable but may differ from strict COM server lifetime expectations.
- **Study notes:** Creation path uses standard pattern: constructor returns inner unknown, then factory QI returns requested interface.

## FILE: `sources/gaming/wine/dlls/qasf/qasf_private.h`
- **Purpose:** Internal shared header for qasf module.
- **Important symbols/configuration:** `COBJMACROS`; includes `dshow.h`, `dmo.h`, `dmodshow.h`, `rpcproxy.h`, `wine/debug.h`, `wine/strmbase.h`; declares `asf_reader_create()` and `dmo_wrapper_create()`.
- **Dependencies:** Consolidates DirectShow/DMO/Wine base dependencies.
- **Integration role:** Defines the common compile-time contract across implementation units.
- **Risks:** Broad header inclusion can increase coupling and rebuild surface.
- **Study notes:** Good starting point to understand which API families the module expects and where constructors are surfaced internally.

