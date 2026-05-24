# Research: sources/base-system/systemd/test/integration-tests/TEST-06-SELINUX/meson.build

Source group: `group-008951-6e046189d0c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/integration-tests/TEST-06-SELINUX/meson.build`

**Purpose**
Defines one SELinux-focused systemd integration test entry by extending the shared `integration_test_template` in Meson. It configures boot/runtime parameters to exercise SELinux relabel behavior in initrd/test VM.

**Important symbols / configuration**
- `integration_tests += [ ... ]`: appends this test descriptor to the global integration test list.
- `'name' : fs.name(meson.current_source_dir())`: auto-derives test name from directory (`TEST-06-SELINUX`).
- `'cmdline'`: extends base kernel command line with:
  - `selinux=1` (enable SELinux),
  - `enforcing=0` (permissive mode),
  - `lsm=selinux` (select SELinux as LSM),
  - `rd.systemd.wants=initrd-selinux-relabel.service` (force initrd relabel unit).
- `'firmware' : 'auto'`: workaround for intermittent reboot hangs with `linux` firmware; auto fallback on non-UEFI architectures.
- `'vm' : true`: test is VM-based.
- `'mkosi-args' ... ['--runtime-build-sources=no']`: avoids virtiofs runtime source mounts so `setfiles` does not try to relabel them.

**Dependencies**
- Meson context/functions: `fs`, `meson.current_source_dir()`.
- External/shared test scaffolding: `integration_test_template`, global `integration_tests`.
- mkosi runtime behavior (`mkosi-args`).
- SELinux tooling/boot stack expectations (`setfiles`, initrd relabel service).

**Integration role**
Acts as the SELinux integration-test registration point, binding generic systemd integration infrastructure to SELinux-specific boot options and mkosi runtime constraints.

**Risks / caveats**
- Explicit FIXME indicates known flakiness: reboot may hang with specific firmware selection.
- Running with `enforcing=0` may miss failures that occur only under enforcing mode.
- Relabel behavior is sensitive to mounted filesystems; configuration intentionally avoids virtiofs side effects.

**Study notes**
- This file is declarative glue, not test logic itself.
- To understand pass/fail semantics, follow:
  1. `integration_test_template` definition,
  2. `initrd-selinux-relabel.service`,
  3. corresponding `TEST-06-SELINUX` test scripts/assets.

