# Research: sources/base-system/systemd/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrphase-sysinit.service.d/exit-on-failure.conf

Source group: `group-008500-02808f29b754`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrphase-sysinit.service.d/exit-on-failure.conf`

- **Purpose**
  - Drop-in override for `systemd-pcrphase-sysinit.service` that forces a hard reaction on unit failure during early boot/init sequencing.

- **Important symbols / configuration**
  - `[Unit]`
  - `FailureAction=exit`: tells PID 1 (`systemd`) to perform the `exit` failure action if this unit fails (rather than only marking the unit failed).

- **Dependencies**
  - Depends on systemd unit semantics and the existence of the base unit `systemd-pcrphase-sysinit.service`.
  - Loaded as a unit drop-in via `...service.d/*.conf` merge behavior.

- **Integration role**
  - Part of mkosi image customization (`mkosi.extra`) for base-system behavior.
  - Tightens failure policy for PCR phase setup in `sysinit`, likely to make failures immediately visible and non-ignorable in controlled/CI boot environments.

- **Risks**
  - Can make boot significantly less tolerant: transient or environment-specific failures in this unit can terminate init/system manager flow.
  - Operationally risky on general-purpose deployments if recovery behavior is preferred over strict fail-fast.

- **Study notes**
  - Verify effective merged unit with `systemctl cat systemd-pcrphase-sysinit.service`.
  - Compare with other `FailureAction=` uses in repo to confirm whether strict fail-fast is a broader policy or specific to PCR-related boot stages.

