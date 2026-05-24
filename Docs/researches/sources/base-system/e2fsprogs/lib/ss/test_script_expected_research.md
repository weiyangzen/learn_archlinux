# Research: sources/base-system/e2fsprogs/lib/ss/test_script_expected

Source group: `group-001540-57a801a9a8c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/lib/ss/Android.bp`
- Purpose: Soong build definition for Android-hosted `libext2_ss`.
- Important symbols/config: `cc_library { name: "libext2_ss", host_supported: true, unique_host_soname: true }`; source list matches core ss implementation; exports local include dir.
- Dependencies: `shared_libs: ["libext2_com_err"]`, `header_libs: ["libext2-headers"]`, defaults `e2fsprogs-defaults`.
- Integration role: Android-side equivalent of autotools build for the ss library.
- Risks/study notes: Keep source list in sync with non-Android build files to avoid drift.

### `sources/base-system/e2fsprogs/lib/ss/Makefile.in`
- Purpose: Autotools build/install/test script for `libss`, shared/static variants, generator tooling, and regression test.
- Important symbols/config: `OBJS`, `SRCS`, `ELF_*`, `BSDLIB_*`; generators `mk_cmds` and `compile_et`; install targets for headers/data/man/pkg-config.
- Dependencies: `-lcom_err`, optional `$(DLOPEN_LIB)`; yacc for `ct.y`; sed/awk for command table generation.
- Integration role: Primary non-Android production build path plus `test_ss` regression harness (`test_script` diff).
- Risks/study notes: Mixed generated artifacts (`ss_err.c/h`, `std_rqs.c`) can break incremental/parallel builds if dependencies drift.

### `sources/base-system/e2fsprogs/lib/ss/ct_c.awk`
- Purpose: Second-stage compiler from normalized `.ct` stream into C request table source.
- Important symbols/config: Parses `BOR/sub/hlp/cmd/opt/EOR`; emits `ssuNNNNN` arrays and final `ss_request_table`.
- Dependencies: Consumes output of `ct_c.sed`; outputs include `<ss/ss.h>`.
- Integration role: Core of `mk_cmds` pipeline used to generate `std_rqs.c`/`test_cmd.c`.
- Risks/study notes: Minimal error handling (`#__ERROR_IN_FILE__` marker); assumes strict token format from sed stage.

### `sources/base-system/e2fsprogs/lib/ss/ct_c.sed`
- Purpose: First-stage parser/normalizer for `.ct` command table grammar.
- Important symbols/config: Canonicalizes multiline requests, strips comments, handles sugar (`unimplemented`, `unknown`), emits simplified markers for awk.
- Dependencies: POSIX sed behavior; consumed by `ct_c.awk`.
- Integration role: Defines accepted `.ct` syntax and parse error surfaces.
- Risks/study notes: Regex-driven parser is brittle for malformed/edge-case quoting; error recovery intentionally weak.

### `sources/base-system/e2fsprogs/lib/ss/data.c`
- Purpose: Defines global ss runtime storage.
- Important symbols/config: `ss_data **_ss_table`, `char *_ss_pager_name`.
- Dependencies: `ss_internal.h` type declarations.
- Integration role: Shared global state backing invocation lookup and pager selection.
- Risks/study notes: Global mutable state is process-wide and not thread-safe.

### `sources/base-system/e2fsprogs/lib/ss/error.c`
- Purpose: Error-context naming and reporting wrappers around `com_err`.
- Important symbols/config: `ss_name`, `ss_error`, compatibility `ss_perror`.
- Dependencies: `ss_info()` state, `com_err_va`, dynamic allocation.
- Integration role: Centralized user-visible error prefixing (`subsystem` or `subsystem (request)`).
- Risks/study notes: `ss_name` allocates on each call; callers rely on successful allocation for rich context.

### `sources/base-system/e2fsprogs/lib/ss/execute_cmd.c`
- Purpose: Command lookup/dispatch and line execution entrypoints.
- Important symbols/config: `check_request_table`, `really_execute_command`, `ss_execute_command`, `ss_execute_line`.
- Dependencies: `ss_parse`, `ss_info`, request tables, optional shell escape via `system()`.
- Integration role: Execution core bridging parsed argv to request handlers.
- Risks/study notes: `!` shell escape is powerful unless `escape_disabled`; no command abbreviation expansion implemented here.

### `sources/base-system/e2fsprogs/lib/ss/get_readline.c`
- Purpose: Optional runtime loading of readline/editline without hard link-time dependency.
- Important symbols/config: `DEFAULT_LIBPATH`, `SS_READLINE_PATH`, `ss_get_readline`, `ss_release_readline`.
- Dependencies: `dlopen/dlsym/dlclose`, symbols like `readline`, `add_history`, completion hooks.
- Integration role: Enables interactive line editing/history/completion when available.
- Risks/study notes: Dynamic symbol mismatch across readline/editline variants can silently degrade features.

