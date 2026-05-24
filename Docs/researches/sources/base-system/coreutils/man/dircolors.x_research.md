# Research: sources/base-system/coreutils/man/dircolors.x

Source group: `group-001151-159b6d47b19f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/man/.gitignore`
- **Purpose:** Ignores generated man artifacts (`*.1`, `Makefile*`) in this directory.
- **Key config/symbols:** Flat allowlist of generated outputs (one entry per manpage).
- **Dependencies/integration/risk/study:** Tied to `local.mk` generation flow; if command set changes and this list lags, build products may pollute git status.

### `sources/base-system/coreutils/man/arch.x`
- **Purpose:** Include fragment for `arch(1)` man page.
- **Key symbols/config:** `[NAME]`, placeholder `[DESCRIPTION]`, `[SEE ALSO]` to `uname(1), uname(2)`.
- **Dependencies/integration/risk/study:** Consumed by `help2man` via `--include`; risk is sparse docs if help output is weak.

### `sources/base-system/coreutils/man/b2sum.x`
- **Purpose:** Man include for `b2sum`.
- **Key symbols/config:** Names BLAKE2 digest role; references `cksum(1)`.
- **Dependencies/integration/risk/study:** Works with generated options section from binary; study alongside `cksum` consolidation strategy.

### `sources/base-system/coreutils/man/base32.x`
- **Purpose:** Man include for `base32`.
- **Key symbols/config:** Minimal NAME + SEE ALSO (`basenc(1)`).
- **Dependencies/integration/risk/study:** Delegates detailed semantics to executable help and `basenc`; risk of under-documenting edge cases.

### `sources/base-system/coreutils/man/base64.x`
- **Purpose:** Man include for `base64`.
- **Key symbols/config:** Minimal section scaffold, SEE ALSO to `basenc`.
- **Dependencies/integration/risk/study:** Same generation pipeline; risk is discoverability of mode differences vs `basenc`.

### `sources/base-system/coreutils/man/basename.x`
- **Purpose:** Man include for `basename`.
- **Key symbols/config:** NAME and SEE ALSO (`dirname`, `readlink`).
- **Dependencies/integration/risk/study:** Integrated by help2man; study command pairing with `dirname` and path canonicalization tools.

### `sources/base-system/coreutils/man/basenc.x`
- **Purpose:** Rich include for `basenc`.
- **Key symbols/config:** `[ENCODING EXAMPLES]` demonstrates `--base64`, `--base64url`, `--base32`, `--base32hex`, `--base16`, bitwise encodings, `--z85`.
- **Dependencies/integration/risk/study:** Depends on executable option output + this curated examples block; risk is stale examples when encoding behavior changes.

### `sources/base-system/coreutils/man/cat.x`
- **Purpose:** Man include for `cat`.
- **Key symbols/config:** Basic NAME/placeholder description + SEE ALSO `tac`.
- **Dependencies/integration/risk/study:** Generated options come from binary; minimal static text limits nuanced behavioral notes.

### `sources/base-system/coreutils/man/chcon.x`
- **Purpose:** Man include for SELinux `chcon`.
- **Key symbols/config:** Only NAME and placeholder description.
- **Dependencies/integration/risk/study:** Relies heavily on runtime `--help`; risk: security-context semantics may be insufficiently explained.

### `sources/base-system/coreutils/man/chgrp.x`
- **Purpose:** Man include for `chgrp`.
- **Key symbols/config:** NAME + SEE ALSO `chown(1), chown(2)`.
- **Dependencies/integration/risk/study:** Coupled conceptually to ownership tools; risk is minimal explanation of recursive/link behavior.

### `sources/base-system/coreutils/man/chmod.x`
- **Purpose:** Detailed authoritative text for `chmod`.
- **Key symbols/config:** Symbolic mode grammar (`[ugoa][+-=][rwxXstugo]`), numeric modes, setuid/setgid/sticky semantics, symlink behavior notes.
- **Dependencies/integration/risk/study:** Supplements generated option block; integration-critical for permission semantics. Risk: policy-dependent kernel behavior can differ from user expectation.

### `sources/base-system/coreutils/man/chown.x`
- **Purpose:** Detailed include for ownership changes.
- **Key symbols/config:** Owner/group operand forms (`owner`, `owner:group`, `:group`, empty), relation to `chgrp`.
- **Dependencies/integration/risk/study:** Depends on `chown(2)` semantics; risk: users may misread empty/colon forms without examples.

