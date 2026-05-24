# Research: sources/gaming/wine/dlls/stdole2.tlb/stdole2.idl

Source group: `group-019488-4e2431c98602`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/stdole2.tlb/Makefile.in`

**Purpose**
Build recipe for Wine’s `stdole2.tlb` module (OLE Automation type library artifact).

**Important symbols/configuration**
- `MODULE = stdole2.tlb`: names output as a typelib-style module.
- `EXTRADLLFLAGS = -Wb,--data-only`: marks this as data-only (no executable code expected).
- `VER_FILEDESCRIPTION_STR = "Wine stdole2"`: version metadata description string.
- `SOURCES = stdole2.idl`: single IDL source drives generation.

**Dependencies**
- Build depends on Wine IDL/toolchain processing `stdole2.idl`.

**Integration role**
- Connects IDL definitions to a packaged typelib consumed by COM/OLE clients in Wine compatibility layers.

**Risks**
- If build flags drift from expected typelib semantics (especially `--data-only`), consumers may fail to load/interpret metadata correctly.
- Any mismatch between IDL and generated typelib can break automation compatibility.

**Study notes**
- This file is minimal by design; most behavior is controlled by the IDL content and Wine’s IDL build system defaults.

---

## `sources/gaming/wine/dlls/stdole2.tlb/stdole2.idl`

**Purpose**
Defines the `stdole` type library (UUID `00020430-0000-0000-C000-000000000046`, version `2.0`) for core OLE Automation types, interfaces, coclasses, enums, and helper module functions.

**Important symbols/configuration**
- Includes `<olectl.h>`.
- Local ABI-sensitive typedef shims: `VARIANT_BOOL`, `BSTR`, `CURRENCY`, `HRESULT`, `VARIANT`, `SCODE` (explicit comment says sizes must match real counterparts).
- Core structs: `GUID`, `DISPPARAMS`, `EXCEPINFO`.
- Core interfaces:
  - `IUnknown` (`00000000-0000-0000-C000-000000000046`)
  - `IDispatch` (`00020400-0000-0000-C000-000000000046`)
  - `IEnumVARIANT` (`00020404-0000-0000-C000-000000000046`)
- OLE typedef families with fixed UUIDs: `OLE_COLOR`, `OLE_*POS*`, `OLE_*SIZE*`, `OLE_HANDLE`, font-related aliases.
- UI-related enum: `OLE_TRISTATE`.
- Font model:
  - `IFont`, `Font` dispinterface, `StdFont` coclass.
  - `FontEvents` dispinterface and public alias `IFontEventsDisp`.
- Picture model:
  - `IPicture`, `Picture` dispinterface, `StdPicture` coclass.
- `LoadPictureConstants` enum.
- `module StdFunctions` bound to `oleaut32.dll`:
  - `LoadPicture` (`OleLoadPictureFileEx`)
  - `SavePicture` (`OleSavePictureFile`)
- `#if 0` around `#pragma makedep regtypelib` indicates disabled/deferred dependency handling for typelib registration metadata.
- Inline FIXME: `FontEvents` reference ordering constraint in typelib layout.

**Dependencies**
- OLE/COM conventions and constants from `olectl.h`.
- Runtime linkage expectation to `oleaut32.dll` for `StdFunctions`.
- DispIDs like `DISPID_FONT_*`, `DISPID_PICT_*` rely on standard OLE header definitions.

**Integration role**
- Serves as interoperability contract between automation clients/servers: scripting, ActiveX-style font/picture objects, and COM dispatch invocation.
- Provides canonical type metadata that Wine exposes to mimic Windows OLE Automation behavior.

**Risks**
- ABI mismatch risk from manually mirrored primitive/struct typedefs (`VARIANT`, `BSTR`, etc.).
- UUID/DispID drift would break binary/script compatibility.
- The noted `FontEvents` ordering workaround suggests typelib layout sensitivity; reordering could regress consumers.
- Loose pointer types (`void *`, `char **`) in automation signatures are compatibility-critical and error-prone if altered.

**Study notes**
- Treat this file as compatibility surface, not implementation logic.
- Safe modifications are mostly additive and must preserve UUIDs, method order, signatures, and public typedef identities.
- `StdFunctions` documents external API mapping clearly; useful anchor for tracing load/save picture behavior across Wine/oleaut32 boundaries.

