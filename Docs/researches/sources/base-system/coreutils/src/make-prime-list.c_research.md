# Research: sources/base-system/coreutils/src/make-prime-list.c

Source group: `group-001161-5041a92b40c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/coreutils/src/ls.c`
- **Purpose:** Main implementation of GNU `ls`/`dir`/`vdir`; handles option parsing, file collection/statting, sorting, formatting, color/hyperlink output, recursion, and dired metadata.
- **Important symbols/configuration:**  
  - `struct fileinfo`, `enum format/sort_type/time_type/indicator_style`, global flags like `print_with_color`, `dereference`, `recursive`, `directories_first`.  
  - `decode_switches()` centralizes CLI/env behavior (`LS_COLORS`, `TIME_STYLE`, `QUOTING_STYLE`, `COLUMNS`, `TABSIZE`, `LS_BLOCK_SIZE`).  
  - `calc_req_mask()` + `do_statx()` optimize metadata fetch when `statx` is available.
- **Dependencies:** Heavy gnulib/coreutils stack (`hash`, `mpsort`, `quote`, `human`, ACL/security context helpers, `dircolors`, `statx`, signal helpers).
- **Integration role:** Frontline user command with deep coupling to portability layers, locale, SELinux/ACL/capability handling, and terminal behavior.
- **Risks:** Large shared global state, many option interactions, subtle signal/color restoration paths, locale/width edge cases, recursion loop-detection correctness, and performance cliffs on huge dirs.
- **Study notes:** Trace flow `main -> decode_switches -> gobble_file/print_dir -> sort_files -> print_*`; separately study color parsing (`parse_ls_color`), quoting/width code, and statx mask minimization.

### FILE: `sources/base-system/coreutils/src/ls.h`
- **Purpose:** Declares runtime mode selector for shared `ls` binary behavior (`ls`, `dir`, `vdir` defaults).
- **Important symbols/configuration:** `enum ls_modes { LS_LS, LS_MULTI_COL, LS_LONG_FORMAT }`, external `ls_mode`.
- **Dependencies:** Consumed by `ls.c` and mode-specific frontends/wrappers.
- **Integration role:** Tiny but critical switch controlling default output format policy.
- **Risks:** Wrong `ls_mode` wiring changes user-visible defaults globally.
- **Study notes:** Find where `ls_mode` is defined per program entrypoint/symlink build target.

### FILE: `sources/base-system/coreutils/src/make-prime-list.c`
- **Purpose:** Build-time generator for prime/inverse tables used by factoring code.
- **Important symbols/configuration:**  
  - `struct prime { p, pinv, lim }`, `binvert()`, `process_prime()`, sieve in `main()`.  
  - `output_primes()` emits C macros (`WIDE_UINT_BITS`, `P(...)`, `SQUARE_OF_FIRST_OMITTED_PRIME`).
- **Dependencies:** Intentionally minimal libc-only (no gnulib/config include), supports `wide_uint` heuristic (`__int128` when available).
- **Integration role:** Produces generated source data consumed by arithmetic/factor modules.
- **Risks:** Generator correctness directly impacts primality/factor performance and correctness; portability heuristics around integer width/compiler behavior are delicate.
- **Study notes:** Verify emitted format matches consumer expectations in `factor.c`/related generated include.

### FILE: `sources/base-system/coreutils/src/mkdir.c`
- **Purpose:** Implements `mkdir` including `-p`, mode handling, verbose output, SELinux/SMACK context paths.
- **Important symbols/configuration:** `struct mkdir_options`, `make_ancestor()`, `process_dir()`, `savewd_process_files()`, `mode_compile/mode_adjust`.
- **Dependencies:** `mkdir-p.h`, `savewd`, mode parsing, SELinux/SMACK helpers.
- **Integration role:** Delegates recursive path creation to shared directory-creation helpers while layering CLI semantics.
- **Risks:** Context-setting split across ancestor/final component is explicitly imperfect; umask transitions must stay balanced; mode semantics differ for ancestors vs leaf.
- **Study notes:** Focus on `-p` path (`make_dir_parents`) and security-context branches (`--context`, `-Z`).

### FILE: `sources/base-system/coreutils/src/mkfifo.c`
- **Purpose:** Implements `mkfifo` with optional mode override and SELinux/SMACK context handling.
- **Important symbols/configuration:** option parsing for `-m`, `-Z/--context`; `newmode` derived via `mode_compile/mode_adjust`; per-target creation loop with `mkfifo` then optional `lchmod`.
- **Dependencies:** modechange, quote/error, SELinux/SMACK helpers.
- **Integration role:** Thin command wrapper around syscall + common permission/context logic.
- **Risks:** Post-create `lchmod` failure leaves FIFO created with possibly undesired mode; context defaulting errors are mostly non-fatal warnings depending path.
- **Study notes:** Compare mode/context behavior with `mknod` for consistency.

### FILE: `sources/base-system/coreutils/src/mknod.c`
- **Purpose:** Implements `mknod` for block/char devices and FIFOs, with mode and context options.
- **Important symbols/configuration:** operand arity logic (`expected_operands`), type dispatch (`b/c/u/p`), major/minor parsing via `xstrtoumax`, `makedev`, optional `lchmod`.
- **Dependencies:** modechange, SELinux/SMACK helpers, `xstrtol`.
- **Integration role:** Privileged node creation command; validates CLI strictly before syscall.
- **Risks:** Device-number portability and range checks are subtle; permission/context failures are high-impact for system setup scripts.
- **Study notes:** Review operand-count error paths and `TYPE` parsing shorthand behavior.

