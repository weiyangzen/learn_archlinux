# Research: sources/virtualization-containers/qemu/tests/tcg/Makefile.target

Source group: `group-036907-2177d1d650f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/tcg/Makefile.target`

**Purpose**
- Top-level build/run orchestration for QEMU TCG tests across `linux-user` and `softmmu` targets.
- Handles cross-toolchain variability, target-specific test inclusion, timeout control, plugin test matrix, filtering, and helper targets (`run`, `help`, `clean`, `distclean`).

**Important symbols / configuration**
- Expected env/config inputs: `CC`, `EXTRA_CFLAGS`, `BUILD_STATIC`, `TARGET`, `TARGET_NAME`, `QEMU`, `QEMU_OPTS`, `CONFIG_PLUGIN`, `PYTHON`.
- Included config fragments: `../config-host.mak`, `config-target.mak`, target make fragments under `tests/tcg/...`.
- Core lists: `TESTS`, `EXTRA_TESTS`, `RUN_TESTS`, `EXTRA_RUNS`, `EXTRA_RUNS_WITH_PLUGIN`, `MULTIARCH_TESTS`.
- Execution control:
- `TIMEOUT=120` (with note about slow TCI/TCG-debug paths).
- `TCG_TEST_FILTER` filters runnable targets by substring.
- Build flags:
- User-mode default: `-Wall -Werror -O0 -g -fno-strict-aliasing`; optional `-static`.
- SoftMMU extras: `-ffreestanding -fno-stack-protector`.
- Plugin plumbing:
- Auto-discovers plugin `.c` files into `lib*.so`, excluding `libpatch.so` globally and `libsyscall.so` for softmmu.
- Generates rotated test-plugin pairings for `MULTIARCH_TESTS`, plus explicit combos via `EXTRA_RUNS_WITH_PLUGIN`.
- Special plugin arg hook: `run-plugin-%-with-libmem.so: PLUGIN_ARGS=,inline=true`.

**Dependencies**
- GNU Make functions/macros (`eval`, `foreach`, `patsubst`, etc.).
- External tools: `timeout`, `diff`, `head`, `seq`, `gdb`, shell, compiler, linker.
- Python required for `mod_plus_one` macro used in plugin rotation.
- QEMU test artifacts and per-arch Makefile fragments in `tests/tcg/*`.

**Integration role**
- Acts as the central contract between per-architecture test definitions and the `make check-tcg` workflow.
- Normalizes run semantics for user-mode vs system-mode tests, including output capture differences (`.out` files and chardev routing in softmmu).
- Provides scalable plugin coverage without full combinatorial explosion.

**Risks / edge cases**
- Static linking default (`-static`) can fail on hosts/cross toolchains lacking static libs.
- Plugin auto-rotation depends on both `MULTIARCH_TESTS` and non-empty `PLUGINS`; sparse sets may reduce coverage unintentionally.
- Python/`seq`/`timeout` availability is assumed.
- Conditional diff logic can mark checks as skipped when reference outputs are absent, potentially hiding regressions if refs are expected but missing.
- Complex `eval`-generated rules are harder to debug and maintain.

**Study notes**
- Key branching is `TARGET` suffix: `%-softmmu` vs non-softmmu; read these paths separately.
- Understand three run layers: basic `run-%`, plugin `run-plugin-%`, filtered aggregate `run`.
- Per-target behavior mostly lives in included `Makefile.target` / `Makefile.softmmu-target`; this file is orchestration glue.

---

### `sources/virtualization-containers/qemu/tests/tcg/README`

**Purpose**
- Brief orientation for the `tests/tcg` tree: what tests are (guest binaries for TCG regression) and where shared vs arch-specific/system/gdb assets live.

**Important symbols / configuration**
- Directory conventions called out:
- `multiarch/` for shared tests.
- architecture-specific directories for target-local tests.
- `system/` subdirectories for system-mode tests.
- `gdbstb/` subdirectories for gdbstub-related scripts.
- Points developers to `make check-tcg` docs in the developer guide.

**Dependencies**
- Implicitly depends on developer documentation outside this file for execution details.
- Depends on repository directory structure matching the described layout.

**Integration role**
- Entry-point documentation for contributors navigating TCG test sources before using `Makefile.target`-driven workflows.

**Risks / edge cases**
- Very minimal; lacks operational details (tooling prerequisites, common failure modes, plugin notes).
- Mentions `gdbstb`; wording near `gdbstub` may be easy to misread and worth confirming against actual directory names.

**Study notes**
- Use this as a map, not as build/run reference; pair immediately with `Makefile.target` and the developer guide section for `make check-tcg`.

