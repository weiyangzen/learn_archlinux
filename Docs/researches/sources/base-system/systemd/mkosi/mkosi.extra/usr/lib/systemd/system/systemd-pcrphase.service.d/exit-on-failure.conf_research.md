# Research: sources/base-system/systemd/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrphase.service.d/exit-on-failure.conf

Source group: `group-008501-922b966012ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrphase.service.d/exit-on-failure.conf`

**Purpose**
- This is a systemd drop-in override for `systemd-pcrphase.service`.
- It sets `FailureAction=exit`, changing failure handling behavior for that unit.

**Important symbols / configuration**
- `[Unit]`: unit-level metadata and policy section.
- `FailureAction=exit`: when the unit fails, systemd is instructed to perform an `exit` failure action.

**Dependencies**
- Depends on systemd unit processing and the existence of `systemd-pcrphase.service`.
- Effective only because it is placed in the unit drop-in directory:
  `.../systemd-pcrphase.service.d/`.

**Integration role**
- Acts as a policy override layered onto the base unit definition.
- In a mkosi-built image, this likely enforces stricter failure semantics during boot/runtime for PCR phase handling.

**Risks**
- Any failure of `systemd-pcrphase.service` will trigger a hard exit action, which can make environments less tolerant to transient issues.
- Can reduce debuggability in unattended flows if exit happens before sufficient diagnostics are collected.

**Study notes**
- Compare with upstream/default `systemd-pcrphase.service` behavior to confirm what this override changes in practice.
- Verify where this image runs (test VM, CI, production-like) since `FailureAction=exit` is often environment-sensitive.