### `sources/base-system/coreutils/man/chroot.x`
- **Purpose:** Man include for `chroot`.
- **Key symbols/config:** NAME and SEE ALSO `chroot(2)`.
- **Dependencies/integration/risk/study:** Sparse static text; security/namespace caveats likely only in help/manual elsewhere.

### `sources/base-system/coreutils/man/cksum.x`
- **Purpose:** Man include for checksum front-end.
- **Key symbols/config:** Positions tool as compute/verify checksums.
- **Dependencies/integration/risk/study:** Central node for digest-family SEE ALSO links; risk if algorithm guidance is not explicit here.

### `sources/base-system/coreutils/man/comm.x`
- **Purpose:** Man include for `comm`.
- **Key symbols/config:** Sorted-file line comparison; SEE ALSO `join`, `uniq`.
- **Dependencies/integration/risk/study:** Assumes sorted input behavior understood; risk of user misuse with unsorted data.

### `sources/base-system/coreutils/man/coreutils.x`
- **Purpose:** Man include for single-binary `coreutils`.
- **Key symbols/config:** Minimal NAME/description scaffold.
- **Dependencies/integration/risk/study:** Relevant when `SINGLE_BINARY` builds are enabled; risk is weak discoverability of applet dispatch behavior.

### `sources/base-system/coreutils/man/cp.x`
- **Purpose:** Man include for `cp`.
- **Key symbols/config:** Basic copy summary + SEE ALSO `install`.
- **Dependencies/integration/risk/study:** Option semantics sourced dynamically; risk if overwrite/link/attr nuances are only in help text.

### `sources/base-system/coreutils/man/csplit.x`
- **Purpose:** Man include for `csplit`.
- **Key symbols/config:** Context-line-driven splitting statement.
- **Dependencies/integration/risk/study:** Sparse static docs; regex/suffix behavior depends on generated options.

### `sources/base-system/coreutils/man/cut.x`
- **Purpose:** Man include for `cut`.
- **Key symbols/config:** High-level “remove sections from lines.”
- **Dependencies/integration/risk/study:** Missing static caveats (multibyte delimiters, field handling); rely on runtime help/manual.

### `sources/base-system/coreutils/man/date.x`
- **Purpose:** Hybrid include for `date`, with explicit synopsis and date-string notes.
- **Key symbols/config:** Two synopsis forms; `[DATE STRING]` grammar note shared with `touch.x`.
- **Dependencies/integration/risk/study:** Must stay in sync with `touch.x` comment; risk of drift if only one file updated.

### `sources/base-system/coreutils/man/dd.x`
- **Purpose:** Man include for `dd`.
- **Key symbols/config:** Basic convert/copy summary.
- **Dependencies/integration/risk/study:** Low static detail; block-size/conv semantics are likely under-documented here.

### `sources/base-system/coreutils/man/df.x`
- **Purpose:** Detailed include for filesystem space reporting.
- **Key symbols/config:** Default block size behavior (`1K` vs `POSIXLY_CORRECT` `512`), mounted device-node handling.
- **Dependencies/integration/risk/study:** Depends on mount/sysfs behaviors; risk: platform-specific limitations (no unmounted FS introspection).

### `sources/base-system/coreutils/man/dir.x`
- **Purpose:** Man include for `dir` alias-style listing.
- **Key symbols/config:** SEE ALSO `dircolors`.
- **Dependencies/integration/risk/study:** Primarily variant of `ls`; risk is duplicated sparse docs across `dir/ls/vdir`.

### `sources/base-system/coreutils/man/dircolors.x`
- **Purpose:** Man include for `dircolors`.
- **Key symbols/config:** “color setup for ls” summary.
- **Dependencies/integration/risk/study:** Depends on `ls` color env integration; lacks static config examples.

### `sources/base-system/coreutils/man/dirname.x`
- **Purpose:** Man include for `dirname`.
- **Key symbols/config:** Path tail stripping + SEE ALSO `basename`, `readlink`.
- **Dependencies/integration/risk/study:** Pairing with `basename` is core usage pattern; sparse edge-case docs.

### `sources/base-system/coreutils/man/du.x`
- **Purpose:** Include for `du` with explicit pattern semantics.
- **Key symbols/config:** `[PATTERNS]` defines shell-glob behavior for `--exclude`.
- **Dependencies/integration/risk/study:** Important distinction from regex; risk: user confusion on glob vs regex syntax.

