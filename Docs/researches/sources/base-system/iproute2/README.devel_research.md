# Research: sources/base-system/iproute2/README.devel

Source group: `group-003309-e727bf9a497e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iproute2/.clang-format`
- **Purpose**: Canonical C/C++ formatting policy for iproute2 contributors/tools (`clang-format >= 4` target).
- **Important symbols/config**:
  - Linux-style indentation: `UseTab: Always`, `IndentWidth: 8`, `TabWidth: 8`.
  - Line/brace policy: `ColumnLimit: 80`, `BreakBeforeBraces: Custom`, function/namespace brace wrapping enabled.
  - Include behavior: `SortIncludes: false`, single include category.
  - Explicit `ForEachMacros` list keeps custom loop macros formatted correctly.
  - Compatibility comments mark options unavailable in older clang-format versions.
- **Dependencies**: `clang-format`; behavior varies by tool version.
- **Integration role**: Keeps style consistent across `ip`, `tc`, `bridge`, and libs; aligns with kernel-adjacent coding style.
- **Risks**:
  - Running newer/older clang-format may ignore commented “unknown” options or format differently.
  - `SortIncludes: false` means include ordering errors are not auto-corrected.
- **Study notes**: If formatting churn appears in patches, verify formatter version first.

### `sources/base-system/iproute2/.editorconfig`
- **Purpose**: Editor-agnostic whitespace/line-ending defaults.
- **Important symbols/config**:
  - Global: UTF-8, LF, tabs with width 8, trim trailing whitespace, final newline.
  - `max_line_length = 100` generally, `75` for commit messages/patches.
  - JSON override uses spaces, width 4.
- **Dependencies**: Any EditorConfig-aware editor/IDE.
- **Integration role**: Prevents accidental style drift before formatter/build steps.
- **Risks**: Potential mismatch with `.clang-format` (`80` column) can cause wrap differences.
- **Study notes**: For C code, follow formatter truth; use EditorConfig mainly for base whitespace discipline.

### `sources/base-system/iproute2/.git`
- **Purpose**: Git indirection file pointing to actual metadata dir.
- **Important symbols/config**: `gitdir: ../../../.git/modules/sources/base-system/iproute2`.
- **Dependencies**: Parent repository submodule/worktree layout.
- **Integration role**: Confirms iproute2 is managed as a nested git module in a larger repo.
- **Risks**: Moving directories manually can break this relative path.
- **Study notes**: Treat this directory as submodule-style managed content.

### `sources/base-system/iproute2/.gitignore`
- **Purpose**: Excludes local build/test/debug artifacts from version control.
- **Important symbols/config**:
  - Build outputs: `*.o`, `*.a`, `*.so`, `config.*`, `static-syms.h`.
  - Tooling artifacts: cscope/tags, gdb files, patch/quilt temp files.
  - Test outputs in `testsuite/*`.
  - Explicit exceptions keep `.gitignore` and `.mailmap` tracked.
- **Dependencies**: Git ignore engine; project build/test workflows.
- **Integration role**: Keeps generated noise out of commits across subdirs.
- **Risks**: Broad globs could hide accidentally generated-but-important files.
- **Study notes**: If a file seems “missing” from `git status`, check ignore rules first.

### `sources/base-system/iproute2/.mailmap`
- **Purpose**: Normalizes author identity for logs/shortlog/statistics.
- **Important symbols/config**: Maps multiple old/wrong addresses to canonical maintainer emails.
- **Dependencies**: Git tools (`git shortlog`, `git blame --mailmap`).
- **Integration role**: Improves contribution attribution quality in project history.
- **Risks**: Incomplete mappings can still fragment contributor stats.
- **Study notes**: Metadata-only; no build/runtime impact.

### `sources/base-system/iproute2/COPYING`
- **Purpose**: Full GNU GPL v2 license text.
- **Important symbols/config**: Redistribution/modification conditions, source-offer requirements, no-warranty clauses.
- **Dependencies**: Legal/distribution compliance process.
- **Integration role**: Governs licensing of iproute2 codebase and derivative distribution duties.
- **Risks**: Packaging/distribution noncompliance if obligations (source, notices) are missed.
- **Study notes**: For downstream integration, review GPLv2 obligations early.

### `sources/base-system/iproute2/CREDITS`
- **Purpose**: Human-readable contributor history and major role attribution.
- **Important symbols/config**: Structured records (`N/E/W/D`) for easy script parsing.
- **Dependencies**: None at build time.
- **Integration role**: Historical context for ownership and subsystem origins.
- **Risks**: Explicitly “partial”; not authoritative for current maintainership.
- **Study notes**: Use with `MAINTAINERS`, not instead of it.

### `sources/base-system/iproute2/MAINTAINERS`
- **Purpose**: Current review/ownership map by subsystem plus primary trees/mailing list.
- **Important symbols/config**:
  - Main and next trees (`iproute2.git`, `iproute2-next.git`).
  - `M/L/F/K` fields define maintainers, lists, file globs, keywords.
  - Subsystem ownership for `bridge`, `tc`, `rdma`, `devlink`, `dpll`, etc.
