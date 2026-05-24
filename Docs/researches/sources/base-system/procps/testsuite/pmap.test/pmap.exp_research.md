# Research: sources/base-system/procps/testsuite/pmap.test/pmap.exp

Source group: `group-004400-69f0a3b1d66f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/procps/testsuite/pmap.test/pmap.exp](/home/sansha/Github/learn_archlinux/sources/base-system/procps/testsuite/pmap.test/pmap.exp)

**Purpose**
- DejaGNU/Expect test script validating `procps` `pmap` CLI output formats and option behavior.
- Focuses on regex-based conformance checks across standard, device, extended, extra-extended, address-filtered, and kernel-name modes.

**Important symbols / configuration**
- Binary/process setup:
  - `set pmap "${topdir}src/pmap"`
  - `set mypid [pid]` (tests current test process mapping output)
- Header/item/footer regex templates:
  - `pmap_make_name`, `pmap_make_ext_header`, `pmap_make_generic_header`
  - `pmap_std_items`, `pmap_device_items`, `pmap_ext_items`, `pmap_kernel_items`
  - `pmap_std_footer`, `pmap_device_footer`, `pmap_ext_footer`
- Core assertions:
  - `expect_pass`, `expect_table` (harness helpers), `expect_any`, `expect_twice_total`
- Feature gating:
  - `/proc/self/smaps` readability controls whether `-x/-X/-XX` tests run.
  - `/proc/1/smaps` existence/readability controls “unreachable process” branch.
- Shared-memory test path:
  - `make_testshm_proc` / `kill_testshm_proc`
  - validates `shmid` name rendering and `-A <addr>` filtering with plain/`-x`/`-X`.

**Dependencies**
- Runtime: Tcl + Expect + DejaGNU test harness.
- Linux `/proc` layout and permissions (`/proc/<pid>/smaps` in particular).
- External harness procs/vars not defined here: `expect_table`, `expect_pass`, `unsupported`, `pass`, `fail`, `make_testshm_proc`, `kill_testshm_proc`, `shmid`, `shmaddr`, `testshmproc_pid`.

**Integration role**
- Acts as behavior/regression coverage for `pmap` output contracts used by users/scripts.
- Ensures option aliases and combinations stay consistent (`-q`, `-d`, `-dq`, `-qd`, `-k`, `--use-kernel-name`, `-A`).
- Documents known instability by disabling “twice total” checks (`issue #409` comment), preventing flaky CI.

**Risks / fragility**
- Heavy regex matching against human-readable output is sensitive to formatting/localization changes.
- Kernel/environment-dependent behavior can vary by config, privilege, containerization, and procfs restrictions.
- PID 1 permission assumptions may not hold across test environments.
- Generic checks for `-X/-XX` are intentionally loose, so semantic regressions in those modes may go undetected.

**Study notes**
- Read this as a matrix of `pmap` modes: each test defines expected header/body/footer pattern rather than exact lines.
- The script distinguishes strict-format modes (`-x`, `-d`) from schema-unstable ones (`-X`, `-XX`).
- Shared-memory/address tests are the key nontrivial functional checks beyond simple formatting.

