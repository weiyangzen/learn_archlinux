# Research: sources/base-system/coreutils/tests/ls/readdir-mountpoint-inode.sh

Source group: `group-001199-7383e6a70023`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/ls/a-option.sh`
- Purpose: Verifies `ls -aA` on an empty directory does not print `.`/`..` entries.
- Important symbols/config: `ls -aA d >out`; expected output is `/dev/null`.
- Dependencies: `tests/init.sh`, `compare`, `framework_failure_`.
- Integration role: Regression test for `-a` and `-A` interaction.
- Risks: Minimal; assumes standard hidden-entry semantics.
- Study notes: Good sanity baseline for option-combination behavior.

### `sources/base-system/coreutils/tests/ls/abmon-align.sh`
- Purpose: Ensures month abbreviations in locale-driven `TIME_STYLE` remain aligned and non-ambiguous.
- Important symbols/config: loops over `format` and locales; computes `n_widths` and duplicate month labels.
- Dependencies: `date`, `touch -d`, `ls -lgG`, `sed`, `wc`, locale availability.
- Integration role: Guards formatting correctness across i18n/localized month names.
- Risks: Locale availability/behavior differs by platform; test has fallback logic but still environment-sensitive.
- Study notes: Validates both column width consistency and uniqueness of displayed abbreviations.

### `sources/base-system/coreutils/tests/ls/acl.sh`
- Purpose: Checks ACL indicator `+` in `ls -l` output and spacing alignment when ACLs exist.
- Important symbols/config: `require_setfacl_`, `USE_ACL` config check, `gap1` vs `gap5` spacing compare.
- Dependencies: `setfacl`, `getfacl`, ACL-enabled `ls`, `id`, `sed`.
- Integration role: Protects ACL visibility and stable long-format column layout.
- Risks: ACL features vary by FS/kernel; skips when unsupported.
- Study notes: Covers both correctness (marker present) and presentation (padding invariant).

### `sources/base-system/coreutils/tests/ls/birthtime.sh`
- Purpose: Confirms `ls` accepts birth/creation time selectors without failing.
- Important symbols/config: `--time=birth`, `--time=creation`.
- Dependencies: `touch`, `ls`.
- Integration role: API compatibility test for time keywords even on systems lacking birthtime.
- Risks: Does not assert displayed values, only command success.
- Study notes: Narrow robustness test, not semantic validation of timestamp content.

### `sources/base-system/coreutils/tests/ls/block-size.sh`
- Purpose: Exhaustive validation of block-size option/env precedence and size-field alignment with locale grouping.
- Important symbols/config: `BLOCKSIZE`, `BLOCK_SIZE`, `LS_BLOCK_SIZE`, `-k`, `--block-size=`, large golden `exp`.
- Dependencies: `dd`, `touch -d`, `ls`, `sed`, locale vars, `dircolors` behavior indirectly.
- Integration role: Core coverage for size unit semantics and precedence rules.
- Risks: Large expected-output fixture can be brittle if formatting policy changes.
- Study notes: Also includes regression for multibyte thousands-separator alignment (`--block-size='k`).

### `sources/base-system/coreutils/tests/ls/capability.sh`
- Purpose: Verifies capability-colored output (`ca`) and path-aware capability lookup.
- Important symbols/config: `require_root_`, `HAVE_CAP`, `LS_COLORS="...ca=$code"`, tests with and without `ex=`.
- Dependencies: `setcap`, libcap build support, root privileges.
- Integration role: Regression coverage for capability coloring precedence and correctness.
- Risks: Highly environment-dependent (capability tooling, FS support).
- Study notes: Explicitly guards historic bug where basename-only checks caused false results.

### `sources/base-system/coreutils/tests/ls/classify.sh`
- Purpose: Tests `--classify` modes (`always/auto/never`) and indicator characters per file type.
- Important symbols/config: fixture includes dir, exe, symlinks, fifo, optional block/char nodes; invalid arg check.
- Dependencies: `mknod` (optional), `mkfifo_or_skip_`, `returns_`.
- Integration role: Behavioral contract for classifier suffixes.
- Risks: Device-node creation may be unavailable; test handles partial capability.
- Study notes: Distinguishes forced classification vs terminal-sensitive auto behavior.

