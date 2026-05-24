# Research: sources/gaming/wine/dlls/windows.ui.core.textinput/windows.ui.core.textinput.spec

Source group: `group-019702-2468db63b7d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/windows.ui.core.textinput/Makefile.in`
- **Purpose:** Build definition for `windows.ui.core.textinput.dll`.
- **Important configuration:** `MODULE = windows.ui.core.textinput.dll`, `IMPORTS = combase`, and source list (`classes.idl`, `main.c`, `services.c`, `vector.c`, `weakref.c`).
- **Dependencies:** Relies on Wine COM/WinRT infrastructure via `combase`.
- **Integration role:** Assembles the DLL that exposes WinRT activation for `CoreInputView` and `CoreTextServicesManager`.
- **Risks:** Minimal here; correctness depends on the listed C/IDL units implementing all declared exports and runtime classes.
- **Study notes:** This file is the module boundary map; use it first to identify implementation entry points.

### `sources/gaming/wine/dlls/windows.ui.core.textinput/classes.idl`
- **Purpose:** Declares WinRT runtime classes surfaced by the DLL.
- **Important symbols/config:** `runtimeclass CoreInputView` and `runtimeclass CoreTextServicesManager`; `#pragma winrt ns_prefix`; `#pragma makedep register`.
- **Dependencies:** Imports `windows.ui.viewmanagement.core.idl` and `windows.ui.text.core.idl`.
- **Integration role:** Drives generated class/interface metadata and runtime class name constants used by activation lookup.
- **Risks:** Any mismatch between IDL declarations and factory dispatch in C (`DllGetActivationFactory`) causes class activation failures.
- **Study notes:** Treat this as the contract source for class IDs and namespace wiring.

### `sources/gaming/wine/dlls/windows.ui.core.textinput/main.c`
- **Purpose:** Implements `Windows.UI.ViewManagement.Core.CoreInputView` object + statics factory and DLL activation dispatch.
- **Important symbols/config:**  
  - `struct core_input_view` with `ICoreInputView` through `ICoreInputView4` and `weak_reference_source`.  
  - `core_input_view_*` vtables for interface methods.  
  - `core_input_view_statics` + `IActivationFactory`/`ICoreInputViewStatics`.  
  - `DllGetActivationFactory()` dispatches runtime class names to `core_input_view_factory` or `core_text_services_manager_factory`.
- **Dependencies:** `private.h`, `weakref.h`, `vector_create()` for occlusion list view, `core_text_services_manager_factory` from `services.c`.
- **Integration role:** Primary activation entry for two WinRT runtime classes in this DLL; object lifetime managed via weak-reference helper.
- **Risks:**  
  - Many methods are stubs (`E_NOTIMPL`) or semi-stubs returning success with placeholder behavior (`0xdeadbeef` tokens, `TryShow/HidePrimaryView` returns `TRUE`).  
  - Potential null-deref if event token pointers are null in semi-stub add handlers.  
  - `DllGetClassObject()` always `CLASS_E_CLASSNOTAVAILABLE`; COM class-object path intentionally absent.  
  - Incomplete `IInspectable` metadata methods (`GetIids`, class name, trust level) may break callers relying on reflection/introspection.
- **Study notes:** Activation path is usable, but runtime behavior is mostly compatibility scaffolding rather than feature-complete input UI behavior.

### `sources/gaming/wine/dlls/windows.ui.core.textinput/private.h`
- **Purpose:** Shared internal header for WinRT text-input DLL units.
- **Important symbols/config:**  
  - `WIDL_using_*` defines controlling generated WinRT header usage.  
  - `struct vector_iids` + `vector_create()` declaration for typed vector adaptation.  
  - `extern IActivationFactory *core_text_services_manager_factory`.  
  - `DEFINE_IINSPECTABLE` macros to forward secondary interface methods to a base `IInspectable`.
- **Dependencies:** Wine/Windows headers (`activation.h`, `winstring.h`, generated `windows.*.h`).
- **Integration role:** Centralizes cross-file type visibility and interface-forwarding patterns.
- **Risks:** Macro-based forwarding reduces duplication but can obscure control flow and make interface bugs harder to trace.
- **Study notes:** Key to understanding how `ICoreInputView2/3/4` and statics wrappers reuse base interface behavior.

### `sources/gaming/wine/dlls/windows.ui.core.textinput/services.c`
- **Purpose:** Implements `Windows.UI.Text.Core.CoreTextServicesManager` factory/statics/object.
- **Important symbols/config:**  
  - `core_text_services_manager_factory` global (consumed by `main.c`).  
  - `struct core_text_services_manager_statics` and `struct core_text_services_manager`.  
  - `core_text_services_manager_statics_GetForCurrentView()` allocates a manager instance.