### `sources/base-system/e2fsprogs/lib/ss/help.c`
- Purpose: Implements `help` command and info-directory management.
- Important symbols/config: `ss_help`, `ss_add_info_dir`, `ss_delete_info_dir`; help files resolved as `<dir>/<topic>.info`.
- Dependencies: filesystem ops (`open`, `opendir`), pager via `ss_page_stdin`, fork/wait.
- Integration role: Runtime help subsystem, configurable per invocation.
- Risks/study notes: Manual string allocation/concatenation patterns; help lookup requires directory list initialization.

### `sources/base-system/e2fsprogs/lib/ss/invocation.c`
- Purpose: Lifecycle management for subsystem invocation contexts.
- Important symbols/config: `ss_create_invocation`, `ss_delete_invocation`; initializes prompt, request-table list, flags, readline hooks.
- Dependencies: global `_ss_table`, error-table init, optional `ss_get_readline`.
- Integration role: Entrypoint for consumers to register a command subsystem instance.
- Risks/study notes: On failure path, `free(table)` after realloc attempts can be subtle; process-global table model is non-thread-safe.

### `sources/base-system/e2fsprogs/lib/ss/list_rqs.c`
- Purpose: Implements `list_requests` command with pager output formatting.
- Important symbols/config: skips entries with `SS_OPT_DONT_LIST`; column spacing to 25 chars.
- Dependencies: `ss_pager_create`, stdio stream from pager fd, signals and wait.
- Integration role: Built-in discoverability for command tables.
- Risks/study notes: Signal/pager handling is legacy-style; output formatting assumes short ASCII command names.

### `sources/base-system/e2fsprogs/lib/ss/listen.c`
- Purpose: Interactive REPL loop (`ss_listen`) plus quit/abort and readline completion support.
- Important symbols/config: `listen_jmpb`/SIGINT longjmp recovery, `ss_abort_subsystem`, `ss_quit`, `ss_rl_completion`.
- Dependencies: `ss_execute_line`, optional readline callbacks, global `current_info`.
- Integration role: Main interactive UX for subsystems.
- Risks/study notes: Uses global static state and `longjmp` signal flow; not reentrant/thread-safe.

### `sources/base-system/e2fsprogs/lib/ss/mit-sipb-copyright.h`
- Purpose: Shared legacy MIT SIPB license text header.
- Important symbols/config: none (comment-only file).
- Dependencies: none.
- Integration role: Historical/legal reuse artifact.
- Risks/study notes: Ensure license aggregation remains consistent with modern packaging metadata.

### `sources/base-system/e2fsprogs/lib/ss/mk_cmds.1`
- Purpose: Manpage for `mk_cmds` command-table compiler.
- Important symbols/config: documents `.ct` grammar (`command_table`, `request/unimplemented`, `end`).
- Dependencies: references `ss(3)`, historical yacc-based implementation note.
- Integration role: Developer documentation for generated request tables.
- Risks/study notes: Mentions parser limitations; docs should track actual sed/awk behavior.

### `sources/base-system/e2fsprogs/lib/ss/mk_cmds.sh.in`
- Purpose: Installed script wrapper that runs sed+awk pipeline to generate `.c` from `.ct`.
- Important symbols/config: locale forced to `C`; `_SS_DIR_OVERRIDE`; template checks for `ct_c.sed`/`ct_c.awk`.
- Dependencies: shell, `sed`, `awk`, `grep`, `basename`.
- Integration role: Build-time generator used by `Makefile` for standard/test command tables.
- Risks/study notes: Uses shell substitutions and temp file `ct$$.c`; failures signaled by inserted `#__ERROR_IN_FILE__`.

### `sources/base-system/e2fsprogs/lib/ss/pager.c`
- Purpose: Pager process creation and secure environment variable access.
- Important symbols/config: `ss_safe_getenv`, `ss_pager_create`, `ss_page_stdin`, fallback pager `"more"`.
- Dependencies: uid/gid checks, `prctl` dumpable check, `secure_getenv` variants, fork/pipe/exec.
- Integration role: Shared paging backend for help/list operations.
- Risks/study notes: Security-sensitive env handling is deliberate; fallback copies stdin to stdout if pager exec fails.

### `sources/base-system/e2fsprogs/lib/ss/parse.c`
- Purpose: In-place tokenizer for command lines with quote handling.
- Important symbols/config: parse modes `WHITESPACE/TOKEN/QUOTED_STRING`, `NEW_ARGV` realloc macro, doubled-quote escape.
- Dependencies: mutable input buffer, `ss_error` for quote errors.
- Integration role: Front-end parsing for `ss_execute_line`.
- Risks/study notes: Modifies input string contents; callers must pass writable buffers.

### `sources/base-system/e2fsprogs/lib/ss/prompt.c`
- Purpose: Prompt getter/setter helpers.
- Important symbols/config: `ss_set_prompt`, `ss_get_prompt`.
- Dependencies: `ss_info`.
- Integration role: Allows subsystem-specific prompt customization.
- Risks/study notes: Setter stores pointer directly (no copy), so caller manages lifetime.

