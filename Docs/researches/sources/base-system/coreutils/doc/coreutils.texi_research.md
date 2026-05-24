# Research: sources/base-system/coreutils/doc/coreutils.texi

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/coreutils/doc/coreutils.texi`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/coreutils/doc/coreutils.texi/chunk-77809f7c34ce-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/coreutils/doc/coreutils.texi/chunk-77809f7c34ce-00002-of-00003_research.md` |
| 3 | 524288-678086 | `Docs/researches/chunks/sources/base-system/coreutils/doc/coreutils.texi/chunk-77809f7c34ce-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-77809f7c34ce-00001-of-00003`

# Chunk Research Report

- Source: `sources/base-system/coreutils/doc/coreutils.texi`
- Chunk: `chunk-77809f7c34ce-00001-of-00003`
- Byte range: `0-262144`
- Scope note: This report covers only content visible in this byte slice. The chunk begins at file start and ends mid-section in `tr` documentation.

## 1. What this chunk is

This chunk is Texinfo documentation source for GNU Coreutils. It is not executable program logic; its “APIs” are user-facing command-line interfaces and shared behavioral contracts documented for many utilities. It includes:

- Manual metadata and indexing setup (`@setfilename`, `@defcodeindex`, `@syncodeindex`, `@direntry`, `@menu`).
- Reusable Texinfo macros for option descriptions and anchors.
- Full “Common options”/shared semantics chapters.
- Utility chapters from `cat` through a large part of `tr`, including complete docs for many commands and partial docs for others.

## 2. Visible APIs / CLI contracts in this chunk

## 2.1 Global/shared command contracts

Documented shared behaviors include:

- Conventional options: `--help`, `--version`, `--`.
- Operand `-` as stdin/stdout placeholder (context-dependent).
- Environment-influenced option parsing via `POSIXLY_CORRECT`.
- Shared option families and macros:
  - Backup handling: `-b`, `--backup[=METHOD]`, `-S`, `--suffix`.
  - Target directory control: `-t`, `--target-directory`, `-T`, `--no-target-directory`.
  - NUL delimiters: `-0/--null`, `-z/--zero`, `--zero-terminated` (where applicable).
  - Human-readable sizes: `-h/--human-readable`, `--si`, `--block-size=SIZE`.
  - Path normalization safety: `--strip-trailing-slashes`.

## 2.2 Shared semantic APIs / conventions

- Block-size grammar and suffix system (decimal and binary prefixes, including modern `R/Q` families).
- Signal naming/number conventions for commands like `kill` and related text.
- User/group disambiguation syntax for `chown`/`chgrp`/`chroot`/`id`, including GNU `+NUM` forcing numeric interpretation.
- Random source override API: `--random-source=FILE` (e.g., `sort`, `shuf`, `shred`).
- Symlink traversal policy triad for recursive ops: `-H`, `-L`, `-P` plus safety caveats.
- Root-preservation safety controls for destructive recursive operations.
- Standards toggles: `POSIXLY_CORRECT`, `_POSIX2_VERSION`.
- Multi-call frontend: `coreutils --coreutils-prog=PROGRAM`.

## 2.3 Utility-specific CLI APIs documented in this chunk

Substantial option-level docs are visible for:

- `cat`, `tac`, `nl`, `od`, `base32`, `base64`, `basenc`
- `fmt`, `pr`, `fold`
- `head`, `tail`, `split`, `csplit`
- `wc`, `sum`, `cksum`, `md5sum`, `b2sum`, `sha1sum`, SHA-2 family
- `sort`, `shuf`, `uniq`, `comm`, `ptx`, `tsort`
- `tr` (partial; chunk ends mid-examples)

Notable modernized checksum API shape in this chunk:

- `cksum` is documented as the unifying interface (`--algorithm`, `--base64`, `--raw`, `--untagged`, `--check` format handling), with legacy `md5sum`/`sha1sum`/`b2sum` framed as narrower interfaces.

## 3. Config/data surfaces

## 3.1 Environment variables and runtime knobs

Visible environment/config knobs include:

- Option parsing and standards: `POSIXLY_CORRECT`, `_POSIX2_VERSION`.
- Backup behavior: `VERSION_CONTROL`, `SIMPLE_BACKUP_SUFFIX`.
- Size display defaults: `DF_BLOCK_SIZE`, `DU_BLOCK_SIZE`, `LS_BLOCK_SIZE`, `BLOCK_SIZE`, `BLOCKSIZE`.
- Locale influence: `LC_NUMERIC`, `LC_CTYPE`, `LC_COLLATE`, `LC_TIME`, `LC_MESSAGES`, `LC_ALL`.
- Temporary directory selection: `TMPDIR`.
- Time zone: `TZ`.
- Hardware-accel toggles discussed for runtime: `OPENSSL_ia32cap`, `OPENSSL_armcap`, `GLIBC_TUNABLES`.