### `sources/base-system/coreutils/man/dummy-man`
- **Purpose:** Shell fallback replacing `help2man` when Perl/cross-compile unavailable.
- **Key symbols/config:** `run_help2man` compatibility options (`--output`, `--include`, `--source`), stub generation path, `fatal_`, `basename_`.
- **Dependencies/integration/risk/study:** Integrated by `local.mk`; depends on distributed `.1` files and POSIX tools (`sed`, `expr`, `cp`). Risk: may silently ship stale prebuilt manpages or generic stub if include missing.

### `sources/base-system/coreutils/man/echo.x`
- **Purpose:** Man include for `echo`.
- **Key symbols/config:** SEE ALSO `printf(1)`.
- **Dependencies/integration/risk/study:** Important because `echo` portability is tricky; this file itself gives minimal caution.

### `sources/base-system/coreutils/man/env.x`
- **Purpose:** Include for `env` with script and signal notes.
- **Key symbols/config:** `[SCRIPT OPTION HANDLING]` explains `-S`; `[NOTES]` quotes POSIX exec signal guidance.
- **Dependencies/integration/risk/study:** Cross-links low-level signal syscalls; risk: users may miss signal inheritance implications in wrappers.

### `sources/base-system/coreutils/man/expand.x`
- **Purpose:** Man include for `expand`.
- **Key symbols/config:** Tab-to-space summary; SEE ALSO `unexpand`.
- **Dependencies/integration/risk/study:** Complementary pair with `unexpand`; sparse tab stop nuance.

### `sources/base-system/coreutils/man/expr.x`
- **Purpose:** Man include for `expr`.
- **Key symbols/config:** Minimal expression-evaluation summary.
- **Dependencies/integration/risk/study:** Operator precedence quirks not documented here; rely on generated help/full manual.

### `sources/base-system/coreutils/man/factor.x`
- **Purpose:** Man include for `factor`.
- **Key symbols/config:** Minimal factorization summary.
- **Dependencies/integration/risk/study:** Low-risk stub; lacks integer range/performance notes.

### `sources/base-system/coreutils/man/false.x`
- **Purpose:** Man include for `false`.
- **Key symbols/config:** Exit-failure behavior.
- **Dependencies/integration/risk/study:** Trivial command; integration mostly scripting semantics.

### `sources/base-system/coreutils/man/fmt.x`
- **Purpose:** Man include for `fmt`.
- **Key symbols/config:** “simple optimal text formatter.”
- **Dependencies/integration/risk/study:** Missing static algorithm/width caveats; check full docs for sentence mode details.

### `sources/base-system/coreutils/man/fold.x`
- **Purpose:** Man include for `fold`.
- **Key symbols/config:** Width wrapping summary; SEE ALSO `fmt`.
- **Dependencies/integration/risk/study:** Distinct char/byte width behavior not described here.

### `sources/base-system/coreutils/man/groups.x`
- **Purpose:** Man include for `groups`.
- **Key symbols/config:** SEE ALSO `getent`.
- **Dependencies/integration/risk/study:** NSS/back-end resolution behavior external to this doc.

### `sources/base-system/coreutils/man/head.x`
- **Purpose:** Man include for `head`.
- **Key symbols/config:** First-part output; SEE ALSO `tail`.
- **Dependencies/integration/risk/study:** Pair use with `tail`; minimal static detail on byte/line flags.

### `sources/base-system/coreutils/man/help2man`
- **Purpose:** Core Perl generator that builds man pages from `--help`/`--version` plus `.x` includes.
- **Key symbols/config:** Option parser (`Getopt::Long`), include-section model (`%include/%replace/%append/%append_match`), `SOURCE_DATE_EPOCH` reproducible date handling, hyperlink marker conversion, option formatting (`convert_option`), loose indent mode.
- **Dependencies/integration/risk/study:** Depends on executable output format stability, Perl modules, locale assumptions (`C` only in this bundled variant). High integration importance: this script determines manpage structure and rendering quality. Risks: fragile regex parsing against unusual help output; localization/format changes can break section extraction.

### `sources/base-system/coreutils/man/hostid.x`
- **Purpose:** Man include for `hostid`.
- **Key symbols/config:** Numeric host identifier; SEE ALSO `gethostid(3)`.
- **Dependencies/integration/risk/study:** Host ID semantics are platform-specific; this stub doesn’t qualify that.