### `sources/base-system/e2fsprogs/lib/ss/request_tbl.c`
- Purpose: Runtime insertion/removal of request tables.
- Important symbols/config: `ss_add_request_table(position)`, `ss_delete_request_table`.
- Dependencies: `realloc` on `info->rqt_tables`, `SS_ET_TABLE_NOT_FOUND`.
- Integration role: Extensibility mechanism for layering built-in and app-specific commands.
- Risks/study notes: Deletion logic sets `code_ptr=0` on any retained entry, which may mask “target not found” semantics.

### `sources/base-system/e2fsprogs/lib/ss/requests.c`
- Purpose: Built-in utility command handlers (`identify`, name/version, unimplemented).
- Important symbols/config: `ss_self_identify`, `ss_subsystem_name`, `ss_subsystem_version`, `ss_unimplemented`.
- Dependencies: `ss_info`, `ss_perror`.
- Integration role: Backing functions referenced by generated standard command table.
- Risks/study notes: Straightforward; behavior defined mostly by `.ct` wiring and flags.

### `sources/base-system/e2fsprogs/lib/ss/ss.h`
- Purpose: Public API for libss consumers.
- Important symbols/config: `ss_request_entry`, `ss_request_table`, `SS_OPT_*`, invocation/execute/listen APIs.
- Dependencies: generated `ss_err.h`; ABI field `version` in request table structs.
- Integration role: External contract apps compile against.
- Risks/study notes: Some historical types/macros (`ss_argv_t`, `__SS_PROTO`) reflect pre-ANSI portability constraints.

### `sources/base-system/e2fsprogs/lib/ss/ss.pc.in`
- Purpose: `pkg-config` metadata template for libss.
- Important symbols/config: `Requires.private: com_err`, include flags for both `${includedir}/ss` and `${includedir}`.
- Dependencies: autotools substitution vars and `@DLOPEN_LIB@`.
- Integration role: Downstream build integration for consumers.
- Risks/study notes: Private libs must stay aligned with actual link requirements.

### `sources/base-system/e2fsprogs/lib/ss/ss_err.et`
- Purpose: Error-table source for ss-specific error codes/messages.
- Important symbols/config: `SS_ET_*` constants including command-not-found, EOF, escape-disabled, unimplemented.
- Dependencies: processed by `compile_et` into `ss_err.c`/`ss_err.h`.
- Integration role: Shared symbolic errors across library modules and user-facing diagnostics.
- Risks/study notes: Message changes affect tests/UX; code ordering impacts generated numeric values.

### `sources/base-system/e2fsprogs/lib/ss/ss_internal.h`
- Purpose: Internal runtime structures and private APIs.
- Important symbols/config: `ss_data` (core state), `ss_info` macro, globals `_ss_table`/`_ss_pager_name`, internal function declarations.
- Dependencies: `ss.h`, libc headers, optional signal compatibility macros.
- Integration role: Connects all implementation units around shared mutable state.
- Risks/study notes: Internal API exposes many globals/macros; strong coupling makes refactors delicate.

### `sources/base-system/e2fsprogs/lib/ss/std_rqs.ct`
- Purpose: Declarative standard command table source for built-in requests.
- Important symbols/config: table `ss_std_requests`; commands like `.`, `help`, `?`, `quit`; several marked `unimplemented`.
- Dependencies: compiled by `mk_cmds` into C table.
- Integration role: Canonical baseline commands added by callers (e.g., test program inserts at position 1).
- Risks/study notes: Flag choices (`dont_list`, `dont_summarize`) directly affect discoverability/output.

### `sources/base-system/e2fsprogs/lib/ss/test_cmd.ct`
- Purpose: Minimal test command table for harness command `test_cmd/test`.
- Important symbols/config: table `test_cmds`, single `request test_cmd`.
- Dependencies: compiled by `mk_cmds`.
- Integration role: App-specific command set used by `test_ss`.
- Risks/study notes: Good minimal fixture for parser/dispatch validation.

### `sources/base-system/e2fsprogs/lib/ss/test_script`
- Purpose: Input script for regression test run.
- Important symbols/config: sequence of valid/invalid commands and post-quit behavior.
- Dependencies: consumed by `test_ss -f`.
- Integration role: Exercises parsing, dispatch, unknown-command errors, and quit semantics.
- Risks/study notes: Sensitive to output formatting and error text changes.

### `sources/base-system/e2fsprogs/lib/ss/test_script_expected`
- Purpose: Golden expected output for regression diff.
- Important symbols/config: includes prompt echo lines, hello output, and “Command not found” lines.
- Dependencies: compared in `Makefile` `check` target.
- Integration role: Prevents behavior regressions in CLI execution path.
- Risks/study notes: Brittle to wording/format changes in `ss_perror`/messages.

### `sources/base-system/e2fsprogs/lib/ss/test_ss.c`
- Purpose: Standalone test harness for libss interactive/scripted execution.
- Important symbols/config: `main` creates invocation, adds `ss_std_requests`, supports `-R` and `-f`; `test_cmd` prints args.
- Dependencies: `ss.h`, generated `test_cmds`, `com_err` via ss error path.
- Integration role: Validates invocation lifecycle, command table stacking, parser/executor flow.
- Risks/study notes: Uses process exit counts from command failures; good entrypoint for studying runtime behavior end-to-end.

