# Research: sources/gaming/wine/dlls/srvcli/srvcli.spec

Source group: `group-019485-886b2c257819`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/srvcli/Makefile.in`
- **Purpose**: Declares build metadata for Wine’s `srvcli.dll` module.
- **Important configuration**:
  - `MODULE = srvcli.dll`: names the produced DLL.
  - `EXTRADLLFLAGS = -Wb,--prefer-native`: marks this DLL as preferring a native Windows implementation when present.
- **Dependencies**: No explicit compile/link deps shown here; this file only sets module/flag behavior.
- **Integration role**: Provides the build-system entry point so `srvcli` exports (defined in `.spec`) become a loadable Wine DLL.
- **Risks**:
  - `--prefer-native` can mask Wine-side behavior during testing, because systems with native DLLs may bypass built-in paths.
- **Study notes**:
  - Correlate this with loader behavior to confirm when builtin `srvcli` is used vs native override.

## `sources/gaming/wine/dlls/srvcli/srvcli.spec`
- **Purpose**: Defines exported `srvcli` API surface and implementation status (stub vs forward).
- **Important symbols/configuration**:
  - Many exports are `@ stub` (unimplemented placeholders), including `I_*`, `Local*`, and many `Net*` server/session/share helpers.
  - A small set is forwarded to `netapi32` with `@ stdcall ... netapi32.<func>`, including:
    - `NetFileEnum`, `NetRemoteTOD`, `NetServerDiskEnum`, `NetServerGetInfo`, `NetSessionEnum`, `NetShareAdd`, `NetShareDel`, `NetShareEnum`, `NetShareGetInfo`.
  - Signatures use Wine spec types like `wstr`, `long`, `ptr`, indicating wide-string and pointer-based Win32 ABI contracts.
- **Dependencies**:
  - Hard runtime coupling to `netapi32` for forwarded functions.
  - ABI correctness depends on `stdcall` signatures matching caller expectations.
- **Integration role**:
  - Acts mostly as an API compatibility shim: exposes `srvcli` entrypoints, forwarding a subset to existing `netapi32` implementations while leaving the rest stubbed.
- **Risks**:
  - Stubbed exports can cause runtime `FIXME`/`ERROR_CALL_NOT_IMPLEMENTED` style failures in apps expecting full LAN/server management support.
  - Divergence risk if `srvcli` and `netapi32` semantics differ from Windows in edge cases.
  - Forwarded subset may create uneven behavior across related API families (some calls work, adjacent calls fail).
- **Study notes**:
  - Prioritize tracing which app code paths hit stubbed entries (especially `Local*` and `NetServerTransport*`).
  - Compare forwarded API coverage against typical Windows network-management workflows to estimate compatibility gaps.

