# Research: sources/gaming/wine/dlls/mshtml/nsiface.idl

Source group: `group-019085-57a8a245c8ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/mshtml/nsiface.idl`

**Purpose**
- Central interface contract for Wine `mshtml` ↔ Gecko embedding.
- Not standard COM IDL usage: it defines XPCOM-style interfaces but is processed by `widl` to generate C headers.
- Pins Gecko API expectations via:
  - `GECKO_VERSION "2.47.4"`
  - `GECKO_VERSION_STRING "Wine Gecko 2.47.4"`

**Important Symbols / Configuration**
- Core type bridging:
  - `nsresult`=`HRESULT`, `nsIID/nsCID`=`IID`, `PRUnichar`=`WCHAR`.
  - `int*_t`/`uint*_t` macro aliases to Win types for IDL compatibility.
  - `bool` remapped to `cpp_bool` (`unsigned char`) to match C++ ABI expectations.
- String container ABI shims:
  - `nsCStringContainer`, `nsStringContainer`, aliases `nsACString`, `nsAString`.
- Base interface:
  - `nsISupports` (`QueryInterface`, `AddRef`, `Release`) with COM-like GUID.
- Many interfaces are intentionally reduced to `typedef nsISupports ...` placeholders (“not full declaration”).
- Large flag/constant blocks define behavioral contracts (load flags, redirect flags, protocol flags, context menu flags, docshell load types, etc.).
- Ends with explicit GUID define for `IID_nsCycleCollectionISupports`.

**Dependencies**
- Imports `wtypes.idl` (Windows ABI primitives).
- Relies on Windows COM/GUID types and calling conventions, but models Mozilla/XPCOM APIs.
- Uses opaque placeholders (`void*`, `JSContext`, `JSObject`, internal Mozilla structs) to avoid pulling full Gecko internals into Wine headers.

**Integration Role**
- Acts as the ABI map used across Wine `mshtml` code for Gecko interop.
- Provides interface surfaces for key subsystems:
  - DOM (`nsIDOM*` family),
  - Networking (`nsIRequest/nsIChannel/nsIHttpChannel/nsIIOService`),
  - Embedding/windowing (`nsIWebBrowser`, `nsIDocShell`, `nsIBaseWindow`, `nsIWebNavigation`),
  - Events/input (`nsIDOMEvent*`, `nsIDOMWindowUtils`),
  - Editing (`nsIEditor`, `nsIHTMLEditor`),
  - Parsing/XHR/plugins/printing.
- Enables compile-time compatibility without requiring full Mozilla headers.

**Risks**
- High ABI-drift risk: pinned Gecko version vs evolving Gecko interfaces.
- Placeholder/stubbed interfaces can hide missing methods until runtime usage.
- Manual constants/method signatures must stay exactly aligned; subtle mismatches can cause hard-to-debug crashes.
- Opaque `void*`/internal-type signatures reduce type safety.
- Macro hacks (`bool`, `int*_t`, unicode macro undef blocks) can create cross-header conflicts.

**Study Notes**
- Treat this as authoritative boundary spec, not implementation.
- For behavior tracing, start from high-value interfaces:
  - `nsIDocShell`, `nsIWebNavigation`, `nsIWebBrowser`, `nsIDOMDocument/nsIDOMNode`, `nsIHttpChannel`, `nsIXMLHttpRequest`.
- Cross-check UUIDs + method order carefully when investigating interop bugs; XPCOM vtable order is critical.
- Pay attention to comments like “not a real interface declaration” and “too internal for us”; they mark intentional abstraction gaps.

