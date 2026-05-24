# Research: sources/base-system/glibc/scripts/check-obsolete-constructs.py

Source group: `group-002574-5be63c2a3656`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/scripts/abi-versions.awk`
- Purpose: Generates `abi-versions.h` from `Versions.all` to map ABI version names to stable numeric IDs and alias macros.
- Important symbols/config: `ABI_<lib>_<ver>`, `VERSION_<lib>_<ver>`, alias handling via `old = new` lines, per-library state (`thislib`, `libid`, `n`).
- Dependencies: AWK, structured `Versions.all` syntax (`lib { ... }`, `}`).
- Integration role: Feeds `include/shlib-compat.h` compatibility logic at compile time.
- Risks: Input format drift silently mis-generates compatibility macros; symbol name sanitization (`gsub`) can collapse distinct names.
- Study notes: Verify with generated header diff after version-script changes.

### FILE: `sources/base-system/glibc/scripts/abilist.awk`
- Purpose: Normalizes `objdump --dynamic-syms` output into stable ABI symbol list(s).
- Important symbols/config: `combine`, `combine_fullname`, `parse_names`, `include_private`, `include_abi_version`, regex filters (`filename_regexp`, `libname_regexp`), type normalization (`DF`/`DO`/TLS/opd handling).
- Dependencies: AWK, binutils `objdump` output conventions, `sort -u`.
- Integration role: ABI baseline generation/comparison for regression detection across arches/libs.
- Risks: Tight coupling to `objdump` field layout; unusual target symbol encodings can trigger hard failure.
- Study notes: High-value to test against multiple binutils versions and arches with `.opd`/ifunc behavior.

### FILE: `sources/base-system/glibc/scripts/backport-support.sh`
- Purpose: Backports glibc `support/` subtree (plus this script) from upstream branch to downstream tree as patch or commit.
- Important symbols/config: `branch=origin/master`, `initial_commit`, `patch_targets`, subcommands `patch|commit`.
- Dependencies: `git`, clean working tree for `commit` mode.
- Integration role: Maintenance workflow for syncing test/support infra without full tree backport.
- Risks: Hardcoded branch/commit assumptions; typo likely present (`GTT_CONFIG_NOSYSTEM` vs `GIT_CONFIG_NOSYSTEM`), partial backport excludes external Makefile/test-skeleton adjustments.
- Study notes: Validate branch policy before use; run in throwaway branch first.

### FILE: `sources/base-system/glibc/scripts/build-many-glibcs.py`
- Purpose: End-to-end orchestrator for fetching toolchain sources and building host libs, cross-compilers, glibc variants, syscall list updates, and bot cycles.
- Important symbols/config: `Context`, `Config`, `Glibc`, `CommandList`; actions (`checkout`, `compilers`, `glibcs`, `bot`, etc.); JSON state files (`versions.json`, `build-state.json`, `bot-config.json`); huge `add_all_configs` matrix.
- Dependencies: Python 3, required host tools/version checks, network (for checkout), GNU build stack, `make`.
- Integration role: Core CI/repro harness for broad architecture coverage and regression tracking.
- Risks: Very high complexity and statefulness; stale default versions/URLs; long-running rebuild cost; partial failures can leave confusing state/log artifacts.
- Study notes: Start with `list-compilers`/`list-glibcs`; inspect generated `Makefile` + wrapper behavior; understand `build-state` delta logic before modifying.

### FILE: `sources/base-system/glibc/scripts/check-c++-types.sh`
- Purpose: Detects C++ ABI-relevant typedef mangling changes by compiling `foo(<type>)` signatures and diffing against baseline data.
- Important symbols/config: Hardcoded type list; filters compiler flags (`-fgnu89-inline` stripped); final `diff -N -U0 $data -`.
- Dependencies: Bash, C++ compiler, headers, `sed`, `diff`.
- Integration role: Guards against silent ABI drift in C/C++ exposed typedefs.
- Risks: Compiler/assembler output format assumptions in `sed` mangling extraction; target-specific false positives.
- Study notes: Regenerate baseline only with ABI review, not as routine churn.

### FILE: `sources/base-system/glibc/scripts/check-execstack.awk`
- Purpose: Validates `readelf -l` outputs for executable stack policy (`PT_GNU_STACK` and default behavior).
- Important symbols/config: `xfail` expected-failure list, default marker first file (`execstack-no|execstack-yes`), exit codes 0/1/2.
- Dependencies: AWK, consistent `readelf -l` formatting.
- Integration role: Security hardening check in ELF QA pipeline.
- Risks: Input ordering contract is strict; format drift yields sanity failures.
- Study notes: Keep xfail list minimal and tied to known platform/toolchain exceptions.

### FILE: `sources/base-system/glibc/scripts/check-initfini.awk`
- Purpose: Fails if `_init` or `_fini` appear in `.dynsym` of shared objects.
- Important symbols/config: `sanity` check on `readelf -W --dyn-syms` header; `_init/_fini` flags; exit 0/1/2.
- Dependencies: AWK + `readelf`.
- Integration role: Enforces modern init/fini handling (no exported legacy hooks).
- Risks: Relies on field position (`$8` symbol); tool output format changes can mis-detect.
- Study notes: Pair with linker/script changes touching dynamic symbol visibility.

### FILE: `sources/base-system/glibc/scripts/check-installed-headers.sh`
- Purpose: Compiles one-header translation units under multiple C/C++ standards, feature macros, and `_FORTIFY_SOURCE` levels.
- Important symbols/config: `c_modes`, `cxx_modes`, `lib_modes`, `maximum_fortify`, skip list (`bits/*`, `rpcsvc/*.x`, etc.), x86_64 special-case for `sys/vm86.h`.
- Dependencies: POSIX shell, compiler command passed in, `mktemp`, `seq`, `sed`.
- Integration role: Installation QA for header self-sufficiency and macro-mode robustness.
- Risks: Runtime cost combinatorics; false failures from intentionally non-standalone headers if skip list misses cases.
- Study notes: Changes to installed header set should update skip rationale explicitly.

### FILE: `sources/base-system/glibc/scripts/check-local-headers.sh`
- Purpose: Scans dependency files to detect accidental inclusion of host-local headers outside allowed paths.
- Important symbols/config: `includedir`, `objpfx`, large AWK `exclude` regex whitelist.
- Dependencies: Bash, AWK, `.d` dependency files from object builds.
- Integration role: Prevents non-hermetic host contamination during glibc builds.
- Risks: Regex allowlist is brittle; new legitimate external include paths need deliberate updates.
- Study notes: Investigate any hit as potential reproducibility or portability bug first.

### FILE: `sources/base-system/glibc/scripts/check-localplt.awk`
- Purpose: Compares actual local PLT references against expected allow/require list.
- Important symbols/config: Expected-file grammar supports mandatory, optional (`?`), and acceptable relocation alternatives (`+ RELA|REL <RELOC>`).
- Dependencies: AWK; producer tool `elf/check-localplt`.
- Integration role: Enforces PLT hygiene and catches unexpected inter-library call indirections.
- Risks: Grammar/format mismatch yields exit 2; architecture relocation variants can cause noise if expectations lag.
- Study notes: Treat new PLT entries as performance/security review events.

### FILE: `sources/base-system/glibc/scripts/check-obsolete-constructs.py`
- Purpose: Token-level scan of headers for obsolete BSD typedef usage, with file-specific policy exceptions.
- Important symbols/config: `OBSOLETE_TYPE_RE_`; checker classes (`ObsoleteNotAllowed`, `ObsoletePrivateDefinitionsAllowed`, `ObsoletePublicDefinitionsAllowed`); `glibcpp.tokenize_c`.
- Dependencies: Python 3, local module `glibcpp`.
- Integration role: API hygiene guard for installed headers.
- Risks: Token-context edge cases; policy exceptions are path-sensitive and can miss renamed/relocated headers.
- Study notes: If adding headers under `rpc*`/`bits`/`sys/types.h`, verify intended policy mapping.

### FILE: `sources/base-system/glibc/scripts/check-textrel.awk`
- Purpose: Detects text relocations from `readelf -d` output.
- Important symbols/config: checks `(TEXTREL)` and `FLAGS ... TEXTREL`; sanity header `Tag Type`.
- Dependencies: AWK + `readelf`.
- Integration role: Security/performance ELF quality gate.
- Risks: Output format assumptions; partial files trigger exit 2.
- Study notes: Any TEXTREL should be treated as blocker unless architecture-specific justification exists.

### FILE: `sources/base-system/glibc/scripts/check-wrapper-headers.py`
- Purpose: Ensures non-sysdeps headers have corresponding `include/` wrapper headers.
- Important symbols/config: `SINGLE_TARGET_SUBDIRS = {hurd,mach}`, top-level checks, `--generated` bypass, `check_sysdeps_bits`.
- Dependencies: Python 3, file accessibility in source tree layout.
- Integration role: Enforces header layering and install-path consistency.
- Risks: Path/root semantics strict (`--root` and `--subdir` consistency); can fail on unconventional invocation cwd/layout.
- Study notes: Useful when adding new headers in subdirs; wrapper creation should be part of same change.

### FILE: `sources/base-system/glibc/scripts/check-wx-segment.py`
- Purpose: Parses `readelf -Wl` output to flag writable+executable LOAD segments.
- Important symbols/config: `RE_LOAD` regex, `--xfail` (`*` or basename list), warnings for expected failures.
- Dependencies: Python 3, `readelf -Wl` line format.
- Integration role: Hardening check complementary to execstack/textrel.
- Risks: Regex tied to exact spacing/columns; parser bug likely in `parse_args(sys.argv)` (should usually pass `sys.argv[1:]` or default), which can break CLI behavior.
- Study notes: Confirm invocation path in build system masks/avoids argument parsing issue.

### FILE: `sources/base-system/glibc/scripts/config-uname.sh`
- Purpose: Generates fallback `uname` constants for systems lacking real `uname` syscall.
- Important symbols/config: derives `UNAME_SYSNAME/RELEASE/VERSION/MACHINE` from config args plus `/vmunix`/`/dynix` string scraping.
- Dependencies: shell, `strings`, `grep`, `sed`.
- Integration role: Legacy compatibility shim for generic uname implementation.
- Risks: Heuristic and low-fidelity by design; output may be stale/inexact.
- Study notes: Low criticality; correctness is “best effort” per header comment.

### FILE: `sources/base-system/glibc/scripts/config.guess`
- Purpose: Canonical host triplet detector for huge range of systems.
- Important symbols/config: timestamp `2022-05-25`; uname-driven and compile-probe fallbacks; libc detection (`glibc`, `musl`, etc.).
- Dependencies: Bourne shell, common Unix tools, optional C compiler for deeper detection.
- Integration role: Fundamental autotools host identification in configure flows.
- Risks: Very large legacy branching, hard to modify safely; stale timestamp may miss new platforms until upstream sync.
- Study notes: Prefer upstream sync over local edits; test with `config.sub` as pair.

### FILE: `sources/base-system/glibc/scripts/config.sub`
- Purpose: Validates and canonicalizes input config tuples/aliases to canonical CPU-VENDOR-(KERNEL-)OS form.
- Important symbols/config: timestamp `2022-01-03`; massive alias maps for CPU/vendor/OS normalization and compatibility checks.
- Dependencies: Bourne shell + basic text tools.
- Integration role: Companion to `config.guess`, central to consistent target naming.
- Risks: Rule order sensitivity; alias additions can produce regressions in unexpected legacy inputs.
- Study notes: Keep in sync with upstream GNU config to reduce maintenance burden.

### FILE: `sources/base-system/glibc/scripts/cpp`
- Purpose: Thin wrapper used by `rpcgen` to run preprocessor from `CPP` env var.
- Important symbols/config: `exec ${CPP} "$@"`.
- Dependencies: `CPP` must be set to valid command.
- Integration role: Build indirection for sunrpc generation.
- Risks: Unset/invalid `CPP` fails immediately; no fallback.
- Study notes: Minimal script; issues usually originate from environment setup.

### FILE: `sources/base-system/glibc/scripts/cross-test-ssh.sh`
- Purpose: Executes glibc tests remotely over SSH with robust argument quoting and optional env injection.
- Important symbols/config: `--ssh`, `--timeoutfactor`, `--glibctunables`, `--allow-time-setting`; `bourne_quote`; flock serialization vars (`FLOCK_PATH`, `FLOCK_TIMEOUT`, `FLOCK_FD`).
- Dependencies: Bash, SSH, shared filesystem between build/target, optional `flock`.
- Integration role: Cross-testing wrapper for `make test-wrapper=...`.
- Risks: Assumes remote `/bin/sh`; shared-path requirement is strict; time-setting path depends on lock availability/permissions.
- Study notes: Critical script for remote reproducibility; quoting design is a key correctness feature.

### FILE: `sources/base-system/glibc/scripts/documented.sh`
- Purpose: Generates HTML report of exported-but-undocumented glibc functions by diffing manual symbols vs shared-library symbol table.
- Important symbols/config: parses texi `@deftype...`; builds `DOCUMENTED` and `AVAILABLE`; emits HTML table.
- Dependencies: shell, `grep`, `sed`, `sort`, `nm`, `diff`, `expand`, `cut`, `date`.
- Integration role: Documentation coverage tooling (historical linuxthreads-era assumptions included).
- Risks: Legacy paths (`../linuxthreads`, `libpthread.so` under old layout) may be outdated in modern trees; many hardcoded exclusions.
- Study notes: Treat as heuristic reporting tool; likely needs modernization before strict automation use.

