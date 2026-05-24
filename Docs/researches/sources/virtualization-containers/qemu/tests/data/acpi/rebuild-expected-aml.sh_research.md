# Research: sources/virtualization-containers/qemu/tests/data/acpi/rebuild-expected-aml.sh

Source group: `group-036802-7699d5bf9b20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/data/acpi/disassemble-aml.sh`

**Purpose**
- Batch-disassembles ACPI AML artifacts under `tests/data/acpi/*/*` into DSL/ASL text using `iasl`.
- Optional `-o <output-directory>` redirects generated `.dsl` outputs to a parallel tree.

**Important symbols / configuration**
- `outdir`: optional destination root from `getopts -o`.
- `machine`: each directory under `tests/data/acpi/*/*` treated as a test-machine bucket.
- `extra`: set to `-e <DSDT>` for `SSDT*` files so `iasl -d` can resolve external references.
- `prefix`: `-p <path>` workaround for `iasl` prefix-extension stripping when filenames contain `.`.
- Main command shape: `iasl ${extra} ${prefix} -d ${aml}`.

**Dependencies**
- External tool: `iasl` (ACPICA disassembler).
- Filesystem layout assumptions: ACPI binary blobs arranged in machine-specific directories; DSDT co-located with SSDT.

**Integration role**
- Developer/support script for ACPI test data inspection and review.
- Complements rebuild workflows by converting rebuilt AML binaries into readable source-like form for diff/review.

**Risks / edge cases**
- Uses unquoted glob loop (`for aml in $machine/*`): fragile with whitespace in paths.
- Pattern checks (`[[ "$aml" == $machine/*.dsl ]]`) depend on shell glob semantics; safe in bash but subtle.
- If `iasl` missing or malformed AML/DSDT pairing, failures occur mid-run.
- `mkdir -p ... || exit $?` aborts entire run on one directory creation failure.

**Study notes**
- Key behavior to remember: SSDT disassembly often needs paired DSDT via `-e`.
- The `-p ... .dsl` suffix hack is intentional and important for dotted filenames.


## `sources/virtualization-containers/qemu/tests/data/acpi/rebuild-expected-aml.sh`

**Purpose**
- Rebuilds expected ACPI AML test outputs for `bios-tables-test` across supported QEMU system targets.

**Important symbols / configuration**
- `qemu_arches="x86_64 aarch64 riscv64 loongarch64"`: allowed rebuild architectures.
- Requires build-tree context and files:
  - `tests/qtest/bios-tables-test`
  - `config-host.mak`
- Discovers enabled binaries by checking `TARGET_DIRS` in `config-host.mak`, then builds `qemu_bins`.
- Per-binary invocation:
  - `TEST_ACPI_REBUILD_AML=y`
  - `QTEST_QEMU_BINARY=$qemu`
  - runs `tests/qtest/bios-tables-test`
- Extracts `SRC_PATH` via `eval \`grep SRC_PATH= config-host.mak\``.
- Rewrites `tests/qtest/bios-tables-test-allowed-diff.h` to only its header comment, effectively clearing allowed AML diffs.

**Dependencies**
- Built QEMU system emulators for supported targets.
- `bios-tables-test` binary and test infrastructure.
- Standard shell tools: `grep`, `eval`, redirection.
- Source/build directory linkage via `SRC_PATH`.

**Integration role**
- Maintainer workflow script to refresh committed “expected AML” fixtures after intentional firmware/ACPI changes.
- Enforces process signaling by warning when allowed-diff list was previously empty.

**Risks / edge cases**
- `eval` on `config-host.mak` content is powerful and potentially unsafe if file contents are unexpected.
- Multiple `grep TARGET_DIRS= config-host.mak` calls are redundant and could be brittle with unusual formatting.
- Script assumes fixed supported arch list; configured targets outside list are ignored.
- Destructive rewrite of `bios-tables-test-allowed-diff.h` comment/list content can discard manual entries.

**Study notes**
- This is build-dir tooling, not generic runtime script: it expects prior `configure` + `make`/`make check`.
- Pair with disassembly script to review binary fixture deltas in human-readable ASL/DSL form.

