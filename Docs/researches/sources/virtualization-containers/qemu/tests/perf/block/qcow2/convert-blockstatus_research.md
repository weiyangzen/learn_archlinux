# Research: sources/virtualization-containers/qemu/tests/perf/block/qcow2/convert-blockstatus

Source group: `group-036867-fc51ec66eb92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/tests/perf/block/qcow2/convert-blockstatus`

### Purpose
Micro-benchmark script for QEMU block-layer behavior: measures how `qemu-img convert` performance on a qcow2 source changes with different allocation/write patterns that affect `block-status` traversal and underlying file `lseek` behavior.

### Important symbols / configuration
- `ROOT_DIR`: resolves repo root relative to script location.
- `QEMU_IMG`, `QEMU_IO`: uses in-tree binaries (`$ROOT_DIR/qemu-img`, `$ROOT_DIR/qemu-io`), not system ones.
- `size=1G`: fixed test image size.
- `src="$1"`: source qcow2 path passed by caller (required argument).
- Timing command: `/usr/bin/time -f %e ...` reports wall-clock seconds only.
- Convert target: `null-co://` with `-n` to avoid output file creation overhead and isolate read/status path.

### Test cases in script
- `plain`:
  - Creates qcow2, writes 64k chunks in reverse LBA order (`16384 ... 0`).
  - Measures convert time.
- `forward`:
  - Creates qcow2, writes even chunks forward, then odd chunks forward.
  - Produces fully covered space via two passes with different ordering.
  - Measures convert time.
- `prealloc`:
  - Creates qcow2 with `preallocation=metadata` and no data writes.
  - Measures convert time.

### Dependencies
- Bash.
- `seq`, `/usr/bin/time`.
- Built QEMU tools at expected relative paths.
- `null-co://` block backend support in `qemu-img`.

### Integration role
Part of QEMU performance test assets under qcow2/block-status area. It is a standalone manual benchmark helper (prints labeled timings) rather than a pass/fail CI unit test.

### Risks / caveats
- Overwrites `src` repeatedly across cases.
- No cleanup/removal; caller must manage artifacts.
- Results are environment-sensitive (storage backend, cache, CPU load); header notes tmpfs for clearer differences.
- No error handling (`set -e` absent); partial failures may still continue and produce misleading timings.
- Hardcoded `/usr/bin/time` may fail on systems where `time` is elsewhere.

### Study notes
- This script is primarily about read-side metadata traversal cost during `convert`, not data-copy throughput.
- `null-co://` is a key design choice to minimize destination overhead and focus on source block-status path.
- Comparing write ordering patterns (`plain` vs `forward`) gives clues about qcow2 extent/status lookup behavior under fragmented vs sequential metadata layouts.