### `sources/base-system/coreutils/tests/ls/color-clear-to-eol.sh`
- Purpose: Ensures wrapped colored names include clear-to-EOL reset behavior.
- Important symbols/config: expected ANSI sequence uses `\e[K`; `COLUMNS=80`, long filename.
- Dependencies: terminal escape semantics, `sed` normalization.
- Integration role: Prevents display artifacts when colorized entries wrap lines.
- Risks: ANSI/terminal behavior assumptions; output parsing is formatting-sensitive.
- Study notes: Focuses on exact escape sequencing, not just color presence.

### `sources/base-system/coreutils/tests/ls/color-dtype-dir.sh`
- Purpose: Checks distinct coloring of normal, other-writable, and sticky directories.
- Important symbols/config: modes via `chmod o+w` / `chmod o+t`; fallback with `LS_COLORS="ow=:"`.
- Dependencies: `cat -A`, ANSI color output, `TERM=xterm`.
- Integration role: Regression for d_type-dependent directory color misclassification.
- Risks: Relies on color defaults and terminal control sequences.
- Study notes: Validates fallback to `di` color when `ow` explicitly disabled.

### `sources/base-system/coreutils/tests/ls/color-ext.sh`
- Purpose: Validates extension-color matching rules, including case-sensitive/insensitive behavior.
- Important symbols/config: multiple `LS_COLORS` variants for `*.jpg`/`*.JPG` and precedence order.
- Dependencies: ANSI output, `working_umask_or_skip_`.
- Integration role: Protects extension matcher semantics and tie-breaking.
- Risks: Subtle matching logic may vary if parser changes.
- Study notes: Good map of how equal/different color sequences affect case-fold behavior.

### `sources/base-system/coreutils/tests/ls/color-norm.sh`
- Purpose: Tests `NORMAL` (`no`) and `FILE` (`fi`) interactions in colorized/non-colorized contexts.
- Important symbols/config: `TCOLORS="no=7:ex=01;32"`, `fi=1`, `fi=`, `fi=0`, varied output modes.
- Dependencies: stable time output via `TIME_STYLE=+norm`, `cat -A`.
- Integration role: Ensures non-target text and plain files inherit/reset attributes correctly.
- Risks: Exact escape-stream expectations are brittle.
- Study notes: Documents known caveat: commas/indicators/`total` line not using NORMAL.

### `sources/base-system/coreutils/tests/ls/color-term.sh`
- Purpose: Ensures `--color=always` still suppresses color for `TERM=dumb`/empty TERM, but not when terminal is color-capable.
- Important symbols/config: matrix over `COLORTERM` and `TERM`.
- Dependencies: environment-variable handling in `ls`.
- Integration role: Compatibility with terminal capability heuristics.
- Risks: Behavior tied to policy decisions around `TERM` semantics.
- Study notes: Clarifies precedence: `TERM=dumb` defeats coloring intent.

### `sources/base-system/coreutils/tests/ls/dangle.sh`
- Purpose: Verifies dangling symlink handling across `-L`, `-H`, plain listing, and `-Li`/`-Ls` placeholder values.
- Important symbols/config: expected exit codes `LS_FAILURE=2`, `LS_MINOR_PROBLEM=1`, output with `?`.
- Dependencies: `returns_`, symlink creation, long-format parsing.
- Integration role: Critical error-semantics test for dereference modes.
- Risks: Status-code conventions must remain stable.
- Study notes: Distinguishes explicit dangling argument (hard failure) vs non-dereferenced listing (success/minor problem).

### `sources/base-system/coreutils/tests/ls/dired.sh`
- Purpose: Tests `--dired` offset metadata correctness with fixed and variable column widths.
- Important symbols/config: validates `//DIRED//` pairs; byte-based offset extraction for multibyte filename `2æ`.
- Dependencies: `grep`, `cut`, `head -c`, `tail -c`, symlink formatting.
- Integration role: Integration contract for editors/parsers consuming `--dired`.
- Risks: Offset logic is byte-oriented and fragile under format changes.
- Study notes: Strong regression for “counts bytes, not characters”.

### `sources/base-system/coreutils/tests/ls/file-type.sh`
- Purpose: Compares `-F`, `-p`, and `--indicator-style=file-type`.
- Important symbols/config: expected suffix transformations using `sed` to derive variant expectations.
- Dependencies: optional `mknod`, `mkfifo_or_skip_`.
- Integration role: Validates indicator semantics and `--color=auto -F` consistency.
- Risks: Minor platform variability for special files.
- Study notes: Useful reference for exact differences between indicator modes.