- **Dependencies:** `private.h`; WinRT interfaces from `windows.ui.text.core.h`.
- **Integration role:** Provides activation target for `RuntimeClass_Windows_UI_Text_Core_CoreTextServicesManager`.
- **Risks:**  
  - Most manager methods are stubs (`E_NOTIMPL`), including language and edit-context creation.  
  - `factory_ActivateInstance()` returns `S_OK` but does not initialize `instance`, which is unsafe API behavior.  
  - Trust level returns `FullTrust` even while behavior is largely unimplemented.
- **Study notes:** Current value is enabling class activation and basic object identity, not functional text service support.

### `sources/gaming/wine/dlls/windows.ui.core.textinput/vector.c`
- **Purpose:** Generic WinRT `IVector<T>`/`IVectorView<T>`/`IIterable<T>`/`IIterator<T>` implementation over `IInspectable*`, parameterized by interface GUID set.
- **Important symbols/config:**  
  - `struct vector_iids`-driven QueryInterface behavior.  
  - `vector_create()` factory creates typed vector instances.  
  - `vector`, `vector_view`, `iterator` types with COM refcounting and standard collection methods.
- **Dependencies:** `private.h`, Wine debug helpers, COM/WinRT base interfaces.
- **Integration role:** Reusable container backend (e.g., `CoreInputView` occlusions returns a typed `IVectorView` via this abstraction).
- **Risks:**  
  - `vector_InsertAt()` lacks explicit bounds check for `index > size`; unsigned arithmetic in `memmove` length can underflow and corrupt memory.  
  - `GetIids`/runtime-class/trust methods are stubbed across iterator/vector/view.  
  - No synchronization for concurrent mutation/read (only refcounts are atomic).
- **Study notes:** Solid reusable pattern for projected WinRT collections, but bounds/contract hardening is needed before wider reuse.

### `sources/gaming/wine/dlls/windows.ui.core.textinput/weakref.c`
- **Purpose:** Internal helper implementing WinRT weak references (`IWeakReference`, `IWeakReferenceSource`) with combined strong/weak control block.
- **Important symbols/config:**  
  - `struct weak_reference` with `ref_strong`, `ref_weak`, and raw `object`.  
  - `weak_reference_source_init()`, `weak_reference_strong_add_ref()`, `weak_reference_strong_release()`.  
  - `weak_reference_Resolve()` uses CAS on strong count before querying object.
- **Dependencies:** `weakref.h` and `weakreference.h` interfaces.
- **Integration role:** Used by `CoreInputView` lifetime model so it can expose `IWeakReferenceSource` and safely resolve weak refs.
- **Risks:**  
  - Correctness assumes managed object’s `AddRef/Release` semantics are aligned with this helper’s strong-count model.  
  - No explicit thread-safety beyond atomic counters/CAS; higher-level object invariants remain caller responsibility.
- **Study notes:** Compact control-block approach avoids extra allocation and is a key building block for WinRT-compatible object identity/lifetime.

### `sources/gaming/wine/dlls/windows.ui.core.textinput/weakref.h`
- **Purpose:** Public internal declarations for weak-reference helper usage in this DLL.
- **Important symbols/config:** `struct weak_reference_source` and three APIs for init/strong addref/strong release.
- **Dependencies:** `weakreference.h`.
- **Integration role:** Contract used by object implementations (notably `main.c`) to plug in weak-reference support.
- **Risks:** API is minimal; misuse (e.g., calling strong release without matching init/ownership discipline) can still cause lifetime bugs.
- **Study notes:** Read together with `weakref.c`; header alone does not describe required ownership invariants.

### `sources/gaming/wine/dlls/windows.ui.core.textinput/windows.ui.core.textinput.spec`
- **Purpose:** Export table for DLL entry points.
- **Important symbols/config:** Private stdcall exports: `DllGetActivationFactory`, `DllCanUnloadNow`, `DllGetClassObject`.
- **Dependencies:** Requires corresponding implementations at link/runtime.
- **Integration role:** Connects Wine loader/COM activation mechanisms to this module.
- **Risks:** `DllCanUnloadNow` is declared here but not shown in provided sources; verify it is implemented elsewhere for consistency.
- **Study notes:** Confirms activation-first design (`DllGetActivationFactory`) rather than classic COM class factory usage.

