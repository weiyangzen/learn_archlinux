# Research: sources/gaming/wine/dlls/usp10/Makefile.in

Source group: `group-019564-47510207fb7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/usp10/Makefile.in`
- **Purpose**: Build metadata for Wine’s `usp10.dll` module and its import library (`usp10`), with no C sources listed.
- **Important symbols/configuration**:
  - `MODULE = usp10.dll`: declares produced DLL name.
  - `IMPORTLIB = usp10`: produces import library for link-time use by other modules.
  - `EXTRADLLFLAGS = -Wb,--data-only`: marks this as a data-only style DLL build (fits a forwarder/stub-style module).
  - `SOURCES = usp10.spec`: export table comes entirely from spec file.
- **Dependencies**: Build depends on Wine spec processing; runtime behavior depends on functions referenced in `usp10.spec` (here, `gdi32` exports).
- **Integration role**: Acts as a compatibility shim module in Wine’s DLL graph, exposing `usp10` entry points while delegating actual work elsewhere.
- **Risks**:
  - If `gdi32` export coverage/signatures drift, `usp10` API surface may appear present but fail at runtime.
  - Data-only/forwarder setup limits room for local fallback behavior.
- **Study notes**:
  - Confirm how Wine’s `--data-only` affects loader behavior for forward-only DLLs.
  - Pair with `dlls/gdi32` symbol definitions to validate forwarding completeness.

### `sources/gaming/wine/dlls/usp10/usp10.spec`
- **Purpose**: Defines exported `usp10.dll` APIs and forwards nearly all of them directly to `gdi32.*`.
- **Important symbols/configuration**:
  - Export list includes classic Uniscribe APIs (`ScriptItemize`, `ScriptShape`, `ScriptPlace`, `ScriptTextOut`, `ScriptString*`, etc.).
  - Each line uses `@ stdcall ... gdi32.<name>` indicating stdcall ABI and forward target in `gdi32`.
  - Also forwards helper/memory-style entries (`UspAllocCache`, `UspAllocTemp`, `UspFreeMem`) and presence checks like `LpkPresent`.
- **Dependencies**:
  - Hard dependency on `gdi32` implementing the forwarded symbols.
  - ABI dependency on exact `stdcall` parameter layouts encoded here.
- **Integration role**:
  - Provides Windows-compatible `usp10.dll` export surface for apps expecting Uniscribe, while centralizing implementation inside `gdi32`.
  - Reduces duplication by making `usp10` largely a forwarding facade.
- **Risks**:
  - Forwarder signature mistakes in `.spec` can cause stack corruption/crashes (stdcall is sensitive to arg counts/types).
  - Missing or partially implemented `gdi32` targets can produce runtime `unimplemented` behavior despite successful load/link.
  - Version/behavior differences may affect complex script shaping correctness.
- **Study notes**:
  - Cross-check forwarded list against Windows `usp10` expectations for API coverage.
  - Trace a representative path (`ScriptItemize` -> `gdi32.ScriptItemize`) to verify where actual shaping logic and tests live.


