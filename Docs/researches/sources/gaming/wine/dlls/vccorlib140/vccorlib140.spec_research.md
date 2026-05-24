# Research: sources/gaming/wine/dlls/vccorlib140/vccorlib140.spec

Source group: `group-019578-b9d8651e9617`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/vccorlib140/Makefile.in`
- **Purpose:** Declares the Wine `vccorlib140.dll` build unit and its source composition.
- **Important symbols/configuration:** `MODULE = vccorlib140.dll`; `IMPORTS = combase oleaut32`; `SOURCES = delegate.c except.c vccorlib.c`.
- **Dependencies:** COM/WinRT runtime surfaces via `combase`; automation/string/BSTR helpers via `oleaut32`.
- **Integration role:** Build-time root that wires delegate handling, exception machinery, and core helpers into one DLL.
- **Risks:** Any missing import/source here causes link/runtime export gaps against `vccorlib140.spec`.
- **Study notes:** Track this file together with `.spec` to understand what is implemented vs still exported as stubs.

## `sources/gaming/wine/dlls/vccorlib140/cxx.h`
- **Purpose:** Shared ABI layer for MSVC C++ RTTI, exception metadata, and COM vtable/thiscall plumbing across architectures.
- **Important symbols/configuration:**  
  - Feature toggles: `CXX_USE_RVA`, `RTTI_USE_RVA` (arch-dependent).  
  - Metadata builders: `DEFINE_RTTI_BASE`, `DEFINE_RTTI_DATA`, `DEFINE_CXX_BASE`, `DEFINE_CXX_TYPE`, `INIT_*`.  
  - ABI structs: `type_info`, `rtti_*`, `cxx_*`, `exception`.  
  - Vtable helpers: `__ASM_VTABLE`, `CREATE_TYPE_INFO_VTABLE`, `CALL_VTBL_FUNC`.
- **Dependencies:** Wine asm/ABI helpers (`wine/asm.h`, `rtlsupportapi.h`), runtime base lookup (`RtlPcToFileHeader`), Windows core headers.
- **Integration role:** Central contract used by `except.c`, `delegate.c`, `vccorlib.c` to produce native-like RTTI/exception/vtable layouts.
- **Risks:** High binary-compat sensitivity (RVA vs pointer mode, alignment, mangled names, vtable layout); wrong setup breaks C++/CX interop silently.
- **Study notes:** Read macro expansions under each compile mode (`__WINE_PE_BUILD`, `_WIN64`, etc.) to reason about emitted data sections.

## `sources/gaming/wine/dlls/vccorlib140/delegate.c`
- **Purpose:** Implements WinRT event source/delegate list management (`EventSource*`) and an internal `EventTargetArray`.
- **Important symbols/configuration:**  
  - `struct EventTargetArray` stores agile delegate refs plus weakref/marshal support.  
  - API: `EventSourceInitialize/Uninitialize/Add/Remove/GetTargetArray/GetTargetArrayEvent/GetTargetArraySize`.  
  - Locking: `EventLock` with `targets_ptr_lock` + `add_remove_lock`.  
  - RTTI/vtables via `DEFINE_RTTI_DATA` + `COM_VTABLE_RTTI_*`.
- **Dependencies:** WinRT/COM interfaces (`IInspectable`, `IWeakReferenceSource`, `IAgileReference`, `IMarshal`), helper allocators from `vccorlib.c`, exception raisers from `except.c`.
- **Integration role:** Runtime backing for C++/CX event subscription/removal and snapshot dispatch semantics.
- **Risks:**  
  - Comments admit likely non-native binary layout for `EventTargetArray`.  
  - Known marshaling mismatch (eager vs expected lazy agile marshaling).  
  - `GetTrustLevel`/`Delegate_ctor` are stubs; behavior gaps likely in edge apps.
- **Study notes:** Concurrency model is copy-on-write list replacement under SRW locks; token identity is raw `IAgileReference*` pointer.

## `sources/gaming/wine/dlls/vccorlib140/except.c`
- **Purpose:** Implements Platform exception object model and WinRT raise/translate helpers for C++/CX.
- **Important symbols/configuration:**  
  - Core type: `struct Exception` + `exception_inner`.  
  - Exception family macro: `WINRT_EXCEPTIONS` mapping names to `HRESULT`s.  
  - Constructors: `Exception_ctor`, `COMException_ctor`, per-type generated ctors.  
  - Raise APIs: `__abi_WinRTraise*Exception`, `__abi_WinRTraiseCOMException`.  
  - Translator: `__abi_translateCurrentException`.
- **Dependencies:** Ro/WinString/Error APIs, `_CxxThrowException`, `__current_exception`, RTTI/CXX macros from `cxx.h`, weakref allocator APIs.
- **Integration role:** Converts HRESULT + message into projected Platform exceptions and throws them with C++ exception metadata expected by C++/CX consumers.
- **Risks:**  
  - Multiple `FIXME`/semi-stub paths (`set_exception_info`, `ToString`, trust level/close).  
  - `__abi_translateCurrentException` aborts on several nonconforming states; strict behavior may expose compatibility differences.  
  - Error-info propagation incomplete (`IRestrictedErrorInfo` TODO).
- **Study notes:** Macro-generated exception classes reduce duplication but make debugging symbol-specific behavior harder; expand one instance first when studying.

## `sources/gaming/wine/dlls/vccorlib140/private.h`
- **Purpose:** Internal declarations/macros shared across module sources.
- **Important symbols/configuration:**  
  - Memory/control types: `exception_alloc`, `control_block`.  
  - Internal API declarations: weakref allocators, exception raisers, init hooks.  
  - COM helper macros: `COM_VTABLE_RTTI_*`, `DEFINE_IINSPECTABLE_*`.  
  - Defines `IID_IPrintable` (alias-style use with `IStringable`).
- **Dependencies:** `weakreference.h`, Windows types, COM conventions.
- **Integration role:** Glue header ensuring consistent object layout and delegated interface boilerplate between `except.c`, `delegate.c`, `vccorlib.c`.
- **Risks:** Layout changes here are cross-cutting ABI changes; especially `control_block` fields and alignment on `_WIN32`.
- **Study notes:** `DEFINE_IINSPECTABLE_` macros are key to understanding how secondary interfaces forward to primary `IInspectable` implementation.

## `sources/gaming/wine/dlls/vccorlib140/vccorlib.c`
- **Purpose:** Core runtime helpers for initialization, allocation, weak references, `Platform.Type`, boxing/string conversion, and DLL startup.
- **Important symbols/configuration:**  
  - Init/shutdown: `InitializeData`, `UninitializeData`, `DllMain`.  
  - Allocation APIs: `Allocate`, `AllocateException`, `AllocateWithWeakRef`, `AllocateExceptionWithWeakRef`, `control_block_ReleaseTarget`.  
  - Weakref APIs: `GetWeakReference`, `ResolveWeakReference`.  
  - Type projection: `__abi_make_type_id`, `platform_type_*`.  
  - Boxing/conversion: `CreateValue`, `__abi_ObjectToString`, primitive `*_ToString`.
- **Dependencies:** Ro activation/property value statics, COM marshaler, WinString, exception raisers, RTTI init hooks (`init_exception`, `init_delegate`).
- **Integration role:** Foundational utility layer consumed by delegate and exception subsystems; also exports many ABI helper entrypoints from `.spec`.
- **Risks:**  
  - Several API surfaces are stubs/semi-stubs (`GetIids`, `GetTrustLevel`, `Close`, some init behavior).  
  - Weakref/object lifetime relies on precise atomic/refcount sequencing.  
  - `hstring_sprintf` fixed buffer (100 chars) is acceptable for current format strings but fragile if reused.
- **Study notes:** `CREATE_TYPE_INFO_VTABLE` instantiation here seeds shared `type_info` destructor/vtable required by RTTI constructs in other files.

## `sources/gaming/wine/dlls/vccorlib140/vccorlib140.spec`
- **Purpose:** Export map for `vccorlib140.dll`, including decorated C++ symbols across `win32/win64/i386/arm`.
- **Important symbols/configuration:**  
  - Large mix of implemented exports bound to C functions (`CreateException`, `EventSource*`, `Allocate*`, `__abi_*`, primitive `ToString`).  
  - Extensive `@ stub` entries for unimplemented platform APIs.
- **Dependencies:** Must stay synchronized with implementations in `delegate.c`, `except.c`, `vccorlib.c` and ABI decorators.
- **Integration role:** Defines external contract expected by Windows binaries using C++/CX/WinRT Platform runtime.
- **Risks:**  
  - Decorated-name/signature mismatch causes hard load/runtime failures.  
  - Stub-heavy surface means many consumers may hit unimplemented behavior.
- **Study notes:** For compatibility work, prioritize high-traffic stubs in this file and verify calling convention/arch variants before implementation.



