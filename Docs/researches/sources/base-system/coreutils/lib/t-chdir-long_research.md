# Research: sources/base-system/coreutils/lib/t-chdir-long

Source group: `group-001149-947eff61a857`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/lib/local.mk`

**Purpose**
- Hooks the `lib/` subdir into coreutils’ build/distribution flow by importing shared gnulib make logic and defining a `dist-hook`.

**Important symbols / configuration**
- `include lib/gnulib.mk`: pulls in gnulib-provided build rules/variables for this library area.
- `dist-hook: $(noinst_LIBRARIES)`: ensures `make distdir` depends on non-installed libraries being present.
- `.PHONY: dist-hook`: forces hook execution semantics regardless of file presence.

**Dependencies**
- Requires `lib/gnulib.mk` to exist and define expected targets/vars.
- Uses automake-style variable `$(noinst_LIBRARIES)` populated elsewhere.

**Integration role**
- Prevents packaging-time failures when `make distdir` is run before a full `make all`, by explicitly tying distribution hook to local static/non-installed libs.

**Risks**
- If `noinst_LIBRARIES` is incomplete/misconfigured, `distdir` may still miss artifacts.
- Implicit coupling to gnulib make conventions; refactors in gnulib include path/variables can break this silently.

**Study notes**
- Check where `noinst_LIBRARIES` is defined in this repo to confirm actual prerequisite set.
- Compare with top-level `dist-hook` usage to understand overall dist packaging order.

---

### `sources/base-system/coreutils/lib/t-chdir-long`

**Purpose**
- Standalone shell test driver that compiles and exercises `chdir-long.c` test main (`-DTEST_CHDIR`) against very long path names and verifies output path correctness.

**Important symbols / configuration**
- Build command: `gcc -DTEST_CHDIR -g -O -W -Wall chdir-long.c libcoreutils.a` (outputs default `a.out`).
- `mkdir_len()` function: constructs nested directories so resulting path reaches requested length.
- `size_list`: generated around powers of two (`2^7`..`2^17`, each with `n-1`, `n`, `n+1`) plus `99999` and `11`.
- Test roots iterated: `.`, `/t`, `/tmp`, `/var/tmp` (if existing).
- Verification: compare expected path (`in`) vs program output (`out`) via `diff -u`.
- Cleanup: `rm -rf $TMPDIR/zz*`; final `rm -f a.out`.
- Contains FIXME notes: missing traps; clobbers `a.out`.

**Dependencies**
- Runtime tools: `sh`, `gcc`, `perl`, `expr`, `find`, `tail`, `tr`, `sed`, `diff`, `rm`, `pwd`.
- Links against local `libcoreutils.a`.
- Optional debug tooling scaffolded but commented: `valgrind`, `strace`.

**Integration role**
- Acts as an ad hoc/manual stress test for long-`chdir` behavior in `lib/` rather than a polished harness integrated into standard test automation.

**Risks**
- Unsafe temp handling (`$TMPDIR/zz*` wildcard delete) and no trap-based cleanup on interruption.
- Uses unquoted shell expansions (`cd $root`, `test -d $t`), fragile with spaces/special chars.
- Assumes requested length exceeds base temp path length.
- Hardcoded `a.out` may overwrite unrelated binaries.
- Potentially heavy/slow path creation for large sizes; may hit filesystem/path limits differently per platform.

**Study notes**
- Confirm whether a newer Automake test exists that supersedes this script.
- Review `chdir-long.c` `TEST_CHDIR` main behavior to interpret expected stdin/stdout contract.
- If modernizing, prioritize `mktemp -d`, strict quoting, trap cleanup, and explicit output binary name.

