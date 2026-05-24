# Research: sources/gaming/wine/dlls/windows.gaming.input/windows.gaming.input.spec

Source group: `group-019662-0edfc15c3de1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/gaming/wine/dlls/windows.gaming.input/vector.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/windows.gaming.input/vector.c)
- **Purpose**: Implements WinRT-style generic collection plumbing for `Windows.Gaming.Input` in Wine: mutable `IVector<IInspectable*>`, immutable `IVectorView<IInspectable*>`, and iteration via `IIterable/IIterator`.
- **Important symbols/config**
  - `struct vector`, `struct vector_view`, `struct iterator`: core storage/view/iterator objects with COM-style refcounting.
  - `struct vector_iids iids`: per-instance GUID wiring for projected generic interfaces (`vector`, `view`, `iterable`, `iterator`).
  - `vector_create(...)`: constructor entry point; initializes vtables and interface identity.
  - `DEFINE_IINSPECTABLE` / `DEFINE_IINSPECTABLE_`: macro-generated `IIterable` wrappers.
  - Growth policy in `vector_InsertAt`: capacity grows with `max(32, capacity * 3 / 2)`.
- **Dependencies**
  - Internal header `private.h` (macros, interface typedefs, `vector_iids`).
  - Wine debug infra (`wine/debug.h`, `WINE_DEFAULT_DEBUG_CHANNEL(combase)`).
  - COM/WinRT ABI patterns (`QueryInterface`, `AddRef`, `Release`, HRESULT codes like `E_BOUNDS`/`E_NOTIMPL`).
- **Integration role**
  - Acts as reusable collection backend for higher-level `Windows.Gaming.Input` objects that need WinRT collection-returning APIs.
  - `vector_GetView` snapshots current vector into independent `vector_view` (copies element refs, not deep clone).
  - `iterable_First` on mutable vector delegates through `GetView` to produce iterator behavior via view-based iterable.
- **Risks / behavioral gaps**
  - `vector_InsertAt` lacks explicit bounds check for `index > size`; current memmove size math can underflow and corrupt memory if misused.
  - `iterator_GetMany` does not advance `iter->index`; likely diverges from expected iterator progression semantics.
  - `GetIids`, `GetRuntimeClassName`, `GetTrustLevel` are stubs (`E_NOTIMPL`) across iterator/view/vector/iterable surfaces; may break callers expecting full WinRT metadata.
  - `vector_view` is immutable snapshot; callers expecting live view semantics may observe stale data.
- **Study notes**
  - Memory ownership is strictly refcount-based; every stored/returned element is `AddRef`’d and released on removal/clear/destruction.
  - `IndexOf` uses pointer identity comparison, not value equality.
  - Error handling is mostly ABI-faithful for bounds/alloc, but semantic fidelity vs Windows WinRT behavior should be validated with conformance tests.

### [sources/gaming/wine/dlls/windows.gaming.input/windows.gaming.input.spec](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/windows.gaming.input/windows.gaming.input.spec)
- **Purpose**: Wine `.spec` export definition for the DLL entrypoints.
- **Important symbols/config**
  - Private stdcall exports: `DllCanUnloadNow`, `DllGetActivationFactory`, `DllGetClassObject`.
  - `-private` indicates internal/COM-style exports not intended as public API surface.
- **Dependencies**
  - Requires corresponding implementations elsewhere in the same DLL target.
  - Ties into COM/WinRT activation flow (`DllGetActivationFactory` is critical for WinRT class activation).
- **Integration role**
  - Defines loader-visible ABI contract so Wine can expose COM/WinRT activation semantics for `windows.gaming.input`.
- **Risks / study notes**
  - Any signature/calling-convention mismatch between `.spec` and implementation would cause runtime activation failures.
  - Minimal export set suggests most behavior is expected through activation factories rather than broad direct exports.

