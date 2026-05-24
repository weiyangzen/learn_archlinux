# Research: sources/base-system/util-linux/tests/ts/lscpu/mk-input.sh

Source group: `group-009462-1a016227df18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/tests/ts/lscpu/lscpu`

**Purpose**
- Test harness for `lscpu` regression testing against pre-captured system dumps (`*.tar.gz`).
- Runs `lscpu` in `--sysroot` mode so output is driven by fixture data, not the live host.

**Important symbols / configuration**
- `TS_TOPDIR`, `functions.sh`: pulls in shared test framework helpers.
- `ts_init`, `ts_finalize`: global test lifecycle.
- `ts_init_subtest`, `ts_finalize_subtest`: per-dump subtest lifecycle.
- `TS_CMD_LSCPU`: command-under-test (provided by framework/env).
- `TS_SELF/dumps`, `TS_OUTDIR`, `TS_OUTPUT`, `TS_ERRLOG`: framework-managed paths/logs.
- Three invocations per dump:
  - `lscpu --sysroot ...` (with `Architecture` line filtered out)
  - `lscpu --parse --sysroot ...`
  - `lscpu --parse --physical --sysroot ...`
- Conditional normalization:
  - If `sys/kernel/cpu_byteorder` missing in dump, remove `Byte Order:` from output via `sed`.

**Dependencies**
- External tools: `tar`, `gzip`, `grep`, `sed`, `find`, `sort`, `basename`, `mkdir`.
- Internal dependency: util-linux test framework (`tests/ts/functions.sh` and its env variables/functions).

**Integration role**
- Core execution script for lscpu fixture-based tests in util-linux TS framework.
- Produces normalized output suitable for stable comparison across architectures/hosts.

**Risks / fragility**
- Uses `for dump in $(find ...)`: whitespace in filenames would break iteration.
- Relies on output text labels (`Architecture`, `Byte Order`) staying stable.
- `grep -v "Architecture"` may remove unintended lines if format changes.
- `sed -i` mutates aggregate output file; ordering/parallel execution assumptions matter.

**Study notes**
- `--sysroot` semantics are central: tests validate parser behavior on captured `/proc`/`/sys` trees.
- Filtering shows explicit handling of host-binary-dependent fields to keep expected output deterministic.

---

## `sources/base-system/util-linux/tests/ts/lscpu/mk-input.sh`

**Purpose**
- Fixture generator: captures selected `/proc` and `/sys` files from a live system into a test dump, then archives it as `<testname>.tar.gz`.
- Intended to create regression inputs for the lscpu test above.

**Important symbols / configuration**
- Requires positional arg: `<testname>`; exits with usage if missing.
- `TS_NAME`, `TS_DUMP`: naming for output dir/archive.
- `CP="cp -r --parents"`: preserves source path structure inside dump.
- Captured paths include:
  - `/proc/cpuinfo`
  - `/proc/bus/pci/devices`
  - optional `/proc/xen/capabilities`
  - optional `/proc/sysinfo`
  - `/sys/devices/system/cpu/*`
  - `/sys/devices/system/node/*/cpumap`
  - optional `/sys/kernel/cpu_byteorder`
- Finalization: `tar zcvf ...` then `rm -rf` temp tree.

**Dependencies**
- External tools: `cp`, `mkdir`, `tar`, `rm`, shell globbing.
- Runtime assumptions: host exposes expected `/proc` and `/sys` entries.

**Integration role**
- Upstream data producer for `tests/ts/lscpu/lscpu`; creates realistic sysroot fixtures consumed by that test.

**Risks / fragility**
- Captures environment-specific state; fixtures can become stale or overly platform-specific.
- `cp ... /sys/devices/system/cpu/*` may include transient/permission-sensitive files; behavior can vary by kernel.
- No strict error handling (`set -e` absent); partial captures may still produce archive.
- Broad `rm -rf $TS_DUMP` is safe here only if `TS_DUMP` is valid/non-empty.

**Study notes**
- `--parents` is key: it reproduces absolute path hierarchy expected by `lscpu --sysroot`.
- Optional xen/sysinfo/cpu_byteorder capture aligns with conditional logic in the test script that tolerates missing files.

