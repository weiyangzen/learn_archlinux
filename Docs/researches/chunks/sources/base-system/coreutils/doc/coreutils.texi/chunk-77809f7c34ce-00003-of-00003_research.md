# Chunk Research Report

- Source: `sources/base-system/coreutils/doc/coreutils.texi`
- Chunk: `chunk-77809f7c34ce-00003-of-00003`
- Byte range: `524288-678086`
- Scope note: This chunk starts mid-sentence/mid-section (continuation of `stty` docs) and ends at file trailer (`@bye`). Findings below are strictly from visible content in this byte range.

## 1) High-level coverage in this chunk

This chunk contains:

1. Tail of `stty` settings documentation (starts mid-item), including nodes:
   - `Output`, `Local`, `Combination`, `Characters`, `Special`.
2. Full command docs for:
   - `printenv`, `tty`, `id`, `logname`, `whoami`, `groups`, `users`, `who`, `pinky`.
   - `date` (+ formatting specifier subsections and examples).
   - `arch`, `nproc`, `uname`, `hostname`, `hostid`, `uptime`.
   - `chcon`, `runcon`.
   - `chroot`, `env`, `nice`, `nohup`, `stdbuf`, `timeout`.
   - `kill`, `sleep`, `factor`, `numfmt`, `seq`.
3. Structural chapter transitions and includes:
   - `@include perm.texi`
   - `@include parse-datetime.texi`
   - `@include sort-version.texi`
4. A long prose/tutorial chapter: `Opening the Software Toolbox`.
5. Terminal sections:
   - `GNU Free Documentation License` via `@include fdl.texi`
   - Concept index and `@bye`.

## 2) Visible APIs / CLI contracts

## 2.1 `stty` settings surface (partial, continued from prior chunk)

Visible setting groups in this chunk:

1. Output settings: `opost`, `olcuc`, `ocrnl`, `onlcr`, `onocr`, `onlret`, `ofill`, `ofdel`, delay styles (`nl*`, `cr*`, `tab*`, `bs*`, `vt*`, `ff*`).
2. Local settings: `isig`, `icanon`, `iexten`, `echo`, `echoe`/`crterase`, `echok`, `echonl`, `noflsh`, `xcase`, `tostop`, `echoprt`/`prterase`, `echoctl`/`ctlecho`, `echoke`/`crtkill`, `extproc`, `flusho`.
3. Combination settings: `evenp`/`parity`, `oddp`, `nl`, `ek`, `sane`, `cooked`, `raw`, `cbreak`, `pass8`, `litout`, `decctlq`, `tabs`, `lcase`/`LCASE`, `crt`, `dec`.
4. Special chars and special settings:
   - chars: `intr`, `quit`, `erase`, `kill`, `eof`, `eol`, `eol2`, `discard`, `swtch`, `status`, `start`, `stop`, `susp`, `dsusp`, `rprnt`, `werase`, `lnext`.
   - scalar settings: `min`, `time`, `ispeed`, `ospeed`, `rows`, `cols`, `columns`, `drain`, `size`, `line`, `speed`, baud numeric operands.

Contract highlights:

1. Many settings are explicitly marked negatable.
2. Multiple settings are flagged non-POSIX.
3. `drain` is treated as an option-like behavior affecting application timing/blocking semantics.

## 2.2 User/environment/system context commands

Visible command APIs and notable option surfaces:

1. `printenv`: no command-specific options beyond common options; operand-driven behavior.
2. `tty`: `-s|--silent|--quiet` (status-only mode).
3. `id`: `-g/-G/-n/-r/-u/-Z/-z`, compatibility `-a`.
4. `logname`, `whoami`, `groups`, `users`: simple operand models, mostly `--help/--version` only.
5. `who`: rich reporting switches including `--all`, `--boot`, `--dead`, `--login`, `--lookup`, `--count`, `--runlevel`, `--users`, `--mesg` etc.
6. `pinky`: short/long format controls and omission toggles.
7. `date`: full formatting, parsing, setting, and standards-oriented output (`--iso-8601`, `--rfc-email`, `--rfc-3339`, `--resolution`, `-u`, etc.).
8. `arch` (= `uname -m`), `nproc`, `uname`, `hostname`, `hostid`, `uptime`.

## 2.3 SELinux / modified-invocation / process-control commands

