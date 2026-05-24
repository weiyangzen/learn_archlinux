# Research: sources/base-system/procps/testsuite/hugetop.test/hugetop.exp

Source group: `group-004395-b0dd828fdce8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/procps/testsuite/hugetop.test/hugetop.exp`

### Purpose
Expect-script functional test for `hugetop` in procps. It verifies:
1. CLI validation for invalid `-d` delay values.
2. One-shot output mode (`-o`) formatting when HugeTLB pages are available and a helper process (`test-hugetlb`) is running.

### Important symbols / configuration
- `hugetop`: `${topdir}src/hugetop` (binary under test).
- `hugetlb`: `${topdir}testsuite/test-hugetlb` (fixture process to allocate hugetlb memory).
- `kbytes`: `2048` passed to `test-hugetlb`.
- `hugetop_header`: regex for expected header line, including node summary and table columns.
- `hugetop_row`: regex for expected process row (`test-hugetlb`).
- `meminfo`: `/proc/meminfo`; parsed for `HugePages_Free:`.

### Dependencies
- Tcl/Expect test harness primitives: `spawn`, `expect_pass`, `expect_table_dsc`, `unsupported`, `kill_process`.
- Linux `/proc` interface (`/proc/meminfo`).
- Kernel HugeTLB support and available free huge pages.
- Built helper binary `testsuite/test-hugetlb`.

### Integration role
This test is an environment-sensitive acceptance check in procps testsuite, covering both argument error handling and core hugetop table rendering against real kernel hugepage state.

### Risks / fragility
- Host-dependent behavior: skips when `/proc/meminfo` missing or `HugePages_Free == 0`.
- Regex strictness may break on benign output format changes.
- Requires hugepage provisioning outside test (`/proc/sys/vm/nr_hugepages`), so CI may report `unsupported` frequently.
- Potential cleanup sensitivity if spawned helper is not killed in exceptional paths.

### Study notes
- Cross-check shared helper functions (`expect_pass`, `expect_table_dsc`, `kill_process`) to understand failure semantics and timeout behavior.
- Compare header regex with current `hugetop` output code to assess format-coupling risk.
- Review whether `kbytes=2048` reliably triggers hugetlb allocation across page-size configurations.

