# Chunk Research: `sources/base-system/e2fsprogs/config/ltmain.sh` (bytes 262144-327114)

## Scope
- Source file: `sources/base-system/e2fsprogs/config/ltmain.sh`
- Chunk id: `chunk-609d0ddcf25d-00002-of-00002`
- Byte range: `262144-327114` (file tail)
- Approx. covered lines: `9194-11249`
- Coverage in this chunk:
  - Tail portion of `func_mode_link` logic (library/object/program link branches, old archive generation, `.la` metadata emission)
  - Full definition of `func_mode_uninstall`
  - Main-mode dispatch/termination logic for `link|relink|uninstall|clean`
  - Embedded libtool TAG config snippets at EOF (`disable-shared`, `disable-static`)

## Visible APIs / Entry Points

### Functions defined in this chunk
- `func_mode_uninstall ()` (starts near line 11038)
  - Purpose: implements `--mode=uninstall` and `--mode=clean` file removal behavior for `.la`, `.lo`, and wrapper/program artifacts.
  - Inputs: CLI args through `$@`, global mode/state variables (`opt_mode`, `objdir`, etc.).
  - Outputs/effects: filesystem deletion, post-uninstall command execution, `exit_status` propagation.

### Dispatch points using APIs defined elsewhere
- `if test link = "$opt_mode" || test relink = "$opt_mode"; then func_mode_link ...; fi`
- `if test uninstall = "$opt_mode" || test clean = "$opt_mode"; then func_mode_uninstall ...; fi`
- Final executor:
  - errors on missing/invalid `opt_mode` and `exec_cmd`
  - `eval exec "$exec_cmd"` if present

## Key Data / Configuration Surfaces

### Library metadata emitted to `.la`
This chunk writes libtool archive content with fields:
- `dlname`
- `library_names`
- `old_library`
- `inherited_linker_flags`
- `dependency_libs`
- `weak_library_names`
- version triplet: `current`, `age`, `revision`
- install state: `installed`, `libdir`
- module portability flag: `shouldnotlink`
- runtime loader lists: `dlopen`, `dlpreopen`
- optional `relink_command` when `installed=no` and relink needed

### Behavior control variables consumed heavily
- Build/link mode toggles:
  - `build_libtool_libs`, `build_old_libs`, `module`, `export_dynamic`, `preload`, `thread_safe`, `need_relink`, `fast_install`, `hardcode_action`, `no_install`
- Dependency and path state:
  - `deplibs`, `dependency_libs`, `compile_deplibs`, `finalize_deplibs`, `notinst_path`, `compile_rpath`, `finalize_rpath`, `perm_rpath`, `finalize_perm_rpath`
- Platform selectors:
  - `host`, `host_os`, `tagname`, `MACOSX_DEPLOYMENT_TARGET`
- Toolchain command templates:
  - `archive_cmds`, `archive_expsym_cmds`, `module_cmds`, `module_expsym_cmds`, `reload_cmds`, `old_archive_cmds`, `old_archive_from_new_cmds`, `postlink_cmds`, `prelink_cmds`, `export_symbols_cmds`
- Runtime path/env injection:
  - `hardcode_libdir_flag_spec`, `hardcode_libdir_separator`, `runpath_var`, `shlibpath_var`, `compile_shlibpath`, `finalize_shlibpath`
- Symbol/export handling:
  - `export_symbols`, `export_symbols_regex`, `include_expsyms`, `always_export_symbols`, `orig_export_symbols`, `global_symbol_pipe`

### EOF tag configuration blocks (data at rest)
- `disable-shared` block forces:
  - `build_libtool_libs=no`
  - `build_old_libs=yes`
- `disable-static` block computes:
  - `build_old_libs` from `build_libtool_libs`

These are literal embedded configuration fragments that upstream tooling may parse/edit.

## Control Flow and Logic Summary