### `sources/base-system/coreutils/man/hostname.x`
- **Purpose:** Man include for `hostname`.
- **Key symbols/config:** Set/print host name summary.
- **Dependencies/integration/risk/study:** Behavior may vary with privileges/system APIs; minimal static warning.

### `sources/base-system/coreutils/man/id.x`
- **Purpose:** Man include for `id`.
- **Key symbols/config:** Real/effective UID/GID summary.
- **Dependencies/integration/risk/study:** NSS and identity mapping details external; sparse static examples.

### `sources/base-system/coreutils/man/install.x`
- **Purpose:** Man include for `install`.
- **Key symbols/config:** Copy + attribute-setting summary; SEE ALSO `cp`.
- **Dependencies/integration/risk/study:** Special-cased in `local.mk` (`ginstall` binary used to generate `install.1`).

### `sources/base-system/coreutils/man/join.x`
- **Purpose:** Man include for `join`.
- **Key symbols/config:** Join-on-field summary; SEE ALSO `comm`, `uniq`.
- **Dependencies/integration/risk/study:** Sorted-input expectations implicit; misuse risk if unsorted files.

### `sources/base-system/coreutils/man/kill.x`
- **Purpose:** Man include for `kill`.
- **Key symbols/config:** Signal sending/listing summary; SEE ALSO `kill(2)`.
- **Dependencies/integration/risk/study:** Signal naming/number portability not detailed in static fragment.

### `sources/base-system/coreutils/man/link.x`
- **Purpose:** Man include for low-level `link`.
- **Key symbols/config:** Explicit “call link function”; SEE ALSO `link(2)`.
- **Dependencies/integration/risk/study:** Hard-link semantics depend on FS constraints; sparse caution text.

### `sources/base-system/coreutils/man/ln.x`
- **Purpose:** Man include for `ln`.
- **Key symbols/config:** General link creation; SEE ALSO `link(2), symlink(2)`.
- **Dependencies/integration/risk/study:** Distinguishing hard vs symbolic links depends on runtime help details.

### `sources/base-system/coreutils/man/local.mk`
- **Purpose:** Build-system definition for manpage generation and dependencies.
- **Key symbols/config:** `run_help2man` selection (Perl vs `dummy-man`), `CROSS_COMPILING`, `HAVE_PERL`, `BOLD_MAN_REFS`, `man1_MANS`, `EXTRA_MANS`, explicit per-man binary deps, `.x.1` rule, reproducible `SOURCE_DATE_EPOCH`.
- **Dependencies/integration/risk/study:** Integrates Automake, built binaries, include fragments, and help2man pipeline. Risks: stale dependency map when commands added/renamed; special-case mapping (`install`/`test`) is easy to break.

### `sources/base-system/coreutils/man/logname.x`
- **Purpose:** Man include for `logname`.
- **Key symbols/config:** Login-name summary; SEE ALSO `getlogin(3)`.
- **Dependencies/integration/risk/study:** Session/login source may differ across environments; not explained here.

### `sources/base-system/coreutils/man/ls.x`
- **Purpose:** Man include for `ls`.
- **Key symbols/config:** Directory listing summary + `dircolors` link.
- **Dependencies/integration/risk/study:** Heavy behavior surface mostly left to generated output/full manual.

### `sources/base-system/coreutils/man/md5sum.x`
- **Purpose:** Man include for `md5sum` with security warning.
- **Key symbols/config:** `[BUGS]` explicitly discourages MD5 for security; points to `cksum(1)` SHA-2/SHA-3/BLAKE2.
- **Dependencies/integration/risk/study:** Important security guidance is static here; risk if users ignore warning due to “BUGS” placement.

### `sources/base-system/coreutils/man/mkdir.x`
- **Purpose:** Man include for `mkdir`.
- **Key symbols/config:** Basic summary + SEE ALSO `mkdir(2)`.
- **Dependencies/integration/risk/study:** Permission/parents behavior details omitted from static text.

### `sources/base-system/coreutils/man/mkfifo.x`
- **Purpose:** Man include for `mkfifo`.
- **Key symbols/config:** FIFO creation summary + SEE ALSO `mkfifo(3)`.
- **Dependencies/integration/risk/study:** Filesystem/umask details not captured in fragment.