## 3.2 Build/configure-time variables and options

The hardware acceleration section exposes build-time probes and switches:

- Probe vars: `gl_cv_crc_pclmul`, `utils_cv_avx2_intrinsic_exists`, `utils_cv_avx2_pclmul_intrinsic_exists`, `utils_cv_avx512_pclmul_intrinsic_exists`, `utils_cv_neon_intrinsic_exists`, `utils_cv_pclmul_intrinsic_exists`, `utils_cv_vmull_intrinsic_exists`.
- Configure switches: `--with-openssl=no`, `--with-linux-crypto`.

## 3.3 Data grammars and mini-languages

This chunk defines several user-visible grammars:

- Numeric multipliers and block-size suffix grammar.
- Signal spec grammar (name, `SIG` prefix, number, pseudo signal behaviors).
- `sort` key spec grammar (`-k pos1[,pos2]`, field/char/modifiers).
- `split -n` chunk spec grammar (`n`, `k/n`, `l/n`, `l/k/n`, `r/n`, `r/k/n`).
- `csplit` pattern grammar (`n`, `/re/[offset]`, `%re%[offset]`, `{repeat}`).
- `tr` array grammar (ranges, classes, repeated chars, escapes, equivalence classes).

## 4. Control flow (documentation-level behavior flows)

Since this is docs, control flow here means documented behavior/state transitions.

## 4.1 Macro and reuse flow

- The file defines reusable Texinfo macros early (e.g., `optItem`, `optZeroTerminated`, multiplier macros).
- Subsequent command sections instantiate these macros, enforcing consistent wording and index anchors.

## 4.2 Shared behavior flow examples

- Option parsing order and exceptions are defined globally, then command sections inherit/override.
- NUL-safe pipeline flow is repeatedly emphasized (`find -print0` -> `xargs -0` -> `... -z/--zero-terminated`).
- Recursive traversal policy flow (`-H/-L/-P`) and security warning path are centralized.

## 4.3 Command behavior flows captured in this slice

Representative examples:

- `tail --follow`:
  - Distinguishes descriptor vs name tracking.
  - Chooses inotify-based behavior when available, otherwise polling with sleep intervals.
  - Truncation detection path resets reading position and emits diagnostic.
- `split -n`:
  - Precomputes partitions for non-round-robin modes; may spill to `TMPDIR` for non-seekable input.
  - Supports line-preserving (`l/`) and round-robin (`r/`) distribution with different guarantees.
- `cksum --check`:
  - Parses checksum lines in multiple formats, auto-detects algorithm/encoding in tagged cases, then emits per-file validation outcomes and summary warnings depending on `--status`/`--quiet`.
- `tr`:
  - Operation ordering is explicit: delete, translate, squeeze combinations with deterministic sequencing.

## 5. Dependencies and external references

## 5.1 Internal document dependencies

- Includes: `version.texi`, `constants.texi`.
- Heavy cross-referencing to other manual nodes (`@xref` / `@ref`) across chapters and utilities.
- Macros defined once and reused across many nodes, making later chunks dependent on this chunk’s macro definitions.

## 5.2 Toolchain and platform dependencies discussed

- Texinfo processor semantics (`@menu`, `@node`, macros, indices).
- POSIX standards baseline and version differences.
- Locale and libc parsing behavior (`strtod`, `strtold`).
- Kernel/userspace facilities: inotify, filesystem semantics, `/tmp`, `/dev/urandom`.
- Optional crypto acceleration backends: OpenSSL, Linux kernel crypto API.

## 5.3 External specification dependencies cited

- RFC 4648 for base encodings.
- ZeroMQ Z85 spec.
- POSIX 1003.x references.
- IEEE floating point context.

## 6. Risks and quality concerns visible in this chunk

## 6.1 Safety/operational risks documented

- Recursive symlink traversal with `-L` plus recursion can enable privilege escalation in hostile trees.
- Destructive root-level operations (`rm/chown/chmod/chgrp` recursion) are high impact; preserve-root semantics are nuanced and command-specific.
- Ambiguous user/group numeric names can silently target unintended principals without `+NUM` prefixing.

## 6.2 Portability and compatibility risks

