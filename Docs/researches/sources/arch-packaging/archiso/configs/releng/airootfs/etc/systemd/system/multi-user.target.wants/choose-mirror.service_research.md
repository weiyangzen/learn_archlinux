# Research: `choose-mirror.service` (multi-user target link)

## Source
- Manifest path: `sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/system/multi-user.target.wants/choose-mirror.service`
- Filesystem form: symlink to `../choose-mirror.service`
- Unit file payload size (target): 197 bytes, ASCII text

## Purpose
This unit enables optional mirror selection during boot of the ArchISO releng image. It runs only when the kernel command line includes a `mirror` parameter.

## Important Symbols / Config
- `[Unit] Description=Choose mirror from the kernel command line`
- `ConditionKernelCommandLine=mirror`: gate execution to boots that explicitly pass a mirror argument.
- `[Service] Type=oneshot`: short setup task, no long-lived daemon.
- `ExecStart=/usr/local/bin/choose-mirror`: implementation hook for mirror reconfiguration.
- `[Install] WantedBy=multi-user.target`: normal multi-user boot integration.

## Dependencies
- Hard runtime dependency on `/usr/local/bin/choose-mirror` existing in the live root.
- Soft dependency on kernel command line provisioning (`mirror=...` style input expected by script logic).
- Relies on systemd condition evaluation; skipped cleanly if condition is not met.

## Integration Role
Placement under `multi-user.target.wants` marks it as enabled in the image. This makes mirror choice happen early in normal boot flow without blocking service graph when no mirror parameter is provided.

## Risks
- Missing or non-executable `/usr/local/bin/choose-mirror` causes service failure when condition matches.
- Ambiguous or malformed kernel `mirror` input can lead to unexpected mirror config.
- If this runs too early relative to networking/mirror access assumptions in the script, bootstrap package operations may use default mirrors instead.

## Study Notes
- This file is a target-wants symlink; actual unit definition is maintained at sibling path `etc/systemd/system/choose-mirror.service`.
- Design intent is conditional override behavior, not mandatory boot initialization.