### `sources/base-system/coreutils/tests/ls/follow-slink.sh`
- Purpose: Ensures `-L` dereference policy for explicit/implicit broken symlinks and recursive listings.
- Important symbols/config: explicit broken link must fail; implicit encounter may still list name; expected outputs for `-FLR`.
- Dependencies: symlink behavior, platform filesystem semantics.
- Integration role: Preserves compatibility behavior around POSIX-unspecified edge cases.
- Risks: Cross-platform differences are intentionally tolerated in selected paths.
- Study notes: Covers historical regressions around recursive symlink traversal.

### `sources/base-system/coreutils/tests/ls/getxattr-speedup.sh`
- Purpose: Performance/regression test showing bounded failed `getxattr`/`lgetxattr` calls.
- Important symbols/config: LD_PRELOAD shim `k.so` counts calls via destructor output `x`; threshold `<=3`.
- Dependencies: `require_gcc_shared_`, `LD_PRELOAD`, C toolchain.
- Integration role: Guards optimization reducing xattr syscall overhead.
- Risks: Skips if preload unsupported; runtime loader behavior varies.
- Study notes: Clever syscall-counting without strace; directly instruments symbol resolution.

### `sources/base-system/coreutils/tests/ls/group-dirs.sh`
- Purpose: Tests `--group-directories-first` ordering, including `-d dir/*` path output.
- Important symbols/config: expected order `dir, symlink-to-dir, regular`.
- Dependencies: symlink sorting behavior in `ls`.
- Integration role: Sort-order contract for grouped directory views.
- Risks: Depends on type classification of symlink-to-directory in grouping logic.
- Study notes: Confirms grouping applies to explicit globbed paths too.

### `sources/base-system/coreutils/tests/ls/hex-option.sh`
- Purpose: Verifies `-T` and `-w` accept hex/octal numeric forms.
- Important symbols/config: `ls -x -T0x10 -w010`.
- Dependencies: option parser numeric decoding.
- Integration role: Parser compatibility for numeric option inputs.
- Risks: Very narrow; does not inspect output layout.
- Study notes: Existence test for accepted syntax, not semantic deep-check.

### `sources/base-system/coreutils/tests/ls/hyperlink.sh`
- Purpose: Tests OSC-8 hyperlink encoding, escaping, and symlink-target hyperlink in long format.
- Important symbols/config: custom `encode`, `ls_encoded`, normalization `strip_host_and_path`.
- Dependencies: terminal hyperlink sequences, sorting assumptions, percent-encoding behavior.
- Integration role: Ensures deterministic hyperlink emission for special characters/UTF-8/invalid bytes.
- Risks: Encoding rules are subtle; first-letter lookup logic is implementation-coupled.
- Study notes: Includes dangling-link target hyperlink expectation (`file:///probably_missing`).

### `sources/base-system/coreutils/tests/ls/infloop.sh`
- Purpose: Confirms recursive symlink cycle detection avoids infinite loop and exits status 2.
- Important symbols/config: `timeout 10 ls -RL loop`; expected stderr “already-listed directory”.
- Dependencies: `timeout`, recursive traversal guard.
- Integration role: Safety regression for cycle handling.
- Risks: Error text match is locale-sensitive; test relies on `C` defaults via harness.
- Study notes: Tests both output and diagnostic path together.

### `sources/base-system/coreutils/tests/ls/inode.sh`
- Purpose: Verifies `-i` inode reporting differences under plain/`-L`/`-H`, with explicit args vs directory scan.
- Important symbols/config: compares token positions from `ls -Ci/-CLi/-CHi`.
- Dependencies: stable parsing of minimal `ls` output.
- Integration role: Correct dereference semantics for inode source object.
- Risks: Parsing by positional fields assumes no unusual quoting.
- Study notes: Documents GNU/BSD-compatible `-H` behavior for command-line symlinks.

### `sources/base-system/coreutils/tests/ls/ls-misc.pl`
- Purpose: Large Perl test matrix for quoting, color, symlink edge cases, recursion, sort quirks, file-type behavior, setuid/sticky colors, and historical regressions.
- Important symbols/config: `@Tests` table-driven cases with `PRE/POST`, expected `OUT/ERR/EXIT`; helpers `push_ls_colors`, `setuid_setup`, `run_tests`.
- Dependencies: Perl harness modules (`run_tests`, `CuSkip`), filesystem perms, optional setuid/sticky support, `dircolors`.
- Integration role: High-value regression aggregator spanning many historical bugs and color/quoting semantics.
- Risks: Broad environmental sensitivity (permissions, locale, FS behavior) and brittle exact ANSI output checks.
- Study notes: Runs twice (unset LS_COLORS, then generated defaults from `dircolors -b`) to validate both custom and default color maps.