1. `chcon`: direct context set, component set (`-u/-r/-t/-l`), `--reference`, recursion, symlink traversal family, root-preservation safety flags.
2. `runcon`: complete context vs component override, `--compute`, context-printing mode when no command.
3. `chroot`: altered root, optional credential changes (`--userspec`, `--groups`), `--skip-chdir` constraints.
4. `env`: environment construction/unset, chdir, signal handling modifiers, debug, and `-S/--split-string` parser for shebangs.
5. `nice`, `nohup`, `stdbuf`, `timeout`: command execution wrappers with explicit behavioral transforms.
6. `kill`: signal send/list/table semantics and PID-domain semantics.
7. `sleep`: duration parser with suffixes and floating-point support.

## 2.4 Numeric utilities

1. `factor`: prime-factor output; optional exponent format.
2. `numfmt`: field-aware parsing/reformatting, scaling (`si`/`iec`/`iec-i`/`auto`), grouping, rounding, invalid-data policy.
3. `seq`: sequence generation with formatting/separator/equal-width controls; float-based semantics caveats.

## 2.5 Exit status contracts explicitly documented in this chunk

Explicit status matrices are visible for:

1. `printenv`: `0/1/2` based on found vars + write errors.
2. `tty`: `0/1/2/3/4` for tty/non-tty/usage/write/name-detect failures.
3. `runcon`, `chroot`, `env`, `nice`, `nohup`, `stdbuf`, `timeout` with `125/126/127` wrapper conventions and pass-through semantics.
4. `timeout` adds `124` (timeout) and `137` (KILL-related) specifics.

Other sections use `@exitstatus` macro placeholder, indicating details are injected/defined elsewhere.

## 3) Visible config/data surfaces

## 3.1 Environment variables

Visible environment-variable dependencies:

1. `LC_TIME`: influences default `date` formatting and calendar behavior.
2. `TZ`: impacts `date`/`who` timestamp zone resolution.
3. `POSIXLY_CORRECT`: affects `id` context output and `nohup` internal-failure status behavior.
4. `OMP_NUM_THREADS`, `OMP_THREAD_LIMIT`: bound `nproc` effective result.
5. `PATH`: central to `env` command lookup behavior and related portability caveats.
6. `SHELL`: fallback command for `chroot` when no command provided.
7. Mentioned as contextual fallbacks in `stty`: `LINES`, `COLUMNS` (for systems lacking kernel row/col support).

## 3.2 System files and data stores

1. `utmp`/`wtmp` paths (`/var/run/utmp`, `/etc/utmp`, `/var/log/wtmp`) used by `logname`, `users`, `who`.
2. `nohup.out` and `$HOME/nohup.out` output redirection targets.
3. Tutorial examples reference `/etc/passwd`, `/usr/share/dict/words`.
4. `date` examples include zone-spec parsing and Epoch conversions.

## 3.3 Locale and calendar data assumptions

1. `date` documents non-Gregorian locale behavior (`th_TH.UTF-8`, `fa_IR`, `am_ET`).
2. Warnings about ambiguous formats (`%D`, `%x`, `%y`, `%g`) and calendar-specific specifier pitfalls.

## 4) Control flow and behavior semantics

This is documentation text, but it encodes runtime control flow for command behavior.

## 4.1 Dispatch patterns

Common flow pattern across wrappers (`runcon/chroot/env/nice/nohup/stdbuf/timeout`):

1. Parse wrapper options.
2. Optionally mutate process context (env, cwd, root, credentials, buffering, signal dispositions, timeout machinery).
3. Resolve/execute target command.
4. Return wrapper-defined meta-statuses (`125/126/127`) or pass through child status.

## 4.2 `env` left-to-right processing model

Visible ordering semantics:

1. `NAME=VALUE` operands apply left-to-right; later duplicates override earlier.
2. `PATH` modifications affect command lookup before execution.
3. Signal options are applied left-to-right with later contradictions taking precedence.
4. `-S` expansion parsing occurs with explicit escape rules and limited variable expansion form (`${VARNAME}` only in Texinfo notation as `$@{VARNAME@}` string form).

## 4.3 `timeout` signaling timeline model

1. Primary duration expiry triggers configured initial signal (default `TERM`).
2. Optional `--kill-after` starts counting from initial-signal send time (not process start).
3. `0` duration disables associated timeout path.
4. `--foreground` changes process-group behavior and child timeout scope.