### `sources/base-system/coreutils/man/mknod.x`
- **Purpose:** Man include for `mknod`.
- **Key symbols/config:** Special-file creation summary + SEE ALSO `mknod(2)`.
- **Dependencies/integration/risk/study:** Privilege and device-number caveats not statically documented.

### `sources/base-system/coreutils/man/mktemp.x`
- **Purpose:** Man include for temporary file/dir creation.
- **Key symbols/config:** SEE ALSO `mkstemp/mkdtemp/mktemp`.
- **Dependencies/integration/risk/study:** Security-sensitive command; fragment lacks explicit insecure-pattern warnings.

### `sources/base-system/coreutils/man/mv.x`
- **Purpose:** Man include for `mv`.
- **Key symbols/config:** Move/rename summary + SEE ALSO `rename(2)`.
- **Dependencies/integration/risk/study:** Cross-filesystem behavior nuances rely on generated help/manual.

### `sources/base-system/coreutils/man/nice.x`
- **Purpose:** Man include for `nice`.
- **Key symbols/config:** Scheduling-priority summary; SEE ALSO `nice(2), renice(1)`.
- **Dependencies/integration/risk/study:** Privilege limits and scheduler policy differences not described.

### `sources/base-system/coreutils/man/nl.x`
- **Purpose:** Man include for `nl`.
- **Key symbols/config:** Line-numbering summary.
- **Dependencies/integration/risk/study:** Formatting modes and section logic absent from static text.

### `sources/base-system/coreutils/man/nohup.x`
- **Purpose:** Man include for `nohup`.
- **Key symbols/config:** Hangup immunity summary.
- **Dependencies/integration/risk/study:** Redirection/file fallback details mostly dynamic.

### `sources/base-system/coreutils/man/nproc.x`
- **Purpose:** Man include for `nproc`.
- **Key symbols/config:** Processor count availability summary.
- **Dependencies/integration/risk/study:** Affinity/cgroup constraints not covered in static text.

### `sources/base-system/coreutils/man/numfmt.x`
- **Purpose:** Man include for `numfmt`.
- **Key symbols/config:** Human-readable number conversion summary.
- **Dependencies/integration/risk/study:** Locale/rounding nuances rely on generated options/docs.

### `sources/base-system/coreutils/man/od.x`
- **Purpose:** Man include for `od` with quick examples.
- **Key symbols/config:** `[EXAMPLES]` for hexdump-like and default octal modes.
- **Dependencies/integration/risk/study:** Useful onboarding snippet; risk: examples may not reflect all defaults on every build.

### `sources/base-system/coreutils/man/paste.x`
- **Purpose:** Man include for `paste`.
- **Key symbols/config:** Merge-lines summary.
- **Dependencies/integration/risk/study:** Delimiter/serial mode details omitted.

### `sources/base-system/coreutils/man/pathchk.x`
- **Purpose:** Man include for `pathchk`.
- **Key symbols/config:** Validity/portability check summary.
- **Dependencies/integration/risk/study:** Standards-specific checks not explained in fragment.

### `sources/base-system/coreutils/man/pinky.x`
- **Purpose:** Man include for `pinky`.
- **Key symbols/config:** “lightweight finger” summary.
- **Dependencies/integration/risk/study:** Data-source/privacy nuances not described.

### `sources/base-system/coreutils/man/pr.x`
- **Purpose:** Man include for `pr`.
- **Key symbols/config:** Print-format conversion summary.
- **Dependencies/integration/risk/study:** Pagination/header defaults are undocumented here.

### `sources/base-system/coreutils/man/printenv.x`
- **Purpose:** Man include for `printenv`.
- **Key symbols/config:** Print environment summary.
- **Dependencies/integration/risk/study:** Exit-code and missing-var behavior mostly from generated help.

### `sources/base-system/coreutils/man/printf.x`
- **Purpose:** Man include for `printf`.
- **Key symbols/config:** Formatting summary + SEE ALSO `printf(3)`.
- **Dependencies/integration/risk/study:** Shell/builtin differences and escape semantics need fuller docs.

### `sources/base-system/coreutils/man/ptx.x`
- **Purpose:** Man include for `ptx`.
- **Key symbols/config:** Permuted index summary.
- **Dependencies/integration/risk/study:** Keyword extraction/sort semantics not present in static text.

### `sources/base-system/coreutils/man/pwd.x`
- **Purpose:** Man include for `pwd`.
- **Key symbols/config:** Working directory summary; SEE ALSO `getcwd(3)`.
- **Dependencies/integration/risk/study:** Logical vs physical path behavior likely under-documented here.