### 1) Dependency filtering and normalization for shared libs (inside `func_mode_link` tail)
- Deduplicates `dlfiles` and `dlprefiles`.
- Optionally appends `-lc` (host-conditional).
- Rewrites/filters `deplibs` into `newdeplibs` via `deplibs_check_method` variants:
  - `pass_all`
  - `test_compile` (compile + `ldd` probing)
  - `file_magic*` (scan candidate libs and verify by magic command/regex)
  - `match_pattern*` (path/name regex based)
  - `none|unknown|*` (drop inter-library deps with warnings)
- On dropped deps:
  - may degrade to static/module fallback depending on `module`, `allow_undefined`, `build_old_libs`.
- Darwin/Rhapsody transforms:
  - `System.ltframework` placeholder mapping and eventual conversion back to `-framework` syntax.
- Reorders `-L...` so not-yet-installed paths in `notinst_path` come first.

### 2) Shared library link artifact assembly
- Computes `library_names`, `realname`, `soname`, `dlname`.
- Builds export list when needed:
  - direct command execution, nm file-list mode, or fallback to reloadable object strategy if command length exceeds `max_cmd_len`.
- Handles extremely long link lines by:
  - GNU ld `INPUT(...)` script, or
  - linker file-list (`file_list_spec`), or
  - piecewise reloadable object chain creation and concatenated commands.
- Executes archive/module commands, creates symlink aliases to real library names.
- Relink mode backup/restore mechanism:
  - saves `realname` as `${realname}U`, uses `${realname}T` staging, restores on failure.

### 3) `obj` branch handling (still inside link mode)
- Warns that many flags (`-dlopen`, `-l`, `-L`, `-rpath`, `-R`, version/release info) are ignored for object targets.
- Validates `.lo` constraints and forbids non-libtool object mixing in that path.
- Runs `reload_cmds` for non-PIC and optionally PIC object production.
- Extracts convenience archives when needed.

### 4) `prog` branch handling (program targets)
- Normalizes output for cygwin `.exe` behavior.
- Applies host-specific linker behavior:
  - Darwin C++ bind-at-load for old deployment targets.
  - Framework placeholder conversions.
- Builds compile/finalize commands with resolved rpath/runpath/hardcode policy.
- Handles wrapper decision tree:
  - no wrapper if not needed / cross-host special cases
  - wrapper script or C wrapper generation for cygwin/mingw family
- Determines `link_command` vs `relink_command` based on `hardcode_action,fast_install`.

### 5) Old archive (`.a`/static) creation path
- Chooses source object sets based on `build_libtool_libs` mode (`convenience`, `module`, default).
- Extracts convenience and preloaded archives.
- Avoids duplicate basenames by copying to generated temp directory with unique `lt<counter>-<name>` names.
- Handles long command lines via:
  - archiver list file (`archiver_list_spec`) or
  - piecewise archive linking with deferred `RANLIB`.

### 6) `.la` file emission and installed/uninstalled variants
- Emits both uninstalled and installed pseudo-archives (`...` and `${name}i`) as needed.
- Rewrites `dependency_libs`, `dlfiles`, `dlprefiles` differently per `installed` state:
  - installed: resolve `.la` -> `${libdir}/<name>` with sysroot handling
  - uninstalled: convert to absolute paths based on `pwd`
- PE/DLL platforms adjust `dlname` placement relative to `bindir` (`../bin/...` heuristic fallback).
- Creates symlink in `$objdir` pointing back to generated `.la`.

### 7) `func_mode_uninstall` flow
- Parses rm flags (`-f`, other rm options) and target file list.
- For each file:
  - Derives `dir`, `odir`, `name`; tracks object dirs for potential cleanup in `clean` mode.
  - Skips missing files when forced.
  - `.la` path:
    - validates as libtool archive, sources it, removes library names and old library artifacts.
    - in `uninstall`, executes `postuninstall_cmds` / `old_postuninstall_cmds`.
  - `.lo` path:
    - validates and sources metadata, removes `pic_object` and `non_pic_object`.
  - default path (mostly `clean`):
    - detects wrappers and companion files (`lt-*`, `*S.$objext`, wrapper C source) and removes them.
- Attempts `rmdir` of accumulated object directories.
- Returns aggregated `exit_status`.

## External Dependencies (commands/tools and implied contracts)