- **Dependencies**: Patch submission workflow on `netdev@vger.kernel.org`.
- **Integration role**: Routing map for patch review, escalation, and code-area responsibility.
- **Risks**: Stale maintainer entries can delay review or misroute patches.
- **Study notes**: First file to consult before touching subsystem-specific code.

### `sources/base-system/iproute2/Makefile`
- **Purpose**: Top-level build/install/test orchestration.
- **Important symbols/config**:
  - Includes generated `config.mk`.
  - Core paths: `PREFIX`, `SBINDIR`, `CONF_*`, `BASH_COMPDIR`, `HDRDIR`.
  - Feature flags via `DEFINES` (`HAVE_*`, config dirs, color mode).
  - `SUBDIRS` conditional on `HAVE_MNL` (enables extra tools like `tipc`, `devlink`, `rdma`, `dpll`).
  - Targets: `all`, `install`, `clean`, `clobber`, `check`, `version`, `cscope`.
- **Dependencies**: `gcc`, `make`, `configure` output, optional man/test tooling.
- **Integration role**: Central entry point tying subcomponent builds to feature detection.
- **Risks**:
  - `version` target depends on git metadata (`git describe`).
  - Missing optional libs alter built binary set silently via `config.mk`.
  - Hardcoded `CC := gcc` can override environment expectations.
- **Study notes**: Read with `configure` to understand why specific subdirs/features appear or disappear.

### `sources/base-system/iproute2/README`
- **Purpose**: User-facing project overview, compatibility and build prerequisites.
- **Important symbols/config**:
  - Kernel/iproute2 compatibility model and limitations with old/new kernel pairings.
  - Build notes: Berkeley DB for `arpd`, generated `config.mk`, bundled `include/uapi`.
- **Dependencies**: External libs/features described at high level.
- **Integration role**: Baseline operational context for users/packagers.
- **Risks**: Links and guidance may lag current tooling details.
- **Study notes**: Good orientation; detailed truth lives in `configure` + `Makefile`.

### `sources/base-system/iproute2/README.devel`
- **Purpose**: Developer workflow and submission expectations.
- **Important symbols/config**:
  - Patches go to `netdev@vger.kernel.org`.
  - Kernel-like patch process; subject prefix guidance (`iproute2` vs `iproute2-next`).
  - Explains stable vs next tree alignment with kernel `net`/`net-next`.
- **Dependencies**: Linux networking mailing-list process.
- **Integration role**: Defines contribution protocol and branch targeting.
- **Risks**: Wrong prefix/tree selection can delay or misplace patches.
- **Study notes**: Pair with `MAINTAINERS` for correct recipient/scope routing.

### `sources/base-system/iproute2/SECURITY.md`
- **Purpose**: Security reporting policy.
- **Important symbols/config**:
  - Most issues should follow Linux kernel security process.
  - Non-kernel issues go to `netdev@vger.kernel.org` with repro script.
  - No formal iproute2 LTS; distro versions recommended for support.
- **Dependencies**: Kernel security process documentation and mailing lists.
- **Integration role**: Triage boundary between user-space utility issues and kernel vulnerabilities.
- **Risks**: Misclassification can leak sensitive reports to public channels.
- **Study notes**: For suspected vuln, decide early: kernel path vs iproute2 bug path.

### `sources/base-system/iproute2/configure`
- **Purpose**: Handwritten feature-probing script that generates `config.mk`.
- **Important symbols/config**:
  - Parses options: `--color`, `--include_dir`, `--libdir`, `--libbpf_dir`, `--libbpf_force`, `--prefix`.
  - Toolchain setup: `PKG_CONFIG`, `AR`, `CC`, `YACC`.
  - Capability probes: xtables/ipset, `setns`, `name_to_handle_at`, `libselinux`, `libtirpc`, `libbpf`, `libelf`, `libmnl`, Berkeley DB, `strlcpy`, `libcap`.
  - Emits `CFLAGS`/`LDLIBS` and feature macros (`HAVE_*`, `TC_CONFIG_*`, color constants).
  - Adds quiet/verbose build macros and compile rule footer to `config.mk`.
- **Dependencies**: Compiler, `pkg-config`, headers/libs for optional components, `mktemp`, `uname`, `sed`.
- **Integration role**: Primary configuration gate controlling which binaries/features are compiled and linked.
- **Risks**:
  - Probe-based detection can fail in cross-compile or nonstandard sysroots.
  - `LIBBPF_FORCE=on` intentionally hard-fails when libbpf is unusable.
  - Architecture-specific libbpf libdir logic (`lib64` vs `lib`) may miss uncommon layouts.
- **Study notes**:
  - Debug missing features by inspecting generated `config.mk` first.
  - Many runtime capabilities are compile-time optional; this script is the source of truth.