### FILE: `sources/base-system/coreutils/src/mktemp.c`
- **Purpose:** Safe temp file/dir name creation utility with template/suffix/tmpdir semantics.
- **Important symbols/configuration:** `count_consecutive_X_s`, `mkstemp_len`/`mkdtemp_len` wrappers over `gen_tempname_len`, `--tmpdir`, deprecated `-t`, `--suffix`, `--dry-run`.
- **Dependencies:** `tempname.h`, `filenamecat`, close-stream and quote helpers.
- **Integration role:** Security-sensitive temporary object creation frontend used widely in shell workflows.
- **Risks:** `--dry-run` is intentionally unsafe; template/suffix path validation complexity; output-write failure cleanup logic must prevent orphaned temp files.
- **Study notes:** Track template transformation order (suffix attach, X-count check, tmpdir join) and stdout-close cleanup path.

### FILE: `sources/base-system/coreutils/src/mv.c`
- **Purpose:** Implements `mv` including rename, cross-filesystem fallback copy+remove, backups, updates, exchange/no-copy, and target-directory logic.
- **Important symbols/configuration:** `cp_option_init`, `rm_option_init`, `do_move`, option interplay for `-i/-f/-n`, `--update`, `--backup`, `--exchange`, `--no-copy`.
- **Dependencies:** shared copy/remove engines (`copy.h`, `remove.h`), backup machinery, targetdir helpers, SELinux context integration, rename wrapper.
- **Integration role:** Orchestrator across multiple subsystems; not just `rename(2)` wrapper.
- **Risks:** Complex behavioral matrix from option combinations; fallback copy/remove must preserve metadata and failure semantics; directory/self-move edge handling is critical.
- **Study notes:** Follow two main execution paths: direct rename vs copy+rm; inspect `x.rename_errno`/target-dir disambiguation.

### FILE: `sources/base-system/coreutils/src/nice.c`
- **Purpose:** Prints current niceness or runs a command with adjusted niceness.
- **Important symbols/configuration:** `GET_NICENESS` abstraction (`nice(0)` or `getpriority`), custom parsing for legacy `-N` style, clamping logic for adjustment range, Hurd-specific compatibility code.
- **Dependencies:** `xstrtol`, quote/error helpers, optional `setpriority`.
- **Integration role:** Lightweight scheduler-priority wrapper with POSIX-compatible exit behavior for exec failures.
- **Risks:** Platform variance in niceness APIs/ranges; permission errors (`EACCES/EPERM`) intentionally non-fatal diagnostics before exec.
- **Study notes:** Check parsing loop carefully: it mixes manual scanning and `getopt_long` to preserve historical CLI behavior.

### FILE: `sources/base-system/coreutils/src/nl.c`
- **Purpose:** Implements `nl` (line numbering) with logical page sections and regex-based numbering styles.
- **Important symbols/configuration:** section state machine (`Header/Body/Footer/Text`), `build_type_arg` (`a/t/n/pBRE`), numbering controls (`-v/-i/-p/-l/-w/-n/-s`), delimiter handling (`-d`).
- **Dependencies:** regex engine, linebuffer, multibyte char scanning (`mcel`), numeric parsers.
- **Integration role:** Stream transformer with locale/multibyte-aware delimiter parsing and regex filtering.
- **Risks:** Regex compile/search failures, line number overflow handling, delimiter behavior in multibyte locales.
- **Study notes:** Understand `check_section()` delimiter matching and `proc_text()` blank-line grouping logic.

### FILE: `sources/base-system/coreutils/src/nohup.c`
- **Purpose:** Runs command ignoring `SIGHUP`, with tty-aware stdio redirection to `nohup.out`/`$HOME/nohup.out`.
- **Important symbols/configuration:** redirection flags (`ignoring_input`, `redirecting_stdout/stderr`), `fd_reopen`, fallback open strategy, `signal(SIGHUP, SIG_IGN)`, exec status mapping.
- **Dependencies:** fd/filename helpers, standard option parser wrapper.
- **Integration role:** Robust session-detach wrapper preserving POSIX/gnu exit semantics.
- **Risks:** FD-state edge cases (closed stdout, tty/non-tty combinations), diagnostics routing after stderr redirection, open permission failures for output file.
- **Study notes:** Follow FD lifecycle carefully, especially saved stderr restoration on `execvp` failure.

### FILE: `sources/base-system/coreutils/src/nproc.c`
- **Purpose:** Prints processing-unit count, optionally all installed CPUs or adjusted by `--ignore`.
- **Important symbols/configuration:** query mode enum (`NPROC_CURRENT_OVERRIDABLE`, `NPROC_ALL`), `num_processors(mode)`, `--ignore=N` floor-at-1 behavior.
- **Dependencies:** `nproc.h` backend, numeric parsing helpers.
- **Integration role:** Small frontend over CPU-count backend that also honors OpenMP-related environment semantics via backend mode.
- **Risks:** User expectation mismatches between available/installed CPUs and cgroup/quota/OpenMP constraints.
- **Study notes:** Inspect `num_processors` implementation to understand exact precedence of quotas/affinity/OpenMP env vars.

