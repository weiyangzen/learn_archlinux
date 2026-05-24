# Research: sources/gaming/wine/programs/cmd/Makefile.in

Source group: `group-020341-6587fe1a438c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/programs/cmd/Makefile.in`

- **Purpose:** Build definition for Wine’s `cmd.exe` module.
- **Important symbols/configuration:** `MODULE = cmd.exe`; `IMPORTS = shell32 user32 advapi32 kernelbase`; `EXTRADLLFLAGS = -mconsole -municode`; source list includes parser/execution/builtins/resources.
- **Dependencies:** Links against core Win32/Wine DLL layers needed for console, shell, registry, and process/file APIs.
- **Integration role:** Entry point wiring for the command interpreter binary; ties `batch.c`, `builtins.c`, `directory.c`, `wcmdmain.c`, and resources into one executable.
- **Risks:** Build/runtime behavior is sensitive to import set and unicode/console flags; missing or misordered sources/imports can break command behavior or resource availability.
- **Study notes:** Use this file to quickly scope “what composes cmd.exe” before deep-diving implementation files.

## FILE: `sources/gaming/wine/programs/cmd/batch.c`

- **Purpose:** Batch-script execution engine support: context stack, parameter parsing, `%~` modifier expansion, `CALL`/`GOTO` label resolution, and line input decoding.
- **Important symbols/configuration:**  
  `WCMD_batch_main_loop`, `WCMD_call_batch`, `WCMD_call`, `WCMD_goto`, `WCMD_find_label`, `WCMD_parameter_with_delims`, `WCMD_HandleTildeModifiers`; `batch_file` cache usage (`cache[8]`, `last_modified` invalidation), `shift_count`, `context` push/pop.
- **Dependencies:** Heavy use of globals/types from `wcmd.h` (`context`, `forloopcontext`, `param1`, `errorlevel`) and Win32 file/console APIs (`CreateFileW`, `SetFilePointerEx`, `GetFileTime`, `MultiByteToWideChar`).
- **Integration role:** Bridge between parser/executor and batch semantics; ensures nested `CALL` and label jumps operate with correct local state and argument shifting.
- **Risks:**  
  Static buffer returns (`WCMD_parameter_with_delims`) are not thread-safe/reentrant.  
  Complex `%~...` expansion and label scanning behavior is compatibility-sensitive and easy to regress.  
  Input path has explicit multibyte FIXME in byte-by-byte branch.  
  Correctness depends on global mutable state and careful context unwinding (`setlocal/endlocal` handling).
- **Study notes:** Start with context lifecycle (`push_batch_context`/`pop_batch_context`), then label cache (`find/insert/check_if_valid_label_cache`), then `%~` expansion rules.

## FILE: `sources/gaming/wine/programs/cmd/builtins.c`

- **Purpose:** Implements most CMD built-in commands and shared helpers (prompting, copy/delete/move, env stack, `set /a` expression evaluator, `assoc/ftype`, `mklink`, etc.).
- **Important symbols/configuration:**  
  `inbuilt[]` and `externals[]` command tables; `saved_environment`, `pushd_directories`, `verify_mode`; many entry points (`WCMD_copy`, `WCMD_delete`, `WCMD_directory`-adjacent helpers, `WCMD_setlocal/endlocal`, `WCMD_setshow_env`, `WCMD_start`, `WCMD_assoc`, `WCMD_mklink`).  
  Arithmetic parser stack types `OPSTACK`/`VARSTACK` and operators (`OP_ASSSIGN*`).
- **Dependencies:**  
  Relies on `wcmd.h` globals (`quals`, `param1`, `param2`, `context`, `errorlevel`, delayed expansion state).  
  Uses Win32 console/filesystem/registry/process/security APIs plus NT APIs for junction creation (`NtCreateFile`, reparse data).
- **Integration role:** Core command behavior layer invoked after parse/dispatch; translates shell syntax/flags into Win32 operations and updates shell state/errorlevel.
- **Risks:**  
  Large monolithic file with broad side effects and shared globals increases regression surface.  
  Several features explicitly partial/NYI (`copy` switches `/D /V /N /Z`, date/time setting, verify semantics).  
  Many command parsers are edge-case-heavy (quotes, wildcards, concat copy, overwrite prompting).  
  `set /a` parser is complex and mutation-based, making precedence/operand bugs likely if modified.
