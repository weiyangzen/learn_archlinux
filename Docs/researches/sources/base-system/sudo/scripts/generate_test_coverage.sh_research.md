# Research: sources/base-system/sudo/scripts/generate_test_coverage.sh

Source group: `group-008394-c73dc3a3461a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/scripts/build_pkgs`
- **Purpose:** Orchestrates multi-platform sudo package builds/tests across SSH hosts, including VM/PDU power control, artifact collection, log scanning, and final status summary.
- **Key symbols/config:** CLI flags (`--config`, `--revision`, `--ignore-cache`, `--cleanup`, `--check-logs`), YAML config keys (`home`, `platforms`, `max_jobs`, `build_script`, `test_script`, per-platform `ssh_host`, `vm_host`, `vmid`, `pdu_server`, `pdu_oid`, `proxy_cmd`, `schroot`, `crossbuild`, `omit_artifacts`).
- **Dependencies:** Perl modules (`IPC::Run`, `IO::Socket::IP`, `Parse::CPAN::Meta`, `POSIX`, `Fcntl`), external tools (`ssh/scp/ssh-agent`, `git`/`hg`, `tar/pax`, `snmpget/snmpset`, optional `caffeinate`).
- **Integration role:** Central release-build driver; invokes default/custom `build.sh` and `test.sh`, copies tarball/cache/scripts to remote hosts, runs `scripts/mkpkg`, pulls artifacts, and applies host-level concurrency throttling.
- **Risks:** Heavy shell command construction with interpolated values; remote destructive cleanup (`rm -rf sudo_build.*`); permissive SSH options (`StrictHostKeyChecking=no`); broad signal/process-group kills; SNMP v1 with public/private communities; complex async state (`SIGCHLD` reaper + queues) is brittle.
- **Study notes:** Read `run_job`, `reaper`, and `END` block together to understand lifecycle; pay attention to queue decrement logic only on signal-driven reaper path; `grep_log` has curated warning suppressions that affect build health reporting.

## `sources/base-system/sudo/scripts/check_man.in`
- **Purpose:** Lints mdoc manpages for typographic/style issues and formatter warnings.
- **Key symbols/config:** Substituted vars (`@MANDOCPROG@`, `@GROFFPROG@`, `@MANTYPE@`, `@EGREP@`); checks for range dashes, double hyphens, unescaped hyphens, trailing whitespace, empty table-cell edge case.
- **Dependencies:** `mktemp`, `egrep`, optional `mandoc -Tlint`, optional `groff -mandoc ... -ww -z`.
- **Integration role:** QA gate for documentation quality in build/release workflows.
- **Risks:** Regex-based checks can produce false positives; behavior depends on tool substitution values; only supports `mdoc`.
- **Study notes:** Output is accumulated in temp files then emitted once; return code increments per issue class and from groff exit status.

## `sources/base-system/sudo/scripts/config.guess`
- **Purpose:** GNU canonical host-triplet detector (`CPU-VENDOR-OS` or `CPU-VENDOR-KERNEL-OS`) from runtime environment.
- **Key symbols/config:** `timestamp='2023-08-22'`, `set_cc_for_build`, `GUESS`, `UNAME_*`, extensive `case` mappings and compiler-assisted probes.
- **Dependencies:** POSIX shell + many system tools (`uname`, `sed`, `awk`, optional compiler, platform utilities).
- **Integration role:** Autoconf bootstrap input used to detect/build for the current host when `--host/--build` not explicitly set.
- **Risks:** Very large legacy rule base; portability hacks are intentional but hard to modify safely; compiler probing creates temp files and can fail on restricted systems.
- **Study notes:** Treat as upstream-generated infrastructure; local edits are high-risk and should usually be replaced by upstream refresh.

## `sources/base-system/sudo/scripts/config.sub`
- **Purpose:** GNU config canonicalizer/validator for user-supplied config aliases/triples.
- **Key symbols/config:** `timestamp='2023-09-19'`; parsing into `cpu/vendor/kernel/os/obj`; normalization tables; strict validation/error paths.
- **Dependencies:** POSIX shell, `sed`, standard text utilities.
- **Integration role:** Pairs with `config.guess`; normalizes inputs for configure scripts and cross-build targeting.
- **Risks:** Dense compatibility matrix; subtle ordering dependencies in case arms; incorrect edits can reject valid targets or miscanonicalize triples.
- **Study notes:** Like `config.guess`, this is effectively vendored upstream logic and best maintained via upstream sync.

## `sources/base-system/sudo/scripts/generate_test_coverage.sh`
- **Purpose:** Example workflow to build sudo with gcov instrumentation and generate LCOV/HTML coverage report.
- **Key symbols/config:** Env overrides `CONFIGURE`, `LCOV`, `GENHTML`; compile flags `--coverage -fprofile-arcs -ftest-coverage -O0`, `LDFLAGS=-lgcov`.
- **Dependencies:** `configure`, `make`, test suite (`make check`), `lcov`, `genhtml`.
- **Integration role:** Developer utility for local coverage analysis from an out-of-tree build dir.
- **Risks:** Script does not fail on `make check` failures before running coverage tools; assumes tool availability/path correctness.
- **Study notes:** Intended as guidance, not hardened CI script; callers should enforce stricter failure handling if used in automation.