- Traditional/obsolete syntax accepted by multiple commands (`head`, `tail`, `sort`, `uniq`) can be ambiguous across POSIX versions and host variants.
- Locale-sensitive behavior affects sort/comparison/tokenization and can break pipelines if locale mismatches between producer/consumer commands.
- `tr` in multibyte locales is explicitly limited; byte-wise transformations may violate user expectations.

## 6.3 Documentation consistency/maintainability risks in this slice

- Macro-heavy architecture means silent drift risk if one macro changes and many command sections rely on inherited wording.
- Some sections include compatibility caveats and TODO/FIXME comments, indicating known rough edges.
- Chunk terminates mid-example in `tr`, so this slice alone cannot validate full completeness/consistency of that section.

## 7. Unresolved cross-chunk references

These are references or continuations requiring later chunks for full coverage:

- `tr` subsection is cut off mid example in `Squeezing and deleting`; full examples and subsequent nodes are in next chunk(s).
- Top-level menu advertises many chapters not fully present in this chunk boundary, including (but not limited to):
  - Directory listing details, basic operations beyond current endpoints, file attributes/space sections beyond visible lines.
  - Later chapters such as `Operating on fields` and `Operating on characters` continue partially here but do not complete the full manual.
- Multiple `@xref` targets are outside this byte range (e.g., nodes later in file, full license section, concept index, date-format deep sections not fully traversed in this chunk).

## 8. Practical takeaways for downstream research/automation

- Treat this file as authoritative spec text for user-visible CLI behavior; it is richer and often more current than man pages.
- Parsing/knowledge extraction should prioritize:
  - Macro expansion awareness (`optItem*`, `optZeroTerminated`, etc.).
  - Environment-variable conditionals and locale-dependent semantics.
  - Deprecated/traditional syntax notes as explicit compatibility exceptions.
- Do not infer missing behaviors past this chunk boundary; especially avoid final conclusions on `tr` section completeness until chunk `00002` is processed.

### Chunk 2: `chunk-77809f7c34ce-00002-of-00003`

# Chunk Research Report

- Source: `sources/base-system/coreutils/doc/coreutils.texi`
- Chunk: `chunk-77809f7c34ce-00002-of-00003`
- Byte range: `262144-524288`
- Scope note: This report covers only content visible in this byte slice. The chunk starts mid-`tr` documentation and ends mid-`stty` input-settings list.

## 1. Chunk Overview

This slice is Texinfo manual source (documentation, not executable code) for GNU Coreutils. In this chunk, the manual spans:

- End of `tr` examples (partial continuation from previous chunk).
- Complete sections for `expand` and `unexpand`.
- Large contiguous body of command docs from:
  - `ls`/`dir`/`vdir`/`dircolors`
  - `cp`, `dd`, `install`, `mv`, `rm`, `shred`
  - `link`, `ln`, `mkdir`, `mkfifo`, `mknod`, `readlink`, `rmdir`, `unlink`
  - `chown`, `chgrp`, `chmod`, `touch`
  - `df`, `du`, `stat`, `sync`, `truncate`
  - `echo`, `printf`, `yes`, `false`, `true`, `test`, `expr`
  - `tee`, `basename`, `dirname`, `pathchk`, `mktemp`, `realpath`
  - `pwd`, and beginning of `stty` (through part of `Input settings`).

Observed structure count in this chunk:

- `@node` entries: 73
- `@section` command entries: 44 commands
- `@exitstatus` markers: 33

## 2. Visible APIs / CLI Contracts

## 2.1 Command-level API surface visible

The following command interfaces are documented in this chunk (section-level):

- `expand`, `unexpand`
- `ls`, `dir`, `vdir`, `dircolors`
- `cp`, `dd`, `install`, `mv`, `rm`, `shred`
- `link`, `ln`, `mkdir`, `mkfifo`, `mknod`, `readlink`, `rmdir`, `unlink`
- `chown`, `chgrp`, `chmod`, `touch`
- `df`, `du`, `stat`, `sync`, `truncate`
- `echo`, `printf`, `yes`
- `false`, `true`, `test`, `expr`
- `tee`
- `basename`, `dirname`, `pathchk`, `mktemp`, `realpath`
- `pwd`, `stty` (partial)

## 2.2 High-density option families captured here

This chunk contains a dense option contract set, including:

- `ls` behavior dimensions:
  - file inclusion (`-a/-A/-I/--ignore/--hide`)
  - metadata (`-l/-n/-o/-g/-G/--author/-Z/-s`)
  - sorting (`-t/-S/-X/-U/-v/-f/-r/--group-directories-first`)
  - formatting (`-1/-C/-m/-x/-w/-T/--zero`)
  - display features (`--color`, `--hyperlink`, `--indicator-style`, `--dired`)
  - timestamp and quoting policy (`--time-style`, `--quoting-style`, `-b/-N/-Q`)