- **Study notes:** Map commands to functions first, then focus on high-risk clusters: `copy`, `delete`, `set /a`, `setlocal/endlocal`, and registry-backed `assoc/ftype`.

## FILE: `sources/gaming/wine/programs/cmd/cmd.rc`

- **Purpose:** Resource script for `cmd.exe`: icon plus localized/help/error strings.
- **Important symbols/configuration:**  
  `IDI_ICON1` icon resource; `STRINGTABLE` entries keyed by `WCMD_*` IDs (help text, prompts, errors, parser/runtime diagnostics).
- **Dependencies:** Includes `wcmd.h` for ID consistency; runtime uses `LoadStringW`/`WCMD_LoadMessage` in builtin implementations.
- **Integration role:** User-facing text source for help output, prompts, and error/status messages across commands.
- **Risks:** ID drift between `wcmd.h` constants, `inbuilt[]` ordering, and resource entries can misroute help/messages. Translatability and key-choice strings (`WCMD_YES/NO/ALL`) affect interaction logic.
- **Study notes:** Keep this in sync with builtin command indices and message IDs; this file is authoritative for command help text behavior.

## FILE: `sources/gaming/wine/programs/cmd/directory.c`

- **Purpose:** Implements `DIR` command output: filtering, sorting, formatting, recursion, pagination, totals, and reparse-target display.
- **Important symbols/configuration:**  
  Global option state (`paged_mode`, `recurse`, `wide`, `bare`, `shortname`, `usernames`, `separator`, sort/time mode).  
  `WCMD_directory`, `WCMD_list_directory`, `WCMD_dir_sort`, `WCMD_dir_trailer`, `WCMD_getfileowner`, `output_reparse_target`.  
  Date/time format normalization helpers (`init_date_format`, `init_time_format`).
- **Dependencies:** Win32 file APIs (`FindFirstFileW`, attributes/timestamps), locale formatting APIs, reparse-point IOCTLs, and shell output/paging helpers from cmd core.
- **Integration role:** Specialized formatter/executor for one of the most option-dense builtins; interacts with global qualifiers (`quals`) and environment (`DIRCMD`).
- **Risks:**  
  Many interacting flags and sort/group rules (`/O`, `/A`, `/T`, `/B`, `/W`, `/D`) make behavior fragile.  
  Uses global static state per invocation; unsuitable for concurrent command execution.  
  Path-length and recursion handling has explicit guard paths but still complex edge behavior.
- **Study notes:** Trace flow as: parse switches → build `DIRECTORY_STACK` targets → list/sort/output → recurse → trailer. Validate option precedence when modifying.

## FILE: `sources/gaming/wine/programs/cmd/wcmd.h`

- **Purpose:** Central interface/ABI for Wine cmd internals: AST model, return codes, global state, builtin prototypes, resource IDs, and shared utility helpers.
- **Important symbols/configuration:**  
  AST and parser structures (`CMD_NODE`, `CMD_OPERATOR`, `CMD_IF_CONDITION`, `CMD_FOR_CONTROL`, `CMD_REDIRECTION`).  
  Batch/env context structs (`batch_context`, `batch_file`, `env_stack`, `DIRECTORY_STACK`, `FOR_CONTEXT`).  
  Return-code contract (`RETURN_CODE_*`, `WCMD_is_break`).  
  Global mutable state declarations (`quals`, `param1`, `param2`, `errorlevel`, `context`, `delayedsubst`).  
  Command/resource ID constants (`WCMD_CALL...WCMD_EXIT`, message IDs).
- **Dependencies:** Windows/Wine headers; used by virtually all `programs/cmd/*.c` units.
- **Integration role:** Shared contract tying parser, executor, builtins, batch subsystem, and resources together.
- **Risks:** Tight coupling via globals and ID ordering invariants (notably builtin index alignment with resource/help tables). Structural changes here can ripple widely.
- **Study notes:** Treat as the canonical map of cmd architecture; verify index/ID synchronization whenever adding commands/messages.

