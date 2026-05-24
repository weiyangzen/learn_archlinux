# Research: sources/base-system/systemd/modprobe.d/systemd.conf

Source group: `group-008554-a8da441d03a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/modprobe.d/README`

- **Purpose**: Documents what this directory is for: `modprobe.d` configuration files used by `modprobe` to control kernel module loading behavior.
- **Important symbols/configuration**:
  - Points readers to `modprobe.d(5)` (file syntax/semantics).
  - Points to `modprobe(8)` (tool behavior).
  - Mentions `systemd-analyze cat-config modprobe.d` to inspect merged/effective config.
- **Dependencies**:
  - Runtime/tooling dependency on `kmod` (`modprobe`).
  - Operational dependency on `systemd-analyze` for config introspection.
- **Integration role**: Serves as operator/developer guidance for understanding and debugging how local and vendor `modprobe.d` snippets combine.
- **Risks**:
  - If ignored, maintainers may misread effective module options due to layered config precedence.
- **Study notes**:
  - Next step is to verify precedence/order rules in `modprobe.d(5)` and confirm where this directory sits relative to `/etc/modprobe.d` and other vendor paths.

## `sources/base-system/systemd/modprobe.d/meson.build`

- **Purpose**: Build/install manifest for this subdirectory.
- **Important symbols/configuration**:
  - `install_data('README', 'systemd.conf', install_dir : modprobedir)`
  - `modprobedir` is the Meson variable controlling destination path (defined elsewhere).
- **Dependencies**:
  - Meson build system.
  - Higher-level build configuration that defines `modprobedir`.
- **Integration role**: Ensures both documentation (`README`) and policy config (`systemd.conf`) are shipped into the target `modprobe.d` directory during install.
- **Risks**:
  - Misconfigured `modprobedir` would install policy to wrong path, silently disabling intended defaults.
  - Packaging downstream could override/remove this snippet and change runtime behavior.
- **Study notes**:
  - Trace `modprobedir` definition in top-level Meson files to confirm exact install location used by this repo/package.

## `sources/base-system/systemd/modprobe.d/systemd.conf`

- **Purpose**: Sets module options to prevent automatic creation of default network devices that interfere with network management intent detection.
- **Important symbols/configuration**:
  - `options bonding max_bonds=0` disables auto-creation of `bond0`.
  - `options dummy numdummies=0` disables auto-creation of `dummy0`.
  - `options ifb numifbs=0` disables auto-creation of `ifb0`.
- **Dependencies**:
  - Kernel modules: `bonding`, `dummy`, `ifb`.
  - `modprobe` option parsing and module parameter support.
  - Consumers affected: `systemd-networkd`, NetworkManager, or other network orchestrators.
- **Integration role**: Establishes systemd-shipped baseline kernel-module behavior so network stacks only manage devices that were explicitly configured/created, reducing ambiguity and accidental interface presence.
- **Risks**:
  - Workloads expecting implicit `bond0`/`dummy0`/`ifb0` may break unless they explicitly create interfaces.
  - Local admin overrides in `/etc/modprobe.d` can re-enable defaults, reintroducing ambiguity.
- **Study notes**:
  - Validate effective values with `systemd-analyze cat-config modprobe.d`.
  - Cross-check runtime impact in environments using traffic shaping (`ifb`) or legacy scripts relying on precreated interfaces.

