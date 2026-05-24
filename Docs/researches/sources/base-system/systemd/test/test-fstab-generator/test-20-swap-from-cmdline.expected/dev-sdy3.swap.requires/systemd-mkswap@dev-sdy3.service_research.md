# Research: sources/base-system/systemd/test/test-fstab-generator/test-20-swap-from-cmdline.expected/dev-sdy3.swap.requires/systemd-mkswap@dev-sdy3.service

Source group: `group-009117-dad4d35921fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/test-fstab-generator/test-20-swap-from-cmdline.expected/dev-sdy3.swap.requires/systemd-mkswap@dev-sdy3.service`

### Purpose
Expected generated unit for preparing a swap device (`/dev/sdy3`) before activating `dev-sdy3.swap` in a `fstab-generator` test scenario.

### Important symbols / configuration
- `Description=Make Swap on %f`
  - Uses instance formatting (`%f`) in a template-style service.
- `Documentation=man:systemd-mkswap@.service(8)`
  - Points to the man page defining intended behavior.
- `DefaultDependencies=no`
  - Disables implicit ordering/dependency defaults; unit controls ordering explicitly.
- Device binding and ordering:
  - `BindsTo=%i.device`
  - `After=%i.device`
- Swap ordering:
  - `Before=dev-sdy3.swap`
- Shutdown handling:
  - `Conflicts=shutdown.target`
  - `Before=shutdown.target`
- Service behavior:
  - `Type=oneshot`
  - `RemainAfterExit=yes`
  - `ExecStart=/usr/lib/systemd/systemd-makefs swap /dev/sdy3`
  - `TimeoutSec=infinity`

### Dependencies
- Requires device unit for instance (`%i.device`, concretely `dev-sdy3.device`).
- Runs `systemd-makefs` helper binary.
- Ordered relative to `dev-sdy3.swap` and `shutdown.target`.

### Integration role
Acts as the “prepare filesystem signature” step for swap: it must complete before the swap unit starts. In this test tree, it verifies `systemd-fstab-generator` emits the correct `*.swap.requires` relationship and startup/shutdown ordering.

### Risks / edge cases
- `TimeoutSec=infinity` can hang boot progress if the command blocks.
- `DefaultDependencies=no` means correctness depends entirely on explicit ordering; omissions would be severe.
- Hardcoded device path in `ExecStart` (`/dev/sdy3`) assumes stable naming in this test fixture.

### Study notes
- This expected file is primarily about generator correctness, not just runtime behavior.
- Key assertion points for tests: device binding (`BindsTo`), pre-swap ordering (`Before=...swap`), and shutdown conflict/order lines.


