# Research: sources/base-system/systemd/test/test-fstab-generator/test-20-swap-from-cmdline.expected/dev-sdy2.swap.requires/systemd-mkswap@dev-sdy2.service

Source group: `group-009116-e083d0899bf5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/test-fstab-generator/test-20-swap-from-cmdline.expected/dev-sdy2.swap.requires/systemd-mkswap@dev-sdy2.service`

- **Purpose**
  - Expected generated unit for preparing swap on `/dev/sdy2` before activating `dev-sdy2.swap`.
  - Verifies `systemd-fstab-generator` emits a `systemd-mkswap@.service` instance for swap-from-cmdline scenarios.

- **Important symbols / configuration**
  - `Description=Make Swap on %f`: uses `%f` specifier in human-readable description.
  - `BindsTo=%i.device`, `After=%i.device`: ties lifecycle/order to the backing block device instance.
  - `Before=dev-sdy2.swap`: ensures filesystem/swap signature creation happens before swap activation.
  - `ExecStart=/usr/lib/systemd/systemd-makefs swap /dev/sdy2`: concrete action to initialize swap signature.
  - `Type=oneshot`, `RemainAfterExit=yes`: run once and stay “active” after success.
  - `TimeoutSec=infinity`: no timeout while creating swap signature.
  - `DefaultDependencies=no` + explicit `Conflicts/Before=shutdown.target`: custom dependency model suitable for early/low-level unit behavior.

- **Dependencies**
  - Runtime dependency on device unit `%i.device` (here effectively `dev-sdy2.device`).
  - Functional dependency on `/usr/lib/systemd/systemd-makefs`.
  - Ordered dependency relationship with `dev-sdy2.swap`.

- **Integration role**
  - Sits in `dev-sdy2.swap.requires/`, so it is a requirement of the swap unit.
  - Acts as the “prepare media” step bridging generator output and eventual `swapon` processing by the swap unit.

- **Risks / edge concerns**
  - `systemd-makefs swap` can overwrite existing signatures/data on the target device if mis-targeted.
  - Infinite timeout can stall boot progression if underlying block I/O hangs.
  - Strong binding to device availability means flaky/hotplug devices can affect swap activation reliability.

- **Study notes**
  - Good example of how generated units use instance specifiers (`%i`, `%f`) and explicit ordering instead of default dependency chains.
  - The `.requires` placement plus `Before=...swap` captures a common generator pattern: “prepare resource, then mount/activate.”