### `sources/base-system/coreutils/tests/ls/ls-time.sh`
- Purpose: Tests sorting by name/mtime/atime/ctime plus locale time-format selection regression.
- Important symbols/config: fixed `TZ=UTC0`; controlled timestamps via `touch`; checks for `--time=...` ordering and en_US `TIME_FMT` behavior.
- Dependencies: reliable `touch -a/-m -d`, `sleep`, `gettext`, locale availability.
- Integration role: Core temporal ordering correctness and formatting policy regression coverage.
- Risks: FS timestamp granularity/ctime behavior can vary; script contains platform-specific caveats.
- Study notes: Includes explicit diagnostics and skip/fail branches for known OS/filesystem anomalies.

### `sources/base-system/coreutils/tests/ls/m-option.sh`
- Purpose: Exercises comma-separated output mode `-m` with width constraints and exact-fit wrapping.
- Important symbols/config: `-w2 -m`, `-sm`, `-w5`; normalizes non-portable size portions with `sed`.
- Dependencies: `seq`, width logic in column formatter.
- Integration role: Regression for separator spacing and leading-whitespace bugs.
- Risks: Some dependence on block size output normalization.
- Study notes: Good focused tests for trailing separator accounting.

### `sources/base-system/coreutils/tests/ls/multihardlink.sh`
- Purpose: Validates `mh` (multi-hardlink) coloring and precedence against extension/executable colors.
- Important symbols/config: scenarios for plain file, hard links, `*.png`, `ex`, and disabled `mh`.
- Dependencies: hardlink support, ANSI output, `working_umask_or_skip_`.
- Integration role: Correct color precedence when link count >1.
- Risks: Requires filesystem hardlink capability.
- Study notes: Clearly encodes precedence ladder: `ex` > `mh` > extension (when configured).

### `sources/base-system/coreutils/tests/ls/nameless-uid.sh`
- Purpose: Ensures `ls -o` prints numeric UID when account name is absent.
- Important symbols/config: root-only; Perl scan for unused UID; `chown` to nameless UID.
- Dependencies: `require_root_`, `require_perl_`, `getpwuid`, chown permission.
- Integration role: Robustness of owner-field rendering in sparse user databases.
- Risks: May fail to find free UID in constrained environments.
- Study notes: Minimal but important NSS edge-case coverage.

### `sources/base-system/coreutils/tests/ls/no-arg.sh`
- Purpose: Verifies output for `ls` and `ls -R1` with no explicit arguments.
- Important symbols/config: expected includes working files `exp`/`out`; recursive headers with `.`.
- Dependencies: deterministic lexical sort in C locale.
- Integration role: Baseline default-target behavior (`.`) and recursive formatting.
- Risks: Test fixture includes generated files, so order assumptions are deliberate.
- Study notes: Ensures command handles mixed dir/symlink entries from current directory context.

### `sources/base-system/coreutils/tests/ls/no-cap.sh`
- Purpose: Confirms empty `ca=` in `LS_COLORS` disables capability checks (`capget`).
- Important symbols/config: strace on `capget`; compares behavior with `ca=1` vs `ca=`.
- Dependencies: `require_strace_ capget`, root, `setcap`.
- Integration role: Performance/feature toggle validation for capability probing.
- Risks: strace syscall visibility varies; script skips if no capget observed.
- Study notes: Validates optimization knob in user color config.

### `sources/base-system/coreutils/tests/ls/non-utf8-hidden.sh`
- Purpose: Ensures dotfiles are treated as hidden even when filename contains invalid UTF-8 bytes.
- Important symbols/config: creates valid/invalid hidden names, tests `ls -U` vs `ls -a -U` across locales.
- Dependencies: `bad_unicode` helper, locale matrix.
- Integration role: Filename classification robustness independent of encoding validity.
- Risks: Shell/filesystem may reject invalid byte names; test skips accordingly.
- Study notes: Checks presence by prefix match (`.hidden_invalid`) rather than full byte-accurate rendering.

