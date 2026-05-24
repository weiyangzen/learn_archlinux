# Research: sources/gaming/wine/dlls/ddeml.dll16/ddeml.dll16.spec

Source group: `group-018721-5477a51d9a2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/ddeml.dll16/Makefile.in`
**Purpose**
Build script for Wine’s 16-bit `ddeml.dll16` shim module.

**Important symbols/configuration**
- `MODULE = ddeml.dll16`
- `IMPORTS = user32` (relies on USER32-side DDEML entry points)
- `EXTRADLLFLAGS = -m16` (forces 16-bit build mode)
- `SOURCES = ddeml.c` (single implementation unit)

**Dependencies**
- Wine build system rules for 16-bit DLL generation.
- USER32 import library for underlying DDE operations.

**Integration role**
Defines a compatibility DLL that bridges Win16 callers to Win32 DDEML behavior via Wine thunking and wrappers.

**Risks**
- Hard dependency on 16-bit toolchain path and Wine WOW support.
- Single-source module means all ABI bridge logic is concentrated in one file (higher blast radius for regressions).

**Study notes**
- Pair with `.spec` to verify export ordinals/ABI.
- Confirm USER32 provides every unwrapped exported symbol (notably `DdeReconnect`).


### FILE: `sources/gaming/wine/dlls/ddeml.dll16/ddeml.c`
**Purpose**
Implements Win16 DDEML API surface by translating data/callback/pointer conventions and forwarding to Win32 DDEML functions.

**Important symbols/configuration**
- `PFNCALLBACK16`, `CONVCONTEXT16`, `CONVINFO16`: Win16-side ABI structs/types.
- `map1632_conv_context` / `map3216_conv_context`: explicit struct field marshaling.
- `WDML_InvokeCallback16`: core 32->16 callback bridge using `WOWCallback16Ex`.
- `MAX_THUNKS = 32`: fixed thunk table capacity.
- `struct ddeml_thunk`: runtime-generated executable stubs carrying `pfn16` + `instId`.
- Global `CRITICAL_SECTION ddeml_cs`: protects thunk allocation/update lifecycle.
- Wrappers for DDEML APIs (`DdeInitialize16`, `DdeConnect16`, etc.) mostly forward after minimal conversion.

**Dependencies**
- WOW/Win16 interop helpers: `MapLS`, `UnMapLS`, `MapSL`, `WOWCallback16Ex` (`wownt32.h` path).
- Win32 DDEML APIs (`DdeInitializeA`, `DdeConnect`, `DdeClientTransaction`, etc.).
- Wine debug/logging (`WINE_DEFAULT_DEBUG_CHANNEL(ddeml)`).

**Integration role**
Acts as the compatibility layer allowing legacy 16-bit apps to participate in DDE conversations managed by Wine’s Win32 DDE implementation.

**Risks**
- `DdeAccessData16` has explicit FIXME memory-leak warning (`MapLS` mapping not reclaimed here).
- Thunk pool exhaustion at 32 instances logs FIXME and returns `DMLERR_SYS_ERROR`.
- Uses RWX allocation (`PAGE_EXECUTE_READWRITE`) for thunk code, increasing security exposure.
- Manual argument packing and 16/32-bit handle splitting in callback path is error-prone.
- `DdeQueryConvInfo16` copies `lpConvInfo->cb` bytes from local struct; caller-controlled size requires trust in ABI expectations.

**Study notes**
- Trace callback flow end-to-end: `DdeInitialize16` -> thunk -> `WDML_InvokeCallback16` -> 16-bit app callback.
- Verify lifetime pairing of `MapLS`/`UnMapLS` across all wrapper paths.
- Compare with 32-bit `ddeml` implementation for behavioral mismatches (timeouts, error propagation, transaction semantics).


### FILE: `sources/gaming/wine/dlls/ddeml.dll16/ddeml.dll16.spec`
**Purpose**
Defines exported Win16 DLL entry points, ordinals, calling convention (`pascal`), and return-width behavior (`-ret16` where needed).

**Important symbols/configuration**
- Ordinal map includes classic DDEML APIs: `2..24`, `26`, `27`, `36`, `37`.
- Most entries bind to local wrappers (`...16` functions in `ddeml.c`).
- `37 pascal DdeReconnect(long) DdeReconnect` is a direct symbol export (no `...16` wrapper in this file).

**Dependencies**
- Wine spec/loader export mechanism for ordinal-based Win16 DLL APIs.
- Availability of non-wrapped exported targets (e.g., `DdeReconnect`) through linked/imported symbols.

**Integration role**
Locks external ABI contract for Win16 clients; this is the authoritative export table used by loader and applications.

**Risks**
- Ordinal/signature mismatches would break binary compatibility immediately.
- Direct export of `DdeReconnect` without local wrapper may bypass 16/32 marshaling expectations if ABI assumptions change.

**Study notes**
- Cross-check each spec signature against corresponding wrapper prototype for parameter width/order.
- Validate why ordinal 37 is intentionally direct-exported and whether that is historically required compatibility behavior.