### Shell commands and utils invoked in this chunk
- File/process tools: `rm`, `mv`, `cp`, `ln`, `ls`, `chmod`, `rmdir`, `sort`, `cat`, `pwd`, `expr`, `ldd`
- Text tools: `sed`, `egrep`, `grep`, `echo`
- Compiler/linker/runtime tools through vars: `$LTCC`, `$LTCFLAGS`, `$LD`, `$NM`, `$STRIP`, `$RANLIB`

### Internal helper functions assumed from earlier chunk(s)
Not defined in this byte range but used extensively:
- List/string ops: `func_append`, `func_arith`, `func_len`, `func_stripname`, `func_quote_for_eval`, `func_quote_for_expand`
- Path/tool conversions: `func_to_tool_file`, `func_relative_path`, `func_replace_sysroot`, `func_resolve_sysroot`, `func_basename`, `func_dirname`, `func_dirname_and_basename`
- Execution/logging/error: `func_show_eval`, `func_execute_cmds`, `func_verbose`, `func_warning`, `func_fatal_error`, `func_fatal_help`
- Libtool object/archive helpers: `func_extract_archives`, `func_lalib_p`, `func_ltwrapper_p`, `func_ltwrapper_executable_p`, `func_ltwrapper_scriptname`, `func_source`, `func_generate_dlsyms`, `func_dll_def_p`, `func_emit_wrapper`, `func_emit_cwrapperexe_src`

Correctness of this chunk depends on these contracts being satisfied in earlier file sections.

## Risks and Fragility Notes

- Command injection surface via `eval`:
  - Many command templates and variable substitutions (`archive_cmds`, `reload_cmds`, `relink_command`, wrapper scripts) pass through `eval`; malformed flags or untrusted variables can execute unintended shell code.
- Robustness under unusual filenames:
  - Multiple loops split on shell whitespace; while libtool usually controls argument quoting, spaces/newlines in some paths may still break behavior.
- Symlink traversal complexity in `file_magic*`:
  - Partial loop-avoidance exists, but comments acknowledge potential endless loops if links change during traversal.
- Heuristic dependency dropping:
  - `deplibs_check_method=none|unknown` may silently degrade linkage by dropping deps, only warning on stdout.
- Tool availability assumptions:
  - `ldd`, `sed`, `egrep`, `sort -u/-c` behaviors are platform-sensitive; failures can alter dependency decisions.
- Wrapper/cross-compilation edge cases:
  - Wrapper generation logic diverges by host/build; wrong environment classification may produce non-runnable artifacts.
- `.la` trust model in uninstall:
  - `func_source` on archive metadata assumes trusted local files; tampered `.la` could influence executed uninstall commands (`postuninstall_cmds`).

## Unresolved Cross-Chunk References

These references are used but not defined in this chunk and require chunk-00001 validation for full understanding:
- Function definitions listed in **External Dependencies** section.
- Initialization/default values for variables controlling major branches:
  - `deplibs_check_method`, `allow_libtool_libs_with_static_runtimes`, `allow_undefined`, `hardcode_into_libs`, `hardcode_action`, `fast_install`, `need_relink`, `module`, `with_gnu_ld`, `max_cmd_len`, `nm_file_list_spec`, `file_list_spec`, `archiver_list_spec`, `variables_saved_for_relink`, `magic`, `objdir`, `nonopt`, `exec_cmd`, `opt_mode`.
- Semantics of helper predicates:
  - `func_lalib_p`, `func_ltwrapper_p`, `func_dll_def_p` determine major safety and branch outcomes.
- Earlier parse pipeline that populates link-mode collections:
  - `convenience`, `old_convenience`, `old_deplibs`, `notinst_path`, `compile_*`/`finalize_*` lists.

Without the first chunk, these are only inferable by usage context, not guaranteed.

## Notable End-of-File Behavior
- If `opt_mode` is empty: immediate fatal help.
- If `exec_cmd` is empty after mode processing: fatal help (`invalid operation mode`).
- If `exec_cmd` exists: executes via `eval exec ...`; fallback exits `EXIT_FAILURE` if exec returns.
- File terminates with libtool tag config blocks and editor-local variables.