- Recursive and symlink policies across file tree operations:
  - `cp` traversal/dereference: `-H/-L/-P/-R/-r`, `--preserve*`, `--reflink`, `--sparse`, `--update`
  - destructive/transform commands with root safety toggles (`rm/chown/chgrp/chmod` preserve-root families)
- Conversion/format interfaces:
  - `dd` operands (`if/of/ibs/obs/bs/cbs/skip/seek/count/status/conv/iflag/oflag`)
  - `stat` format string APIs (`--format`, `--printf`, `--terse`, `%` directives)
  - `printf` C-like formatting and escape processing
- Path and canonicalization interfaces:
  - `readlink` canonicalization modes (`-f/-e/-m`)
  - `realpath` logical/physical/no-symlink and relative output controls (`--relative-to`, `--relative-base`)
  - `pathchk` validity/portability checks
- Temporary object creation semantics via `mktemp` (`-d/-q/-u/-p/--tmpdir/--suffix/-t`).

## 2.3 Explicit option interaction rules (control contracts)

Documented precedence/implied behavior examples in this slice:

- `unexpand -t` implies `-a`; `--first-only` overrides `-a`.
- `ls --dired` implies long format and disables hyperlinks; it takes precedence over previously selected output format/hyperlink mode.
- `ls --zero` implies `--show-control-chars`, disables color, and uses no quoting style.
- `cp` states that last of conflicting dereference/traversal options silently wins.
- `cp --debug` implies `--verbose`.
- `cp --no-clobber` documented as deprecated and with distinct exit-status semantics vs newer `--update=` modes.
- `dd status=` uses “last one wins” precedence when repeated.
- `pwd`: if both `-L` and `-P` are specified, last one wins.

## 3. Visible Config/Data Surfaces

## 3.1 Environment variables referenced in this chunk

Observed env-var surface:

- Locale and collation/format behavior: `LC_ALL`, `LC_COLLATE`, `LC_CTYPE`, `LC_NUMERIC`, `LC_TIME`
- Size output defaults: `BLOCK_SIZE`, `BLOCKSIZE`, `DF_BLOCK_SIZE`
- Display/layout and style: `COLUMNS`, `TABSIZE`, `TIME_STYLE`, `QUOTING_STYLE`, `LS_COLORS`
- Path/session context: `PWD`, `TMPDIR`, `TZ`, `SHELL`
- Standards/compat controls: `POSIXLY_CORRECT`, `_POSIX2_VERSION`

## 3.2 Data grammars and structured inputs visible

This chunk documents several mini-grammars:

- Tab stop lists for `expand`/`unexpand`, including GNU `/N` and `+N` trailing patterns.
- Shell glob-style ignore patterns in `ls --ignore/--hide`.
- `dd` conversion/flag comma lists and byte-size operands.
- Time style selectors (`ls --time-style`, `du --time-style`) and date-format references.
- `stat` directive format language (`%a`, `%A`, `%C`, `%N`, etc., depending on mode).
- `pathchk` portability rule set driven by POSIX minima.
- `mktemp` template grammar (`X` run requirements, suffix constraints, absolute/relative restrictions).
- `realpath` canonicalization mode matrix (`-E/-e/-m`, `-L/-P/-s`, relative-to/base).
- `test` operators grouped into file-type/permission/characteristic/string/numeric/connective families.

## 4. Control Flow / Behavioral Logic (Documentation-level)

Because this is documentation source, control flow here means user-visible behavior transitions and decision logic.

## 4.1 Listing and formatting flow (`ls` family)

- Default behavior varies by output target (terminal vs non-terminal): columnar vs line output, quoting/control-char handling.
- Sorting defaults and mode shifts are explicit (`name` default; `-t`, `-S`, `-X`, `-v`, `-U`, etc. alter key).
- `--dired` adds machine-readable offset trailer lines (`//DIRED//`, `//SUBDIRED//`, `//DIRED-OPTIONS//`) enabling downstream parsers (e.g., Emacs) to map filenames robustly.
- Quoting and escaping influence byte offsets in dired output; docs explicitly warn consumers to pin quoting style if parsing.

## 4.2 Copy/move/remove traversal flow

- `cp` describes recursive descent behavior, symlink handling choices, metadata preservation paths, sparse/reflink strategy, and update/no-clobber control branches.
- `mv` describes same-filesystem rename vs fallback behavior and `--no-copy` constraint.
- `rm` includes interactive policy tiers (`-i`, `-I`, `--interactive=WHEN`), recursion, mount boundary guard (`--one-file-system`), and root-protection branch (`--preserve-root` vs override).

