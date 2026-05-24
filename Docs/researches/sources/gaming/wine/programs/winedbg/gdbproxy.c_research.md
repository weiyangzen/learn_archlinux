# Research: sources/gaming/wine/programs/winedbg/gdbproxy.c

Source group: `group-020449-e246adb63772`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/programs/winedbg/expr.c`
- **Purpose:** Builds, evaluates, prints, clones, and frees expression ASTs for `winedbg` commands (`print`, break conditions, address expressions, etc.).
- **Important symbols/config:**
  - `struct expr` tagged union (`EXPR_TYPE_*`) for constants, symbols, vars, unary/binary ops, struct/member access, casts, calls.
  - Static arena allocator: `expr_list[4096]`, `next_expr_free`, `expr_alloc()`, `expr_free_all()`.
  - Evaluator: `expr_eval()` returns `struct dbg_lvalue`, raises debugger exceptions (`DEBUG_STATUS_*`) on errors.
  - Printing: `expr_print()` reconstructs textual form.
  - Ownership split: arena-built nodes vs heap-based `expr_clone()` / `expr_free()`.
- **Dependencies:** `debugger.h`, `expr.h`, symbol/type/memory helpers (`symbol_get_lvalue`, `types_*`, `memory_*`, `dbg_get_internal_var`), backend globals (`dbg_curr_process`, `dbg_context`, etc.).
- **Integration role:** Core semantic layer between parser/tokenizer and debugger runtime value system.
- **Risks:**
  - Arena is fixed-size (4096 bytes), guarded by `assert` only.
  - `expr_alloc_func_call` accepts varargs into fixed `arg[5]` without local bounds check.
  - Function-call evaluation path is disabled (`#if 0`), still returns placeholder type flow.
  - Operator naming is non-intuitive (`EXP_OP_NOT` => logical `!`, `EXP_OP_LNOT` => bitwise `~`).
- **Study notes:** Trace how parser enforces arg count/operator mapping and where `expr_free_all()` lifetime boundaries are called per command loop.

### `sources/gaming/wine/programs/winedbg/expr.h`
- **Purpose:** Defines numeric opcode constants (`EXP_OP_*`) used by expression parser/evaluator/printer.
- **Important symbols/config:** Logical/bitwise/comparison/arithmetic/addressing/segment ops (`LOR`, `ARR`, `SEG`, etc.).
- **Dependencies:** Consumed by `expr.c` and parser code.
- **Integration role:** Contract layer for AST op encoding.
- **Risks:** Opcode values are ABI-like within debugger internals; mismatches with parser tables silently mis-evaluate expressions.
- **Study notes:** Verify parser precedence tables line up with these opcodes.

### `sources/gaming/wine/programs/winedbg/gdbproxy.c`
- **Purpose:** Implements GDB Remote Serial Protocol bridge for Wine debuggees (attach/launch, packet handling, memory/register access, break/watchpoints, thread control).
- **Important symbols/config:**
  - `struct gdb_context`: socket IO state, packet buffers, thread selectors, debug event state, qXfer cache.
  - Packet pipeline: `fetch_data()` -> `extract_packets()` -> `packet_entries[]` dispatch.
  - Reply helpers: checksum, escaping, hex conversion, `reply_buffer`.
  - Debug-loop control: `wait_for_debuggee()`, `handle_debug_event()`, `handle_step_or_continue()`.
  - Break/watchpoint tracking: `struct gdb_xpoint`, backend `insert_Xpoint/remove_Xpoint`.
  - qXfer handlers: `libraries`, `threads`, `features` (`target.xml`), `exec-file`.
  - Capability/transport options: `QStartNoAckMode`, `--no-start`, `--with-xterm`, `--port`.
- **Dependencies:** Win32 debug API/events, Winsock, Toolhelp, DbgHelp (`Sym*`), Wine backend CPU/process abstractions.
- **Integration role:** External debugger interoperability surface; translates GDB protocol operations into Wine debugger backend operations.
- **Risks:**
  - Heavy `assert` usage (packet/register assumptions) can terminate proxy on malformed input.
  - Several protocol features are partial/unimplemented (e.g., continue-at-address warnings, tracepoints unsupported).
  - Some memory/register operations return generic errors; partial writes currently return `OK` with FIXME.
  - Shared mutable packet buffers + in-place parsing (`*ptr='\0'`) require careful sequencing.
