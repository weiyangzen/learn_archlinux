# Research: sources/gaming/wine/programs/winedbg/winedbg.manifest

Source group: `group-020450-3e7ea740faf2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/programs/winedbg/tgt_active.c`
- **Purpose:** Live-target backend for WineDbg (attach/launch, debug-event loop, exception handling, continue/step control, module/thread lifecycle).
- **Important symbols/config:**
  - `dbg_attach_debuggee`, `dbg_start_debuggee`, `dbg_run_debuggee`
  - `dbg_handle_debug_event`, `dbg_handle_exception`, `dbg_exception_prolog/epilog`
  - `dbg_active_auto`, `dbg_active_minidump` (non-interactive crash flows)
  - `be_process_active_io` vtable (`close/read/write/get_selector/fetch_thread_name`)
  - Internal vars: `BreakOnFirstChance`, `BreakOnAttach`, `BreakOnDllLoad`, `AlsoDebugProcChild`, `BreakAllThreadsStartup`, `BreakOnCritSectTimeOut`
- **Dependencies:** Win32 debug APIs (`DebugActiveProcess`, `WaitForDebugEvent`, `ContinueDebugEvent`, `CreateProcessA`), DbgHelp symbol APIs, WineDbg subsystems (`break_*`, `stack_*`, `memory_*`, `source_*`, parser/display).
- **Integration role:** Main runtime engine for interactive debugging; bridges OS debug events into WineDbg state (`dbg_curr_process/thread/context`) and parser-driven commands.
- **Risks/edge cases:**
  - Complex exception/continue state (`cont==0` stops loop) is easy to regress.
  - Mixed 32/64-bit and segmented mode transitions (`AddrMode*`) are fragile.
  - Startup/attach races (first exception timeout handling in auto/minidump modes).
  - Command-line quoting (`dbg_build_command_line`) is subtle but critical.
- **Study notes:** Trace flow: `dbg_active_attach/launch` → `wait_exception` → `dbg_handle_debug_event` → exception prolog/interactive mode; then compare with `tgt_minidump.c` backend behavior.

### FILE: `sources/gaming/wine/programs/winedbg/tgt_minidump.c`
- **Purpose:** Offline backend for loading/analyzing `.mdmp` files and writing minidumps from live targets.
- **Important symbols/config:**
  - `minidump_write`, `minidump_reload`, `minidump_do_reload`
  - `tgt_process_minidump_read` (memory emulation from dump + PE readonly fallback)
  - `tgt_process_minidump_fetch_thread_name/context`
  - `be_process_minidump_io` vtable
  - `Wine_ElfModuleListStream` custom stream id (`0xFFF0`)
- **Dependencies:** `MiniDumpReadDumpStream`, `MiniDumpWriteDump`, DbgHelp module/type APIs, PE helpers (`RtlImageNtHeader`, `RtlImageRvaToSection`), Wine exception macros (`__TRY/__EXCEPT_PAGE_FAULT`).
- **Integration role:** Creates synthetic debug process/thread/module state so existing WineDbg commands can operate over dump data similarly to live mode.
- **Risks/edge cases:**
  - Partial dump memory: read fallback logic may still miss writable/anonymous pages.
  - Architecture compatibility gating can reject unsupported machine types.
  - Pointer-width cleanup (`get_addr64`) hides malformed high bits but may mask upstream dump issues.
  - Intentional “dirty hack” for very low addresses indicates stackwalk fragility.
- **Study notes:** Key design is backend polymorphism: commands remain mostly shared because memory/thread/context come from `be_process_io` hooks.

### FILE: `sources/gaming/wine/programs/winedbg/tgt_module.c`
- **Purpose:** Load a module for symbol/type inspection without normal process debugging (“non supported mode”).
- **Important symbols/config:**
  - `tgt_module_load(name, keep)`
  - Temporary dbghelp option overrides: `SYMOPT_LOAD_LINES`, `SYMOPT_AUTO_PUBLICS`, `SYMOPT_EX_WINE_NATIVE_MODULES`
  - `be_process_module_io` with mostly stubbed operations
- **Dependencies:** DbgHelp init/load/cleanup, WineDbg process/thread scaffolding.
- **Integration role:** Utility/debug path for symbol loading experiments; can optionally keep a synthetic process/thread alive.
- **Risks/edge cases:**
  - Marked unsupported; many runtime operations unavailable (`read/write/get_selector` all `FALSE`).
  - “keep” path does not fully restore state/options (explicit FIXME).
- **Study notes:** Useful for understanding minimal requirements for symbol loading versus full debug-session lifecycle.

### FILE: `sources/gaming/wine/programs/winedbg/types.c`
- **Purpose:** Type system bridge between WineDbg expressions/lvalues and DbgHelp type metadata; printing, comparison, casts/extraction, internal type modeling.
- **Important symbols/config:**
  - Core queries: `types_get_info`, `types_get_real_type`, `types_compare`
  - Value operations: `types_extract_as_lgint`, `types_store_value`, `types_array_index`, `types_udt_find_element`
  - Display: `print_value`, `types_print_type`, `print_types`
  - Data-model tables: `ilp32_data_model`, `llp64_data_model`, `lp64_data_model`; selected by `get_data_model`
  - Synthetic pointer types: `types_find_pointer` + `dbg_curr_process->synthetized_types`