### `sources/base-system/coreutils/man/readlink.x`
- **Purpose:** Man include for `readlink` with guidance.
- **Key symbols/config:** Notes `realpath(1)` is better for canonicalization; SEE ALSO links syscall/libc variants.
- **Dependencies/integration/risk/study:** Clear integration boundary between link-reading and canonicalization tools.

### `sources/base-system/coreutils/man/realpath.x`
- **Purpose:** Man include for `realpath`.
- **Key symbols/config:** Resolved-path summary; SEE ALSO includes `readlink`.
- **Dependencies/integration/risk/study:** Complementary to `readlink`; sparse about nonexistent-path handling.

### `sources/base-system/coreutils/man/rm.x`
- **Purpose:** Detailed include for `rm` interaction model.
- **Key symbols/config:** Explains `-I/--interactive=once` threshold behavior, unwritable-file prompts, recursive flags.
- **Dependencies/integration/risk/study:** Safety-critical semantics documented here; risk: users may still assume shell-alias behavior.

### `sources/base-system/coreutils/man/rmdir.x`
- **Purpose:** Man include for `rmdir`.
- **Key symbols/config:** Empty-directory removal summary + `rmdir(2)`.
- **Dependencies/integration/risk/study:** Parent-pruning options and failure causes not statically covered.

### `sources/base-system/coreutils/man/runcon.x`
- **Purpose:** Include for SELinux context execution (`runcon`).
- **Key symbols/config:** Context component flags (`-c/-t/-u/-r/-l`) and complete-context behavior.
- **Dependencies/integration/risk/study:** Security-context correctness is high-risk; fragment warns only carefully chosen contexts work.

### `sources/base-system/coreutils/man/seq.x`
- **Purpose:** Man include for `seq`.
- **Key symbols/config:** Number-sequence summary.
- **Dependencies/integration/risk/study:** Floating-point/format behavior not documented in static text.

### `sources/base-system/coreutils/man/sha1sum.x`
- **Purpose:** Man include for `sha1sum` with security warning block.
- **Key symbols/config:** `[BUGS]` text appears to mention MD5 (likely copy issue) while file is SHA1.
- **Dependencies/integration/risk/study:** Risk: wording inconsistency can confuse; still directs users to stronger digests via `cksum(1)`.

### `sources/base-system/coreutils/man/sha224sum.x`
- **Purpose:** Man include for `sha224sum`.
- **Key symbols/config:** Basic digest summary + SEE ALSO `cksum`.
- **Dependencies/integration/risk/study:** Minimal guidance; no explicit threat-model notes.

### `sources/base-system/coreutils/man/sha256sum.x`
- **Purpose:** Man include for `sha256sum`.
- **Key symbols/config:** Basic digest summary + SEE ALSO `cksum`.
- **Dependencies/integration/risk/study:** Same integration pattern as other hash tools.

### `sources/base-system/coreutils/man/sha384sum.x`
- **Purpose:** Man include for `sha384sum`.
- **Key symbols/config:** Basic digest summary + SEE ALSO `cksum`.
- **Dependencies/integration/risk/study:** Sparse static notes; generated options carry most usability detail.

### `sources/base-system/coreutils/man/sha512sum.x`
- **Purpose:** Man include for `sha512sum`.
- **Key symbols/config:** Basic digest summary + SEE ALSO `cksum`.
- **Dependencies/integration/risk/study:** Same risk profile as sibling digest stubs.

### `sources/base-system/coreutils/man/shred.x`
- **Purpose:** Man include for `shred`.
- **Key symbols/config:** Overwrite/delete summary.
- **Dependencies/integration/risk/study:** High-risk command; medium-specific guarantees not detailed in this fragment.

### `sources/base-system/coreutils/man/shuf.x`
- **Purpose:** Man include for `shuf`.
- **Key symbols/config:** Random permutation summary.
- **Dependencies/integration/risk/study:** RNG source/seed behavior not covered statically.

### `sources/base-system/coreutils/man/sleep.x`
- **Purpose:** Man include for `sleep`.
- **Key symbols/config:** Delay summary + SEE ALSO `sleep(3)`.
- **Dependencies/integration/risk/study:** Fractional/unit parsing details likely only in runtime help.

