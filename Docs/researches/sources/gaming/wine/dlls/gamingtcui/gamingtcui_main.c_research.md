# Research: sources/gaming/wine/dlls/gamingtcui/gamingtcui_main.c

Source group: `group-018840-ad8e1981c2fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/gamingtcui/Makefile.in`

**Purpose**
- Declares the Wine module build unit for `gamingtcui.dll`.
- Limits compilation to a single source file: `gamingtcui_main.c`.

**Important symbols/configuration**
- `MODULE = gamingtcui.dll`: names the produced DLL.
- `SOURCES = gamingtcui_main.c`: defines the entire implementation scope for this DLL in this tree snapshot.

**Dependencies**
- Implicitly depends on Wine’s `Makefile.in` build system conventions for DLL targets.
- No extra source/object dependencies are declared here.

**Integration role**
- Acts as the build entrypoint wiring this DLL into Wine’s `dlls/` build graph.
- Confirms that all exported behavior currently comes from one C translation unit.

**Risks**
- Single-file implementation can hide missing functionality breadth until runtime.
- No indication of resource/script files; UI-oriented behavior may be intentionally minimal/stubbed.

**Study notes**
- Next step for deeper behavior is `gamingtcui.spec` (exports) plus `gamingtcui_main.c` (actual implementations).
- Build-level complexity is low; behavioral complexity is almost entirely in runtime stubs.

---

## FILE: `sources/gaming/wine/dlls/gamingtcui/gamingtcui.spec`

**Purpose**
- Defines the exported DLL interface and calling conventions for `gamingtcui.dll` in Wine.

**Important symbols/configuration**
- Majority of exports are `@ stub ...` (unimplemented placeholders), including privilege checks, friend/profile/invite/settings UI, achievements, and cancellation APIs.
- Implemented exports in this spec are:
- `@ stdcall ProcessPendingGameUI(long)`
- `@ stdcall ShowPlayerPickerUI(ptr ptr long ptr long long long ptr ptr)`
- `@ stdcall ShowProfileCardUI(ptr ptr ptr)`
- Calling convention and parameter shape are fixed here, constraining ABI compatibility.

**Dependencies**
- Tied to corresponding C symbol definitions in `gamingtcui_main.c`.
- Depends on Wine loader/spec tooling to generate export tables and thunking.

**Integration role**
- Provides a compatibility-facing API surface expected by games/middleware using Gaming TCUi APIs.
- Enables partial runtime success by exposing key entrypoints even when most are stubs.

**Risks**
- High behavioral gap: many exports exist but are nonfunctional stubs, which can cause feature loss while still appearing loadable.
- Signature correctness is critical; any mismatch with expected Windows ABI can cause hard-to-debug client failures.

**Study notes**
- Mapping implemented vs stubbed exports is useful for triaging app compatibility reports.
- Prioritize studying consumers of `ShowPlayerPickerUI` and `ShowProfileCardUI`, since they are the only non-stubbed user-facing flows here.

---

## FILE: `sources/gaming/wine/dlls/gamingtcui/gamingtcui_main.c`

**Purpose**
- Supplies the concrete implementations for the few non-stub exports of `gamingtcui.dll`.
- Currently acts as a compatibility shim with success-returning semi-stub behavior.

**Important symbols/configuration**
- `WINE_DEFAULT_DEBUG_CHANNEL(gamingtcui)`: enables channelized debug logging.
- `ProcessPendingGameUI(BOOL wait_for_completion)`: logs `FIXME`, returns `S_OK`.
- `ShowPlayerPickerUI(...)`: logs `FIXME` as “semi-stub”; if callback provided, invokes it with:
- `HRESULT = S_OK`
- `context` passthrough
- returns `preselected_xuids` and `preselected_xuid_count` as the selected result set
- `ShowProfileCardUI(...)`: logs `FIXME`; if callback provided, invokes callback with `S_OK` and context.
- Uses types from `gamingtcui.h` such as `HSTRING`, `PlayerPickerUICompletionRoutine`, `GameUICompletionRoutine`.

**Dependencies**
- Headers: `windef.h`, `winbase.h`, `gamingtcui.h`, `wine/debug.h`.
- Relies on Wine debug macros (`FIXME`) and Win32/WinRT-style type definitions.

**Integration role**
- Gives callers non-failing control flow for selected APIs, likely preventing hard failures in titles that only expect callback completion.
- Callback invocation simulates asynchronous UI completion without presenting real UI.

**Risks**
- False-positive success: always returning `S_OK` can mask missing UI functionality and alter game logic paths.
- `ShowPlayerPickerUI` returns preselected users directly, which may not match expected interactive selection semantics.
- No validation of counts/pointers before callback use; behavior depends on caller correctness.
- No real pending UI processing in `ProcessPendingGameUI`; clients relying on actual async state progression may misbehave.

**Study notes**
- This is a deliberate compatibility stub layer, not a functional UI implementation.
- For extension work, likely first milestones are argument validation, realistic error codes, and async/cancellation modeling before full UI integration.