- **Dependencies:** DbgHelp type APIs (`SymGetTypeInfo`, `SymEnumTypes*`), memory helpers (`memory_fetch/store_*`), process CPU metadata (`pointer_size`), module info helper (`wine_get_module_information`).
- **Integration role:** Central for expression evaluator, `print/whatis/set`, structure traversal, and cross-module type interpretation.
- **Risks/edge cases:**
  - Many fallback/unsupported paths raise exceptions or print FIXMEs.
  - Type equality across modules is heuristic (name/children), not full ABI-equivalence.
  - Bitfield and large-integer handling has acknowledged limits.
- **Study notes:** `types_get_info` is the key abstraction layer; understanding its module/internal/synthetic branches explains most debugger type behavior.

### FILE: `sources/gaming/wine/programs/winedbg/winedbg.c`
- **Purpose:** Program entrypoint and global session manager (state, process/thread/module registries, CLI mode dispatch, console I/O, dbghelp options).
- **Important symbols/config:**
  - Globals: `dbg_curr_process`, `dbg_curr_thread`, `dbg_context`, `dbg_process_list`, `dbg_internal_vars`
  - Lifecycle: `dbg_add_process/thread`, `dbg_del_process/thread`, `dbg_init`, `dbg_load_module`, `dbg_unload_module`
  - CLI flow in `main`: default/attach/launch/minidump/`--gdb`/`--auto`/`--command`/`--file`/`--exec`
  - User options via `dbg_set_option`: `module_load_mismatched`, `symbol_picker`, `data_model`
- **Dependencies:** Win32 process/debug APIs, registry (internal vars persistence), DbgHelp, backend CPU modules (`be_i386`, `be_x86_64`, `be_arm`, `be_arm64`), parser/gdb proxy.
- **Integration role:** Orchestrator connecting backend targets (`tgt_active`, `tgt_minidump`, etc.) to command parser and user interaction.
- **Risks/edge cases:**
  - Heavy global mutable state; multi-process behavior is limited and partly noted as FIXME.
  - WOW64 restart path (`restart_if_wow64`) can affect operational assumptions.
  - Output buffering (`dbg_outputA`) relies on newline/full-buffer flushing behavior.
- **Study notes:** Read with `tgt_active.c`: this file provides object model + dispatch; active backend provides event loop semantics.

### FILE: `sources/gaming/wine/programs/winedbg/winedbg.man.in`
- **Purpose:** User manual for modes, options, commands, formats, and environment variables.
- **Important symbols/config:** Documents `--gdb`, `--auto`, `--minidump`, command families (`attach`, `detach`, `break`, `print`, `info`, `monitor`), and `WINE_GDB`.
- **Dependencies:** Tracks debugger CLI and command parser behavior; should stay aligned with `main` and command handlers.
- **Integration role:** External contract for users/distributions; defines expected UX and supported workflows.
- **Risks/edge cases:**
  - Can drift from implementation (especially advanced/legacy command semantics).
  - Formatting markup is dense; small roff mistakes can break rendered sections.
- **Study notes:** Good checklist for feature parity auditing against current code paths.

### FILE: `sources/gaming/wine/programs/winedbg/winedbg.manifest`
- **Purpose:** Windows application manifest for `winedbg.exe`.
- **Important symbols/config:**
  - Assembly identity: `Wine.Winedbg`
  - Dependency on `Microsoft.Windows.Common-Controls` v6
  - DPI setting: `<dpiAware>true</dpiAware>`
- **Dependencies:** Windows loader/UI subsystem manifest consumption.
- **Integration role:** Enables modern common controls and DPI awareness for debugger UI dialogs.
- **Risks/edge cases:** Minimal; only risk is mismatch with runtime UI expectations on older systems.
- **Study notes:** Relevant mainly for auto/crash dialog presentation, not core debugger logic.

### FILE: `sources/gaming/wine/programs/winedbg/winedbg.rc`
- **Purpose:** Resource definitions for crash UI in auto mode (menus, localized strings, dialogs, manifest embedding).
- **Important symbols/config:**
  - Menu `IDM_DEBUG_POPUP`, command IDs (`ID_DEBUG`, `ID_DETAILS`, `ID_SAVEAS`)
  - Strings (`IDS_AUTO_CAPTION`, `IDS_INVALID_PARAMS`, etc.)
  - Dialogs: `IDD_CRASH_DLG`, `IDD_DETAILS_DLG`
  - Manifest resource inclusion: `1 RT_MANIFEST winedbg.manifest`
- **Dependencies:** `resource.h`, Windows dialog controls (including `SysLink`), runtime code in auto-mode UI helpers.
- **Integration role:** Front-end assets for non-interactive crash capture flow (`dbg_active_auto`).
- **Risks/edge cases:** Hardcoded English/default strings and fixed dialog text may limit localization and dynamic layout robustness.
- **Study notes:** Pair with auto-mode logic to map UI actions (`Debug`, `Details`, `Save As`) to control flow and output generation.