### `sources/base-system/coreutils/tests/ls/quote-align.sh`
- Purpose: Tests alignment when combining quoting style, color output, and multiple layout modes.
- Important symbols/config: `--quoting=shell-escape`, colorized `*.foo`, options `-w0 -x`, `-og`, `-1`, `-m`, `-C`.
- Dependencies: ANSI output, `sed` cleanup for long format.
- Integration role: Prevents spacing/alignment regressions under quote-expanded names.
- Risks: Formatting-sensitive golden output across many modes.
- Study notes: Exercises quoted directory header plus quoted filename columns.

### `sources/base-system/coreutils/tests/ls/quoting-utf8.sh`
- Purpose: Verifies `--quoting-style=locale/clocale` uses Unicode quote delimiters in UTF-8 locales.
- Important symbols/config: checks U+2018/U+2019 bytes; asserts apostrophe/double-quote not escaped; tab still escaped.
- Dependencies: `en_US.UTF-8` locale, `locale charmap`.
- Integration role: i18n quoting policy correctness for UTF-8 vs C locale fallback.
- Risks: Locale availability is required; translation assumptions are explicit.
- Study notes: Also validates C-locale behavior: `locale` uses `'...'`, `clocale` uses `"..."`.

### `sources/base-system/coreutils/tests/ls/readdir-mountpoint-inode.sh`
- Purpose: Ensures inode from directory entry (`ls -i`) matches `stat` inode for mount points.
- Important symbols/config: builds ignore patterns to isolate mountpoint basename in parent listing.
- Dependencies: `df --local --out=target`, `stat`, readable mount parents.
- Integration role: Detects kernel/filesystem inconsistencies at mount boundaries.
- Risks: Highly platform-dependent; many skip paths.
- Study notes: Uses crafted `-I` glob filters to force readdir-derived inode path.

### `sources/base-system/coreutils/tests/ls/recursive.sh`
- Purpose: Checks recursive output grouping/blank lines and deep-recursion file-descriptor handling.
- Important symbols/config: two expected `-R1` fixtures; FD stress with `ulimit -n 20` on nested directories.
- Dependencies: shell `ulimit`, recursive traversal implementation.
- Integration role: Regression for formatting gaps and resource leaks.
- Risks: Expected line counts can vary if platform listing differs unexpectedly.
- Study notes: Combines presentation and scalability/resource correctness.

### `sources/base-system/coreutils/tests/ls/removed-directory.sh`
- Purpose: Ensures listing a removed current directory emits no spurious error.
- Important symbols/config: enter dir, remove it from parent, run `ls`, expect empty stdout/stderr.
- Dependencies: OS support for removing CWD and then probing `.`.
- Integration role: Robustness in race/stale-directory situations.
- Risks: Many platforms/filesystems disallow or behave differently; script skips when unsupported.
- Study notes: Captures historical NFS stale-handle concern.

### `sources/base-system/coreutils/tests/ls/root-rel-symlink-color.sh`
- Purpose: Reproduces old bug coloring relative symlinks located under `/`.
- Important symbols/config: searches `/` for non-dangling relative symlink; expects `ln` color.
- Dependencies: presence of suitable symlink in root filesystem, `readlink`, color output.
- Integration role: Edge-case regression for absolute-path handling in color logic.
- Risks: Environment-dependent discovery; may skip often.
- Study notes: Ensures relative-target symlink is not miscolored as orphan.

### `sources/base-system/coreutils/tests/ls/rt-1.sh`
- Purpose: Verifies name is secondary sort key when mtimes are equal (`-t` and `-rt`).
- Important symbols/config: equal timestamps on `a,b,c`; expected lexical tie-break ordering.
- Dependencies: `touch -d`, deterministic locale sorting.
- Integration role: Sorting stability/correctness baseline.
- Risks: Minimal; relies on equal-time setup precision.
- Study notes: Simple, high-signal regression for comparator tie rules.

### `sources/base-system/coreutils/tests/ls/selinux-segfault.sh`
- Purpose: Regression test to avoid SELinux-related segfaults in multiple scenarios.
- Important symbols/config: `ls -l /proc/sys` fallback, broken symlink with `-L -R -Z -m` expected exit 1, `ls -Z .`.
- Dependencies: may run without SELinux enabled but still exercises code paths.
- Integration role: Crash-safety coverage for security-context paths.
- Risks: Context-dependent behavior; mostly checks “no crash” not detailed output.
- Study notes: Aggregates multiple historical crash reproducers.

