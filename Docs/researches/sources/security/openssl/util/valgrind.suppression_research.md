# Research: sources/security/openssl/util/valgrind.suppression

Source group: `group-027227-64851c131070`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/util/other.syms`
- **Purpose:** Supplemental symbol inventory for documented APIs/items that are not tracked in `lib*.num` export-number files (macros, typedefs, env knobs, assembler hooks, inline helpers, etc.).
- **Important symbols/config:** Category-tagged entries like `environment`, `assembler`, `datatype`, `define`, `generic`, `inline`, `external`; includes many API families (`BIO_*`, `EVP_*`, `SSL_*`, `OSSL_*`) and deprecation annotations (`deprecated 1.1.0`, `3.0.0`, etc.).
- **Dependencies:** Tied to OpenSSL headers/docs and the symbol-management process; not a linker map itself.
- **Integration role:** Acts as a documentation/coverage backfill so non-`.num` public surface is still tracked centrally.
- **Risks:** Drift/staleness is likely in such a manual list; duplicates exist (`UI_string_types`, `SSL_WRITE_FLAG_CONCLUDE`, `OSSL_PARAM_TYPE`), which can confuse downstream tooling if parsed mechanically.
- **Study notes:** Treat as metadata, not authoritative ABI export truth. Cross-check against headers and `.num` files for real compatibility decisions.

### `sources/security/openssl/util/providers.num`
- **Purpose:** Provider-side `.num` map for exported/provider entry symbols.
- **Important symbols/config:** `OSSL_provider_init 1 * EXIST::FUNCTION:` is the canonical provider init export.
- **Dependencies:** OpenSSL symbol-numbering/versioning conventions.
- **Integration role:** Minimal ABI contract for provider module loading.
- **Risks:** Extremely narrow file; adding provider-visible symbols requires careful coordinated updates elsewhere.
- **Study notes:** Good anchor for understanding provider load handshake; most provider API surface is via dispatch tables, not many direct exports.

### `sources/security/openssl/util/reformat-patches.sh`
- **Purpose:** Rebase/apply patch series across pre/post-clang-format tag boundaries and re-emit reformatted patches.
- **Important symbols/config:** Env-configurable knobs (`TAG_PRE_FMT`, `TAG_POST_FMT`, `CLANG_FMT_CMD`, `FMT_EXTENSIONS`, `EXCLUDE_FILES`, branch names, cleanup/rebase/reset flags). Uses temporary worktree and three working branches.
- **Dependencies:** `git`, `clang-format` (default `clang-format-21`), `realpath`, writable local FS; requires expected tags/branch naming (`master` or `openssl-X.Y`).
- **Integration role:** Migration utility to keep patch stacks maintainable after mass style reformat commits.
- **Risks:** Branch rewriting/reset behavior can be destructive if misused; strong assumptions about tag naming and remote tracking; failure mid-run can leave temp branches/worktrees.
- **Study notes:** Read `-h`/env section first; safest workflow is disposable clone + `-D` for debugging failed runs.

### `sources/security/openssl/util/shlib_wrap.sh.in`
- **Purpose:** Generated shell wrapper to run binaries against build-tree shared libraries instead of installed system libs.
- **Important symbols/config:** `OPENSSL_REGRESSION` chaining, platform-specific loader vars (`LD_LIBRARY_PATH*`, `LD_PRELOAD*`, `DYLD_*`, `_RLD_*`, `LIBPATH`, etc.), template-substituted library names via `platform->sharedlib(...)`.
- **Dependencies:** Build-time Perl templating (`configdata`, `platform`), runtime OS loader behavior.
- **Integration role:** Critical test/runtime isolation tool across many Unix-like targets and some legacy platforms.
- **Risks:** Loader-env manipulation is fragile and security-sensitive; platform branches are complex and easy to regress; behavior differs when `-rpath` is present.
- **Study notes:** Understand this together with `util/wrap.pl.in`; this script is where most cross-platform loader quirks are handled.

### `sources/security/openssl/util/su-filter.pl`
- **Purpose:** Perl formatter/filter for `struct`/`union` initializers, including nested data layout and line wrapping.
- **Important symbols/config:** Stateful parser (`$in_su`, `$incomm`, `$inquote`, `$inbrace`, `$preproc`), recursive `structureData`, pretty-printer `displayData`, final whitespace cleanup in `do_output`.
- **Dependencies:** Perl only; regex/token-based parsing of C-like source text.
- **Integration role:** Style/normalization helper for source transformations involving complex initializer blocks.
- **Risks:** Non-AST parser can mis-handle unusual C constructs/macros/comments; correctness depends on input regularity.
- **Study notes:** Best seen as heuristic formatter; validate output with compiler/tests after use.

### `sources/security/openssl/util/update_abi_check.sh`
- **Purpose:** Regenerates ABI XML snapshots for CI/workflow checks.
- **Important symbols/config:** Two commands: `abidw --out-file ./.github/workflows/libcrypto-abi.xml libcrypto.so` and same for `libssl.so`.
- **Dependencies:** `abidw` (libabigail) and built `libcrypto.so`/`libssl.so` in current context.
- **Integration role:** Refreshes ABI baselines consumed by GitHub workflows.
- **Risks:** Easy to run in wrong directory/build config; can update baselines without review of ABI impact.
- **Study notes:** Pair with ABI-diff tooling/review, not just blind regeneration.

### `sources/security/openssl/util/valgrind.suppression`
- **Purpose:** Valgrind suppression rules for known/acceptable leaks and false positives in OpenSSL and platform internals.
- **Important symbols/config:** Suppressions for reachable globals in shared/static builds, glibc loader paths, asm-related conditional/value noise, provider activation allocations.
- **Dependencies:** Valgrind Memcheck; symbol/function names in current binaries/libc.
- **Integration role:** Keeps CI/test valgrind runs actionable by filtering expected noise.
- **Risks:** Over-broad suppressions can hide real regressions; libc/compiler/version drift may invalidate or overmatch entries.
- **Study notes:** Revisit periodically when toolchains or allocator behavior changes.

### `sources/security/openssl/util/withlibctx.pl`
- **Purpose:** Bulk source rewrite helper converting `_with_libctx(...)` call patterns to `_ex(...)`, with multiline argument reflow.
- **Important symbols/config:** Recursive directory walk, temp-file rewrite, parser helpers `extracttoclose`, `formatparams` (80-col wrapping), blanket string substitution for other occurrences.
- **Dependencies:** Perl, `File::Temp`.
- **Integration role:** API migration automation during libctx-related refactors.
- **Risks:** Text-based parsing can break on edge syntax; broad substitution may touch non-call contexts; potential glob typo (`*dir/*.pod.in`) suggests limited `.pod.in` coverage.
- **Study notes:** Run on clean branch and inspect diffs carefully; compile/test afterward.

### `sources/security/openssl/util/wrap.pl.in`
- **Purpose:** Generated Perl command wrapper for test execution with controlled OpenSSL runtime environment and robust exit-code propagation.
- **Important symbols/config:** Sets `OPENSSL_RUNNING_UNIT_TESTS`, default `OPENSSL_MODULES`, `OPENSSL_CONF`, optional `-fips`/`-jitter` configs; uses `util/shlib_wrap.sh` when available; has Windows quoting helpers and VMS-specific status mapping.
- **Dependencies:** Perl, generated `configdata`, `OpenSSL::Util`, platform/runtime shell semantics.
- **Integration role:** Central launcher used by tests/tools so they run against just-built providers/config safely across platforms.
- **Risks:** Cross-platform quoting/exec semantics are subtle; env precedence rules can surprise custom test setups.
- **Study notes:** This is the main orchestration layer; `shlib_wrap.sh` is the loader-path backend on Unix-like systems.

### `sources/security/openssl/util/write-man-symlinks`
- **Purpose:** Install/uninstall manpage alias symlinks from POD `=head1 NAME` metadata.
- **Important symbols/config:** CLI: `install|uninstall src-dir build-dir man-page-name target-dir`; resolves pod from source or build dir; `extract_pod_info()` drives alias list.
- **Dependencies:** Perl 5.10+, `OpenSSL::Util::Pod`.
- **Integration role:** Ensures manpage alternative command names resolve to the same page during install packaging.
- **Risks:** Symlink behavior/platform portability issues; no collision/permission handling beyond default syscall failure modes.
- **Study notes:** Useful packaging utility; alias correctness depends on pod name metadata quality.