- **Study notes:** Follow packet handlers `q`, `vCont`, `Z/z`, and qXfer caching reset rules for correctness under multi-packet clients.

### `sources/gaming/wine/programs/winedbg/info.c`
- **Purpose:** Implements `help`/`info` command family for debugger introspection (modules, classes, windows, processes, threads, exceptions, system, memory maps, segments, channels).
- **Important symbols/config:**
  - User help text: `print_help()`, `info_help()`.
  - Module inventory: `info_win32_module()` with `SymEnumerateModules64`, `wine_get_module_information`, container logic (`ELF/Mach-O` embedding `PE`).
  - Process/thread snapshots via Toolhelp.
  - Window/class dumps using Win32 APIs (`GetClassInfoExA`, `GetWindow*`).
  - Exception rendering: `info_win32_exception()` maps exception codes to readable diagnostics.
  - Runtime channel toggles: `info_wine_dbg_channel()` edits `__wine_debug_channel` flags in debuggee memory.
  - System summary: machine/guest support and host info (`RtlWow64GetProcessMachines`, `wine_get_host_version`).
- **Dependencies:** `debugger.h`, Win32 GUI/process APIs, DbgHelp and Wine extensions.
- **Integration role:** Human-facing diagnostics layer for live and attached/minidump debugging modes.
- **Risks:**
  - Many commands require active debuggee; behavior differs in minidump/non-active modes.
  - Several fixed-size buffers and truncated name fields.
  - Some outputs rely on assumptions (thread ordering in snapshots, endian comments in extra-byte dumps).
- **Study notes:** Compare active-debuggee vs attached-dump code paths to understand feature gaps.

### `sources/gaming/wine/programs/winedbg/intvar.h`
- **Purpose:** Declares debugger internal variables via `INTERNAL_VAR(...)` macro table.
- **Important symbols/config:** Break behavior toggles (`BreakOnFirstChance`, `BreakOnDllLoad`, etc.), context vars (`ThreadId`, `ProcessId`), policy flags (`AlwaysShowThunks`, `ShowCrashDialog`).
- **Dependencies:** Consumed by the macro-expansion site in debugger core; uses type IDs like `dbg_itype_unsigned_int32`.
- **Integration role:** Central switchboard for runtime debugger behavior and `$var` expression support.
- **Risks:** Macro-table pattern hides generated storage/accessors; changes require checking all expansion sites.
- **Study notes:** Locate where `INTERNAL_VAR` is defined to understand default initialization and mutability semantics.

### `sources/gaming/wine/programs/winedbg/memory.c`
- **Purpose:** Memory/value IO primitives plus display/disassembly utilities for debugger commands (`x`, `print`, disasm, register fetch helpers).
- **Important symbols/config:**
  - Address conversion: `memory_to_linear_addr`, `be_cpu_linearize`, `be_cpu_build_addr`.
  - Typed IO: `memory_read_value`, `memory_write_value`, `memory_fetch/store_integer`, `memory_fetch/store_float`.
  - String helpers: `memory_get_string`, `memory_get_string_indirect`.
  - Printing: `print_basic`, `print_address*`, enum/typed formatting via `types_*`.
  - Disassembly: Capstone setup (`cs_mem`, `memory_disasm_one_x86_insn`, `memory_disasm_one_insn`).
- **Dependencies:** `debugger.h`, backend CPU hooks, `types_*`, DbgHelp symbol APIs, Capstone.
- **Integration role:** Shared low-level substrate used by expression evaluation, stack/symbol reporting, and interactive inspection commands.
- **Risks:**
  - Several explicit little-endian assumptions (bitfields/integer write/read behavior).
  - Float representation assumed compatible between debugger and debuggee.
  - Some fixed-size temp buffers for strings/disasm context.
- **Study notes:** Validate non-x86 architectures rely on backend `be_cpu->disasm_one_insn`; x86 capstone path is architecture-specific helper.