### `sources/base-system/coreutils/tests/ls/selinux.sh`
- Purpose: Validates SELinux context display in `-l`/`-Z` output.
- Important symbols/config: `require_selinux_`; checks mode string marker and context token shape `*:*:*:*`.
- Dependencies: SELinux-enabled system, `stat --printf=%C`.
- Integration role: Functional correctness for security context emission.
- Risks: Depends on default context format and SELinux availability.
- Study notes: Tests both regular file and symlink.

### `sources/base-system/coreutils/tests/ls/size-align.sh`
- Purpose: Ensures `ls -s -l` lines align despite varying size/allocation values.
- Important symbols/config: compares each line length to max via `wc -L`; all lines must match.
- Dependencies: `truncate`, `grep` regex on line width.
- Integration role: Column alignment regression test for size fields.
- Risks: Output includes `total` line; logic intentionally validates all printed lines.
- Study notes: Compact alignment invariant test independent of exact numeric values.

### `sources/base-system/coreutils/tests/ls/slink-acl.sh`
- Purpose: Checks `ls -lL` on symlink to ACL file does not break and reports consistent allocation field.
- Important symbols/config: compare first numeric field from `ls -Log s` vs `ls -og k`.
- Dependencies: `require_setfacl_`, ACL support.
- Integration role: Regression for dereferenced symlink + ACL interaction.
- Risks: ACL support variations across systems.
- Study notes: Focuses on field consistency, not full line match.

### `sources/base-system/coreutils/tests/ls/sort-width-option.sh`
- Purpose: Tests `--sort=width` ordering by filename length.
- Important symbols/config: expected ascending width sequence (`d`, `zz`, `bbb`, `cccc`, `aaaaa`).
- Dependencies: deterministic sort behavior.
- Integration role: Coverage for non-default width sort key.
- Risks: Tie-breaking not stressed beyond provided set.
- Study notes: Straightforward functional comparator test.

### `sources/base-system/coreutils/tests/ls/stat-dtype.sh`
- Purpose: Ensures `--file-type` can rely on `dirent.d_type` without unnecessary `stat`, and checks `-CF` column alignment bug.
- Important symbols/config: creates unreadable dirs/symlink; expects `s@`; tab-separated `-CF` output fixture.
- Dependencies: filesystem with useful `d_type`; permission tricks (`chmod`).
- Integration role: Performance and formatting regression around dtype optimizations.
- Risks: Skips on filesystems lacking reliable `d_type`.
- Study notes: Uses functional outcome as proxy for “no stat needed”.

### `sources/base-system/coreutils/tests/ls/stat-failed.sh`
- Purpose: Verifies graceful output when stat of non-CLI entry fails; checks `--dired` offsets remain accurate.
- Important symbols/config: non-root requirement, unreadable dir with symlink, expected placeholder metadata `??????????`.
- Dependencies: permission model, `returns_ 1`, `sed` normalization of link marker.
- Integration role: Error-path correctness for partial directory listing failures.
- Risks: `d_type` reported as `l` or `?` differs by kernel/FS; script accounts for both.
- Study notes: Good test for combining diagnostics with machine-readable `--dired` metadata.

### `sources/base-system/coreutils/tests/ls/stat-free-color.sh`
- Purpose: Demonstrates `--color` can avoid per-entry stat calls when `d_type` is available and costly features disabled.
- Important symbols/config: builds minimal color database via `dircolors`; strace baseline vs populated directory call counts.
- Dependencies: `require_strace_`, `require_dirent_d_type_`, syscall availability set.
- Integration role: Performance regression guard against accidental stat reintroduction.
- Risks: Syscall naming varies by platform/libc; test probes supported variants.
- Study notes: Baseline-delta method handles ambient libc/startup stat calls.

### `sources/base-system/coreutils/tests/ls/stat-free-symlinks.sh`
- Purpose: Ensures unusual color config path does not trigger extra stat on symlink with `-F --color=always`.
- Important symbols/config: compares stat-call count delta (exactly +1 from baseline); validates colored output for symlink/exe.
- Dependencies: strace syscall filtering, color settings (`or=0:mi=0:ex=...:ln=...`).
- Integration role: Regression for historical unnecessary symlink stat.
- Risks: Platform syscall noise; test strips known strace info lines.
- Study notes: Combines syscall-count assertion with visual correctness assertion.