## `sources/base-system/sudo/scripts/install-sh`
- **Purpose:** Portable file/directory install helper (ownership/mode/backup/strip handling), similar to classic Autotools install scripts.
- **Key symbols/config:** Flags `-d -m -o/-O -g/-G -b -s -n`; root-sensitive behavior via `WHOAMI`; atomic-ish temp-copy-then-move pattern.
- **Dependencies:** Core Unix tools (`cp`, `mv`, `mkdir`, `chmod`, `chown`, `chgrp`, `strip`, `cmp`, `ln`).
- **Integration role:** Build/install fallback where platform `install` utility is inconsistent.
- **Risks:** Legacy shell style and command substitutions; ownership/mode changes depend on privilege detection; temp file path handling is old-school.
- **Study notes:** `-O/-G/-M` only apply changes when root; backups are hard links (`ln`) not copies.

## `sources/base-system/sudo/scripts/log2cl.pl`
- **Purpose:** Converts `git log` output into GNU ChangeLog-style text (or Markdown with `-m`).
- **Key symbols/config:** git format string (`%ad  %aN  <%aE>%n%h%n%B%n`), `--log-size` parsing, `print_entry_plain`, `print_entry_markdown`.
- **Dependencies:** Perl modules `Getopt::Std`, `Text::Wrap`; external `git`.
- **Integration role:** Used by tarball generation flow (`build_pkgs` calls `scripts/log2cl.pl`) to produce `ChangeLog`.
- **Risks:** Parsing relies on exact `git log --log-size` structure; markdown transformations are heuristic (email obfuscation/link rewrites).
- **Study notes:** Date+author grouping emulates Mercurial changelog style; `-R` allows alternate git dir.

## `sources/base-system/sudo/scripts/mkdep.pl`
- **Purpose:** Regenerates Makefile dependency sections from source/header includes and known object lists.
- **Key symbols/config:** Autogen separator `# Autogenerated dependencies, do not modify`; `fmt_depend`, `find_depends`, `find_header`; MANIFEST-driven source lookup; configure token expansion (`@...@` placeholders).
- **Dependencies:** Perl + `MANIFEST`; reads/writes `Makefile.in` files.
- **Integration role:** Maintains explicit `.o/.lo/.i/.plog` dependency rules for the build system.
- **Risks:** Recursive include scanning without cycle guard can recurse deeply; regex parsing of Makefiles is approximate; hard-coded placeholder expansions can drift from actual configure templates.
- **Study notes:** Understand dir var resolution (`srcdir`, `top_srcdir`, `builddir`) before modifying; this script mutates files in place via `.new` rename.

## `sources/base-system/sudo/scripts/mkinstalldirs`
- **Purpose:** Legacy helper to create directory hierarchies with optional mode setting.
- **Key symbols/config:** `-m` mode option; iterative path-component creation; global `errstatus`.
- **Dependencies:** POSIX shell, `mkdir`, `chmod`, `sed`.
- **Integration role:** Compatibility utility for install phases on systems lacking robust `mkdir -p` flows.
- **Risks:** Echoes commands (no quiet mode); older parsing idioms; no ownership/group support.
- **Study notes:** Processes each directory by splitting on `/` and creating components incrementally.

## `sources/base-system/sudo/scripts/mkpkg`
- **Purpose:** Main packaging driver: computes OS-specific configure/package policy and runs configure/make/package via `polypkg`.
- **Key symbols/config:** Options (`--arch`, `--build-only`, `--configure-only`, `--flavor`, `--osversion`, `--platform`, cross-build flags), `PPFLAGS`/`PPVARS`, large OS/version case tree (RHEL/SLES/Debian/Ubuntu/macOS/AIX/*BSD/Solaris/etc).
- **Dependencies:** `pp` probe script, `configure`, `make`, distro tools (`dpkg-query`, `dpkg-architecture`, `getconf`, `uname`, etc.), optional toolchain/SDK detection.
- **Integration role:** Core release packaging policy engine invoked by default build script in `build_pkgs`.
- **Risks:** Very branch-heavy and distro-version-sensitive; many external command assumptions; string-built option lists are fragile; behavior can silently vary by host environment.
- **Study notes:** Key outputs are computed `configure_opts`, optional `with_openssl/with_python`, and dependency overrides in `PPVARS`; cross-build path differs materially from native path.

## `sources/base-system/sudo/scripts/unanon`
- **Purpose:** Post-processes protoc-generated C headers/sources to replace anonymous unions with named member `u` and fix `offsetof` references.
- **Key symbols/config:** `unanon($hfile,$cfile)`, `%members` map, regex replacing `union { ... }` with `u`, C-side `offsetof(struct, field)` → `offsetof(struct, u.field)`.
- **Dependencies:** Perl only; expects protoc-style output structure.
- **Integration role:** Build compatibility shim for compilers/toolchains that dislike anonymous unions in generated code.
- **Risks:** Regex-based structural rewriting is brittle; assumes one anonymous union in scope and specific formatting; can mis-handle unusual generated layouts.
- **Study notes:** Safe use requires deterministic protoc output format; best validated with diffs and a compile pass after transformation.

