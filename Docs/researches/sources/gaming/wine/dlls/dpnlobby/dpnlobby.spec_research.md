# Research: sources/gaming/wine/dlls/dpnlobby/dpnlobby.spec

Source group: `group-018781-03471d3f5266`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dpnlobby/Makefile.in`

- **Purpose**: Build metadata for Wine’s `dpnlobby.dll` module (DirectPlay lobby-related DLL shim).
- **Important symbols/config**:
  - `MODULE = dpnlobby.dll`: names the produced DLL.
  - `IMPORTS = dpnet`: declares runtime/link dependency on the `dpnet` Wine module.
  - `VER_FILEDESCRIPTION_STR = "Wine DpnLobby dll"`: file description in version resources.
  - `VER_PRODUCTVERSION = 5,3,2600,2180`: Windows-style product version metadata (XP-era style).
- **Dependencies**: Explicitly depends on `dpnet`; this suggests functionality is forwarded or thinly wrapped rather than fully implemented here.
- **Integration role**: Acts as build-system wiring so this DLL is produced with expected identity/version and can resolve symbols through `dpnet`.
- **Risks**:
  - Tight coupling to `dpnet`; missing/changed exports there can break `dpnlobby`.
  - Version/resource values may affect app compatibility checks if expected versions differ.
- **Study notes**:
  - Verify how Wine build system consumes `IMPORTS` for import libs/runtime forwarding.
  - Compare version tuple against native `dpnlobby.dll` expectations in compatibility-sensitive titles.

## `sources/gaming/wine/dlls/dpnlobby/dpnlobby.spec`

- **Purpose**: Export definition for `dpnlobby.dll`; maps exported API entry points and calling conventions.
- **Important symbols/config**:
  - `@ stdcall DirectPlay8LobbyCreate(ptr ptr ptr) dpnet.DirectPlay8Create`
    - Exports `DirectPlay8LobbyCreate` with `stdcall` and three pointer args.
    - Implementation is forwarded/aliased to `dpnet.DirectPlay8Create`.
- **Dependencies**: Hard dependency on `dpnet` export `DirectPlay8Create`.
- **Integration role**: Provides ABI surface expected from `dpnlobby.dll` while delegating actual creation logic to `dpnet`; likely compatibility shim behavior.
- **Risks**:
  - Semantic mismatch risk: `DirectPlay8LobbyCreate` vs `DirectPlay8Create` may not be fully equivalent for all callers.
  - ABI correctness depends on exact calling convention/signature alignment.
  - If `dpnet.DirectPlay8Create` behavior changes, lobby callers may regress.
- **Study notes**:
  - Confirm in Wine/Windows docs whether this forwarding matches native behavior.
  - Trace call path in `dpnet` to verify lobby-specific initialization expectations.