## 4.3 Canonicalization and path-resolution flow

- `readlink`: default “readlink mode” vs canonicalization mode (`-f/-e/-m`).
- `realpath`: canonicalization defaults, logical vs physical symlink resolution ordering, optional non-filesystem-only normalization (`-s` with `-m`), and relative path emission rules.
- The `realpath` examples section gives concrete behavior for combining `--relative-to` and `--relative-base` with constraint that `DIR1` must be under `DIR2`.

## 4.4 Temporary-file safety flow (`mktemp`)

- Docs contrast insecure historical PID-based naming with `mktemp`-based creation.
- `-u/--dry-run` explicitly called inherently unsafe due to TOCTOU window.
- Template validation constraints and directory selection order (`--tmpdir`, `TMPDIR`, fallback `/tmp`) are defined as deterministic selection flow.

## 4.5 `stty` mode/config flow (partial)

Visible logic includes:

- No settings -> print changed-from-`sane` state summary.
- `-a` human-readable full dump vs `-g` reusable machine form (not combinable with line settings).
- Device-target override via `--file` and rationale around tty open behavior.
- Beginning of control/input setting toggles, with many flags “may be negated” and some marked Non-POSIX.

## 5. Dependencies and Couplings

## 5.1 Intra-manual dependencies

The chunk has extensive cross-node coupling via `@ref/@xref/@pxref`, including references to:

- `Common options`, `Block size`, `File timestamps`, `Symbolic Modes`, `Mode Structure`
- `Treating / specially`, `Traversing symlinks`, `Standards conformance`
- command nodes such as `date invocation`, `rm invocation`, `realpath invocation`, `dircolors invocation`, `ln invocation`, `sync invocation`, `printf invocation`
- external/manual references like libc and bash manual nodes in specific contexts.

## 5.2 External runtime dependencies described

Behavior is documented as dependent on:

- Filesystem semantics (symlink handling, recursion, sparse files, reflink availability).
- Security labeling support (SELinux/SMACK context options and warnings).
- Locale and timezone configuration.
- Terminal interface availability for `stty` (POSIX terminal interface requirement).

## 6. Risks and Caveats Visible in this Chunk

## 6.1 Security and data-loss risks

- `mktemp` section explicitly documents race-condition risk in legacy temp-name patterns and unsafe use of `--dry-run` names.
- `rm --no-preserve-root` and recursive operations are documented as high-risk path.
- Recursive ownership/permission changes (`chown/chgrp/chmod -R`) include root-protection switches and symlink traversal caveats.
- `shred` caveats note storage/FS realities where secure overwrite assumptions may fail.

## 6.2 Portability and standards risks

- Multiple commands document obsolete/deprecated syntaxes (`expand/unexpand` old tabs syntax, `touch` old time syntax, `cp --no-clobber`, `mktemp -t`).
- Non-POSIX flags are explicitly marked in `stty` subsections (`cmspar`, `crtscts`, `cdtrdsr`).
- `POSIXLY_CORRECT` changes defaults/diagnostic behavior in several command docs.

## 6.3 Parser/consumer risks

- `ls --dired` offsets are byte-position sensitive to quoting style; environment-selected styles can break naive consumers.
- NUL-terminated modes (`--zero`) are required for robust machine parsing where filenames may contain newlines/control chars.

## 7. Unresolved Cross-Chunk References

Chunk-local unresolved points (cannot be closed without adjacent byte ranges):

- Start boundary: chunk opens in the middle of `tr` examples; complete surrounding `tr` narrative/options are split with previous chunk.
- End boundary: chunk terminates mid-`stty` `Input settings` subsection at `ixon` description; remaining input/local/output/special settings continue in next chunk.
- Many `@xref` targets resolve outside this slice (same file other ranges and external manuals), so this chunk alone cannot validate final consistency of all referenced definitions.

## 8. Notes for Merge Stage

When merging per-file reports later:

- Preserve the boundary facts above (mid-`tr` start, mid-`stty` end) so no false completeness is claimed.
- Consolidate repeated option-pattern logic across commands (`dereference`, recursive traversal, preserve-root, formatting env vars) into shared semantic sections to avoid duplication.
- Keep `mktemp` and `rm/chown/chgrp/chmod` warnings prominent; they carry the strongest operational risk signal in this slice.

### Chunk 3: `chunk-77809f7c34ce-00003-of-00003`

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
