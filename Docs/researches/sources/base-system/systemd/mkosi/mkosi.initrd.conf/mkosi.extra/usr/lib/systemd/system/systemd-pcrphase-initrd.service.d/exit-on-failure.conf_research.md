# Research: sources/base-system/systemd/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/systemd/system/systemd-pcrphase-initrd.service.d/exit-on-failure.conf

Source group: `group-008535-27a54c89916f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/systemd/system/systemd-pcrphase-initrd.service.d/exit-on-failure.conf`

### Purpose
This is a systemd drop-in override for `systemd-pcrphase-initrd.service` that sets a strict failure policy during initrd boot: if the service fails, PID 1 performs `FailureAction=exit`.

### Important symbols / configuration
- `[Unit]`: unit metadata section in systemd.
- `FailureAction=exit`: tells systemd to exit the manager when this unit fails (in initrd context, this effectively aborts initrd userspace instead of continuing).

### Dependencies
- Depends on the existence of upstream `systemd-pcrphase-initrd.service`.
- Behavior is implemented by systemd’s unit failure handling (no local script logic here).

### Integration role
- Acts as a hardening/safety override in mkosi-produced initrd images.
- Ensures PCR phase setup in initrd is treated as mandatory rather than best-effort.
- Likely part of a measured boot/TPM trust chain where silent failure would weaken attestation guarantees.

### Risks
- Increases boot fragility: transient or environment-specific failures in PCR phase service can force initrd exit and block boot progress.
- Operational impact is high if hardware/firmware TPM behavior is inconsistent across targets.

### Study notes
- Verify effective merged unit with `systemctl cat systemd-pcrphase-initrd.service` in an initrd-capable test environment.
- Confirm expected failure path and user-visible diagnostics when this unit fails.
- Review whether other initrd-critical units use similar `FailureAction` semantics for consistency.

