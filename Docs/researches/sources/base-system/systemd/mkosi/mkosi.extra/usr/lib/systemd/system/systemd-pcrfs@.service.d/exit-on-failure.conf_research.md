# Research: sources/base-system/systemd/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrfs@.service.d/exit-on-failure.conf

Source group: `group-008499-78dec5e25462`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/mkosi/mkosi.extra/usr/lib/systemd/system/systemd-pcrfs@.service.d/exit-on-failure.conf`

**Purpose**
- Drop-in override for the templated unit `systemd-pcrfs@.service`.
- Sets strict failure behavior so a unit failure triggers immediate manager-level exit action.

**Important symbols / configuration**
- `[Unit]`
- `FailureAction=exit`
  - Tells systemd to perform the `exit` failure action when this unit enters `failed`.

**Dependencies**
- Depends on systemd unit-loading semantics for drop-ins (`*.service.d/*.conf`).
- Applies to the template unit `systemd-pcrfs@.service` (all instances).

**Integration role**
- Located under `mkosi.extra`, so it is likely injected into mkosi-built images.
- Acts as a policy override to make PCR filesystem setup failure non-tolerable in that environment.

**Risks**
- High blast radius for this unit: any failed instance can trigger exit behavior, which may terminate the manager/session context unexpectedly.
- If `systemd-pcrfs@.service` is started in more scenarios than intended, this can cause hard-to-debug shutdown/exit flows.

**Study notes**
- Review the base `systemd-pcrfs@.service` definition to confirm when instances are started and expected failure modes.
- Check neighboring drop-ins for related lifecycle controls (`SuccessAction=`, restart policies, conditions) to understand full failure-handling design.