### `sources/base-system/coreutils/man/sort.x`
- **Purpose:** Man include for `sort`.
- **Key symbols/config:** Sorting summary + SEE ALSO `shuf`, `uniq`.
- **Dependencies/integration/risk/study:** Locale/collation complexity not present in static block.

### `sources/base-system/coreutils/man/split.x`
- **Purpose:** Man include for `split`.
- **Key symbols/config:** File splitting summary.
- **Dependencies/integration/risk/study:** Naming/suffix strategies not statically explained.

### `sources/base-system/coreutils/man/stat.x`
- **Purpose:** Man include for `stat`.
- **Key symbols/config:** File/filesystem status summary + SEE ALSO `stat(2)`, `statfs(2)`, `statx(2)`.
- **Dependencies/integration/risk/study:** Platform syscall support varies; static text correctly hints multi-API context.

### `sources/base-system/coreutils/man/stdbuf.x`
- **Purpose:** Include for `stdbuf` with example and GLIBC caveat.
- **Key symbols/config:** NAME paragraph formatting, pipeline example, `[BUGS]` on fully buffered mode undefined on GLIBC.
- **Dependencies/integration/risk/study:** Depends on libc/stdio internals; caveat is critical for reliability expectations.

### `sources/base-system/coreutils/man/stty.x`
- **Purpose:** Man include for `stty`.
- **Key symbols/config:** Terminal setting summary.
- **Dependencies/integration/risk/study:** Device/TTY-specific behavior not statically documented.

### `sources/base-system/coreutils/man/sum.x`
- **Purpose:** Man include for `sum`.
- **Key symbols/config:** Legacy checksum/block count summary.
- **Dependencies/integration/risk/study:** Algorithm differences/security unsuitability not discussed here.

### `sources/base-system/coreutils/man/sync.x`
- **Purpose:** Man include for `sync` with persistence caveat.
- **Key symbols/config:** `[BUGS]` notes variable guarantees; SEE ALSO fsync-family syscalls.
- **Dependencies/integration/risk/study:** Good integration pointer to kernel-level durability APIs; risk is over-trusting command completion.

### `sources/base-system/coreutils/man/tac.x`
- **Purpose:** Man include for `tac`.
- **Key symbols/config:** Reverse concatenation summary; SEE ALSO `cat`, `rev`.
- **Dependencies/integration/risk/study:** Complements `cat`; delimiter/regex modes not static here.

### `sources/base-system/coreutils/man/tail.x`
- **Purpose:** Man include for `tail`.
- **Key symbols/config:** Last-part output summary + SEE ALSO `head`.
- **Dependencies/integration/risk/study:** Follow/retry semantics left to generated help.

### `sources/base-system/coreutils/man/tee.x`
- **Purpose:** Man include for `tee`.
- **Key symbols/config:** stdin fan-out summary.
- **Dependencies/integration/risk/study:** Error-handling options not in fragment.

### `sources/base-system/coreutils/man/test.x`
- **Purpose:** Include for `test`/`[` with custom synopsis forms.
- **Key symbols/config:** Multiple invocation syntaxes (`test EXPR`, `[` ... `]`, option form), doclifter escape comments.
- **Dependencies/integration/risk/study:** Special generation mapping in `local.mk` to `src/[`; risk: synopsis drift vs parser semantics.

### `sources/base-system/coreutils/man/timeout.x`
- **Purpose:** Man include for `timeout`.
- **Key symbols/config:** Time-limit summary; SEE ALSO `kill`; Y2038 bug note.
- **Dependencies/integration/risk/study:** Platform time_t limits explicitly called out; important operational risk.

### `sources/base-system/coreutils/man/touch.x`
- **Purpose:** Include for `touch` with shared date-string semantics.
- **Key symbols/config:** `[DATE STRING]` paragraph mirrored with `date.x`.
- **Dependencies/integration/risk/study:** Sync requirement with `date.x` is explicit; drift risk if edits are one-sided.

### `sources/base-system/coreutils/man/tr.x`
- **Purpose:** Include for `tr` with locale warning.
- **Key symbols/config:** `[BUGS]` recommends `LC_ALL=C` for reliable single-byte behavior.
- **Dependencies/integration/risk/study:** Critical internationalization caveat; risk in multibyte locales.

### `sources/base-system/coreutils/man/true.x`
- **Purpose:** Man include for `true`.
- **Key symbols/config:** Successful no-op summary.
- **Dependencies/integration/risk/study:** Trivial command, script-control-flow relevance.

