# Research: sources/arch-packaging/mkinitcpio/systemd/mkinitcpio-generate-shutdown-ramfs.service

## Purpose
Defines a systemd oneshot service that generates a shutdown ramfs using mkinitcpio immediately before shutdown, when a runtime shutdown config exists.

## Important Symbols and Configuration
- Unit ordering and activation:
  - `DefaultDependencies=no`
  - `Before=shutdown.target`
  - `ConditionPathExists=/run/initramfs/mkinitcpio-shutdown.conf`
  - `ConditionFileIsExecutable=!/run/initramfs/shutdown` (negated check: do not run if custom shutdown executable already exists)
- Service execution:
  - `Type=oneshot`
  - `RuntimeDirectory=initcpio-tmp` (safe temp dir under `/run`)
  - `ExecStart=/usr/bin/mkinitcpio -c /run/initramfs/mkinitcpio-shutdown.conf -d /run/initramfs -k none -t ${RUNTIME_DIRECTORY}`
- Hardening/sandbox directives:
  - `ProtectSystem=strict`
  - `ReadWritePaths=/run/initramfs`
  - `ProtectHome=yes`, `ProtectHostname=yes`, `ProtectClock=yes`
  - `ProtectKernelTunables=yes`, `ProtectKernelModules=yes`, `ProtectKernelLogs=yes`
  - `ProtectControlGroups=yes`, `PrivateNetwork=yes`
  - `LockPersonality=yes`, `MemoryDenyWriteExecute=yes`

## Dependencies
- Runtime dependencies:
  - `systemd` service manager.
  - `/usr/bin/mkinitcpio` binary.
  - `/run/initramfs/mkinitcpio-shutdown.conf` and related runtime initramfs directory.
- Build/install dependency on Meson packaging file that installs and links this unit into shutdown targets.

## Integration Role
This unit is the runtime executor in the shutdown-ramfs pipeline. Packaging wires it into `halt/kexec/poweroff/reboot` target wants; at shutdown, systemd evaluates conditions and invokes mkinitcpio in a constrained sandbox when appropriate.

## Risks and Edge Cases
- If `/run/initramfs/mkinitcpio-shutdown.conf` is absent, unit is skipped; behavior relies on prior pipeline step producing this file.
- If mkinitcpio options or runtime directory handling change upstream, `ExecStart` may break.
- `ProtectSystem=strict` plus narrow `ReadWritePaths` is secure but can fail if mkinitcpio needs additional writable paths in future.
- Negated `ConditionFileIsExecutable` means presence of executable `/run/initramfs/shutdown` bypasses generation; this can hide expected runs during troubleshooting.

## Study Notes
- Comment clarifies why `/tmp` is avoided during late shutdown; `/run/initcpio-tmp` is intentionally used.
- `-k none` suggests kernel image selection is not required for this shutdown artifact path.
- Security posture is notably strict for a packaging-provided unit; useful reference for hardening pattern in similar pre-shutdown services.