## 4.4 Numeric processing model caveats

1. `seq` is float-internal for general paths, with precision and duplication/skipping caveats for extreme values.
2. `numfmt` parsing depends on delimiter/field extraction and unit grammar; invalid-mode changes error propagation behavior.
3. `factor` has algorithm switching guidance by input magnitude and primality heuristic notes.

## 5) Dependencies and platform assumptions

## 5.1 OS / libc / kernel interfaces

1. POSIX process/signal model (`kill`, `timeout`, `env` signal controls).
2. `utmpx` availability gates `users`/`who` installation on some platforms.
3. `setpriority` gates `nice` availability.
4. `gethostid` gates `hostid` availability.
5. `chroot` syscall/platform semantics and privilege model variations.
6. Linux-specific notes: SELinux contexts, cgroup v2 CPU quota effects on `nproc`.

## 5.2 Security subsystem dependencies

1. SELinux/SMACK state affects `id -Z` behavior.
2. `chcon`/`runcon` depend on SELinux context semantics.
3. `runcon` docs recommend pairing with `setpriv --no-new-privs` for privilege-containment scenarios.

## 5.3 Build/runtime feature dependencies

1. `stdbuf` availability depends on ELF + constructor attribute support.
2. Locale databases influence `date`/`numfmt` grouping behavior.
3. Timezone database/rules impact `date` and `who` outputs.

## 6) Risks, edge cases, and operational gotchas

## 6.1 Safety/privilege risks

1. `chroot`, `hostname`, `date --set`, `chcon`, `runcon`, `kill` can materially alter system/process state.
2. `kill` negative PID semantics can target process groups or broad process sets; misuse is high-impact.
3. `timeout` with `KILL` can terminate wrapper or command with ambiguous post-state (`137` not disambiguating who died first).

## 6.2 Portability risks

1. Many features are explicitly non-POSIX or GNU extensions (numerous `stty` flags, `date` format flags/options, `sleep` multi-arg/floats, `env -S`, etc.).
2. Some commands may be absent by default (`arch`, `hostname`, `uptime`, `hostid`, `users`/`who` on non-`utmpx` systems, `stdbuf` outside ELF platforms).
3. `tty -s` removed from POSIX.1-2001 (doc notes redirection alternative for portable scripts).

## 6.3 Data/format ambiguity risks

1. `uname -a` output is not reliably machine-parseable due to embedded spaces.
2. `date` format tokens can be ambiguous across centuries/locales (`%D`, `%x`, `%y`, `%g`).
3. `seq` float precision can duplicate/skip values for very small increments or very large magnitudes.
4. `numfmt --invalid` mode materially changes failure semantics; `warn/ignore` can mask conversion problems.

## 6.4 I/O and blocking behavior pitfalls

1. `stty drain` default waiting behavior can block in flow-control edge states.
2. `nohup` redirection behavior depends on TTY/FD states and file writability.
3. `stdbuf` only affects programs using stdio `FILE*` and not self-reconfiguring buffering.

## 7) Unresolved cross-chunk / cross-include references

These references are present but not fully defined in this byte range, requiring other chunks/includes for complete semantics:

1. `Common options` (referenced by most command sections).
2. `Disambiguating names and IDs`.
3. `Date input formats`.
4. `Floating point`.
5. `Signal specifications`.
6. `TZ Variable` / timezone rules references.
7. `Special built-in utilities`.
8. `Traversing symlinks`, `Treating / specially`.
9. `touch invocation` (referenced from file timestamps and `seq` cross-reference).
10. Included files not expanded in this chunk:
    - `perm.texi`
    - `parse-datetime.texi`
    - `sort-version.texi`
    - `fdl.texi`
11. Chunk begins mid-sentence in prior `stty` material, so full `stty` setting context and preamble are partially outside this chunk.

## 8) Structure/content classification notes

1. Not all content here is command API reference; a large trailing section (`Opening the Software Toolbox`) is tutorial prose and examples illustrating Unix pipeline philosophy (`who|cut|sort|uniq`, `tr`, `comm`, spelling/word-frequency patterns).
2. The chunk includes final document scaffolding (`GNU FDL`, concept index, `@bye`) and therefore likely contains the end of the source file.