### `sources/base-system/coreutils/man/truncate.x`
- **Purpose:** Man include for `truncate`.
- **Key symbols/config:** Size shrink/extend summary + SEE ALSO `truncate(2)`, `ftruncate(2)`, `dd(1)`.
- **Dependencies/integration/risk/study:** Sparse on sparse-file effects and filesystem semantics.

### `sources/base-system/coreutils/man/tsort.x`
- **Purpose:** Man include for `tsort`.
- **Key symbols/config:** Topological sort summary.
- **Dependencies/integration/risk/study:** Cycle handling details absent from static text.

### `sources/base-system/coreutils/man/tty.x`
- **Purpose:** Man include for `tty`.
- **Key symbols/config:** Reports terminal attached to stdin.
- **Dependencies/integration/risk/study:** Non-tty behavior/exit codes not statically specified.

### `sources/base-system/coreutils/man/uname.x`
- **Purpose:** Man include for `uname`.
- **Key symbols/config:** System info summary; SEE ALSO `arch(1), uname(2)`.
- **Dependencies/integration/risk/study:** Cross-links applet overlap (`arch` effectively `uname -m`).

### `sources/base-system/coreutils/man/unexpand.x`
- **Purpose:** Man include for `unexpand`.
- **Key symbols/config:** Space-to-tab summary + SEE ALSO `expand`.
- **Dependencies/integration/risk/study:** Tabstop behavior not documented in static fragment.

### `sources/base-system/coreutils/man/uniq.x`
- **Purpose:** Man include for `uniq`.
- **Key symbols/config:** Repeated-line handling summary; SEE ALSO `comm`, `join`, `sort`.
- **Dependencies/integration/risk/study:** Adjacency requirement (usually sorted input) not explicitly stated here.

### `sources/base-system/coreutils/man/unlink.x`
- **Purpose:** Man include for `unlink`.
- **Key symbols/config:** Direct syscall-style removal summary + SEE ALSO `unlink(2)`.
- **Dependencies/integration/risk/study:** Single-path operation semantics understated but straightforward.

### `sources/base-system/coreutils/man/uptime.x`
- **Purpose:** Man include for `uptime`.
- **Key symbols/config:** Runtime duration summary.
- **Dependencies/integration/risk/study:** Load/user fields and data source details absent in static text.

### `sources/base-system/coreutils/man/users.x`
- **Purpose:** Man include for `users`.
- **Key symbols/config:** Logged-in usernames summary; SEE ALSO `getent`, `who`.
- **Dependencies/integration/risk/study:** Depends on utmp/session data quality; sparse caveats.

### `sources/base-system/coreutils/man/vdir.x`
- **Purpose:** Man include for `vdir`.
- **Key symbols/config:** Directory listing summary; SEE ALSO `dircolors`.
- **Dependencies/integration/risk/study:** Variant of `ls` output style; docs are minimal like `dir/ls`.

### `sources/base-system/coreutils/man/viewman`
- **Purpose:** Developer helper script to generate and preview a manpage locally.
- **Key symbols/config:** Reads `../lib/config.h` for `BOLD_MAN_REFS`, maps `test/[` and `install/ginstall`, runs `help2man` piped to `preconv | groff | less`.
- **Dependencies/integration/risk/study:** Depends on build tree binaries and viewer toolchain. Risk: not part of install path; local environment differences can mask rendering issues.

### `sources/base-system/coreutils/man/wc.x`
- **Purpose:** Man include for `wc`.
- **Key symbols/config:** Newline/word/byte counting summary.
- **Dependencies/integration/risk/study:** Locale and multibyte count caveats not in static text.

### `sources/base-system/coreutils/man/who.x`
- **Purpose:** Man include for `who`.
- **Key symbols/config:** Logged-on user display summary.
- **Dependencies/integration/risk/study:** utmp/system accounting dependencies are implicit.

### `sources/base-system/coreutils/man/whoami.x`
- **Purpose:** Man include for `whoami`.
- **Key symbols/config:** Effective username summary.
- **Dependencies/integration/risk/study:** Identity source straightforward; sparse but sufficient.

### `sources/base-system/coreutils/man/yes.x`
- **Purpose:** Man include for `yes`.
- **Key symbols/config:** Repeated string output until termination.
- **Dependencies/integration/risk/study:** Potential resource abuse not mentioned in static fragment; behavior otherwise simple.