### `sources/gaming/wine/programs/winedbg/resource.h`
- **Purpose:** Numeric IDs for dialog/menu/string resources used by debugger UI/crash dialogs.
- **Important symbols/config:** Dialog IDs (`IDD_CRASH_DLG`, `IDD_DETAILS_DLG`), control IDs, popup/menu command IDs (`ID_DEBUG`, `ID_SAVEAS`), string IDs (`IDS_*`).
- **Dependencies:** Win32 resource compiler and UI code.
- **Integration role:** Stable identifier mapping between `.rc` resources and C handlers.
- **Risks:** ID collisions if extended without coordination; shared numeric ranges are tight.
- **Study notes:** Cross-check corresponding `.rc` and dialog handling code for actual usage.

### `sources/gaming/wine/programs/winedbg/source.c`
- **Purpose:** Source file path management and line listing for debugger `list` operations.
- **Important symbols/config:**
  - Search path list: `source_show_path`, `source_add_path`, `source_nuke_path`.
  - Cached file metadata: `struct open_file_list` with original path, resolved path, line-offset table.
  - File mapping: `source_map_file` / `source_unmap_file`.
  - Listing engine: `source_display`, `source_list`, `source_list_from_addr`.
- **Dependencies:** `debugger.h`, filesystem/Win32 mapping APIs, DbgHelp line lookup (`SymGetLineFromAddr64`).
- **Integration role:** Bridges symbol line info to actual source text display with path fallback and caching.
- **Risks:**
  - Interactive path prompt only in interactive mode; non-interactive path failures are cached as unresolved.
  - Fixed buffer sizes and manual line-indexing logic.
  - Cached `source_current_file` copy assumes destination storage is sufficiently sized.
- **Study notes:** Confirm lifecycle cleanup via `source_free_files()` and process teardown.

### `sources/gaming/wine/programs/winedbg/stack.c`
- **Purpose:** Stack dump/backtrace/frame navigation and frame-scoped symbol context management.
- **Important symbols/config:**
  - Stack dump command: `stack_info()`.
  - Frame selection/scope: `stack_set_frame_internal`, `stack_set_frame`, `stack_set_local_scope`.
  - Unwinding: `stack_fetch_frames()` via `StackWalkEx`.
  - Backtrace printers: `backtrace`, `stack_print_addr_and_args`.
  - Cross-thread/process traces: `backtrace_tid`, `backtrace_all_active`, `backtrace_all_attached`, `stack_backtrace`.
- **Dependencies:** `debugger.h`, DbgHelp stack/symbol APIs, Toolhelp, process IO hooks.
- **Integration role:** Core call-stack and locals context provider for many debugger commands.
- **Risks:**
  - Heuristic `is_ctx_valid` inference may be fragile across architectures/unwinders.
  - `bt all` path may attach/detach processes dynamically; operationally heavy and side-effectful.
  - Suspend/resume failures produce partial results.
- **Study notes:** Inspect `dbg_process->process_io->fetch_thread_context` behavior for dump-mode vs live-mode backtraces.

### `sources/gaming/wine/programs/winedbg/symbol.c`
- **Purpose:** Symbol resolution and local-value materialization for expressions, breakpoints, locals display, and symbol info commands.
- **Important symbols/config:**
  - Symbol-to-lvalue conversion: `fill_sym_lvalue()` handles register, regrel, frame-local, TLS, constant, absolute cases.
  - TLS resolution: `fetch_tls_lvalue()` uses module TLS index and TEB storage layout (includes wow64 offset handling).
  - Lookup pipeline: `symbol_get_lvalue()` with module-qualified/global/local enumeration and thunk handling.
  - Ambiguity resolvers: `symbol_picker_interactive`, `symbol_picker_scoped`, `symbol_current_picker`.
  - Additional utilities: `symbol_get_line`, `symbol_get_function_line_status`, `symbol_info_locals`, `symbol_info`.
- **Dependencies:** `debugger.h`, DbgHelp `SymEnumSymbols`/line APIs, stack frame context, memory helpers, Wine-specific symbol options.
- **Integration role:** Central name-resolution layer used by expression evaluation, breakpoint placement, backtrace arg/local rendering.
- **Risks:**
  - Hard cap `NUMDBGV` (100) truncates ambiguous matches.
  - TLS math and TEB layout assumptions are architecture/wow64-sensitive.
  - Several fallback/heuristic branches (underscore-prefixed names, thunk filtering) can hide unexpected symbol binding.
- **Study notes:** Review where `symbol_current_picker` is switched (interactive vs scoped) to understand non-interactive/batch behavior.