### `sources/base-system/coreutils/tests/ls/stat-vs-dirent.sh`
- Purpose: Checks consistency of inode from readdir (`ls -i1`) and `stat` (`st_ino`) while walking up directory tree.
- Important symbols/config: compares first visible entry in each directory until root device/inode reached.
- Dependencies: `stat`, `ls -i1`, stable parsing.
- Integration role: Detects kernel/filesystem inode-reporting mismatches affecting tools.
- Risks: Can hit racey/odd entries; script skips some erroring cases.
- Study notes: Emits advisory-style diagnostic pointing to OS/vendor bug when mismatch found.

### `sources/base-system/coreutils/tests/ls/symlink-loop.sh`
- Purpose: Verifies command-line symlink loop handling: display with plain `ls`, fail with `-H/-L`.
- Important symbols/config: `ln -s loop loop`; expects `returns_ 2` for dereference modes.
- Dependencies: OS must detect symlink loops (`cat loop` check).
- Integration role: Regression for command-line symlink dereference policy (fixed after 9.3 behavior).
- Risks: If loop detection unavailable, test skips.
- Study notes: Distinguishes representable symlink entry vs traversal failure.

### `sources/base-system/coreutils/tests/ls/symlink-quote.sh`
- Purpose: Ensures symlink target is quoted in long output under shell-escape quoting.
- Important symbols/config: grep for `symlink -> 'needs quoting'`.
- Dependencies: quoting engine and symlink display.
- Integration role: Regression for v8.26/v8.27 target-quoting bug.
- Risks: Pattern relies on exact formatting around arrow and quotes.
- Study notes: Focused single-bug test with strong signal.

### `sources/base-system/coreutils/tests/ls/symlink-slash.sh`
- Purpose: Confirms symlink argument with trailing slash is dereferenced as directory.
- Important symbols/config: `ls -l symlink/` expected token sequence `total 0`.
- Dependencies: trailing-slash path resolution semantics.
- Integration role: POSIX/path-handling compatibility regression.
- Risks: Minimal; depends on default long format with empty dir.
- Study notes: Guards historical pre-4.0k behavior.

### `sources/base-system/coreutils/tests/ls/time-style-diag.sh`
- Purpose: Verifies diagnostic text and exit code for invalid `--time-style`.
- Important symbols/config: `returns_ 2`; exact stderr fixture listing valid arguments.
- Dependencies: stable diagnostics in C locale.
- Integration role: CLI UX/contract test for option validation.
- Risks: Message wording changes will require fixture updates.
- Study notes: Also checks stdout remains empty on option error.

### `sources/base-system/coreutils/tests/ls/w-option.sh`
- Purpose: Comprehensive tests for `-w` width parsing, boundary behavior, and column calculation regressions.
- Important symbols/config: negative/octal invalid cases, overflow cap via `$SIZE_OFLOW`, `-w0` semantics, width 79/78 wrapping edge.
- Dependencies: `getlimits_`, terminal/color path for divide-by-zero guard.
- Integration role: Parser and formatter robustness for output width constraints.
- Risks: Some expectations compare against historical non-GNU behaviors in comments; relies on exact wrapping algorithm.
- Study notes: Includes multiple regressions up to coreutils 9.11.

### `sources/base-system/coreutils/tests/ls/x-option.sh`
- Purpose: Tests horizontal fill order for `-x` and reverse ordering interaction.
- Important symbols/config: expected `a  b` then `b  a`.
- Dependencies: column formatter.
- Integration role: Regression for coreutils 6.8/6.9 ordering bug.
- Risks: Width/terminal assumptions minimal due tiny fixture.
- Study notes: Small but precise order invariant test.

### `sources/base-system/coreutils/tests/ls/zero-option.sh`
- Purpose: Verifies `--zero` NUL-delimited output, allowed/disallowed option combinations, and disabled-format option behavior.
- Important symbols/config: allows `-l --zero`, rejects `-l --dired --zero` with exit 2, checks output equals `tr '\n' '\0'` expectation.
- Dependencies: NUL-safe comparison, option-conflict handling.
- Integration role: Contract test for machine-readable `--zero` mode.
- Risks: Subtle interplay with formatting options may evolve; fixture is strict.
- Study notes: Confirms `--zero` suppresses presentation features (`--color`, `-x`, `-m`, `-C`, quoting controls).

