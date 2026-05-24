# Research: sources/base-system/systemd/mkosi/mkosi.extra.common/usr/lib/systemd/system-preset/00-mkosi.preset

Source group: `group-008489-372bb04bce63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../system-preset/00-mkosi.preset`

**Purpose**
- Defines mkosi-specific service preset policy for built images: explicitly disable noisy/unneeded/default-distro units and explicitly enable units required for mkosi/systemd test environments.

**Important symbols / configuration**
- Explicit disables for SSH defaults (`ssh.service`, `sshd.service`) because mkosi may inject its own SSH units via `--ssh`.
- Test-control disables: `dnsmasq.service`, `isc-dhcp-server*.service`, `multipathd.service` (manually started in tests).
- Cross-distro corrective enables:
  - `dbus-broker.service` (Debian/Ubuntu)
  - `systemd-networkd.service`, `systemd-networkd-wait-online.service` (Fedora)
  - `systemd-resolved.service` (CentOS)
  - `systemd-userdbd.socket` (OpenSUSE)
- Resource/noise reduction disables:
  - `dnf-makecache.*`, `auditd.service`, `systemd-timesyncd.service`
  - storage/host-oriented units (`iscsi*`, `lvm2-*`, `dracut-shutdown.service`, `dm-event.socket`, `fstrim.timer`, `raid-check.timer`, `systemd-tmpfiles-clean.timer`)
  - `selinux-autorelabel-mark.service` (handled by `TEST-06-SELINUX`)
- Explicit enable: `coverage-forwarder.service`.

**Dependencies / assumptions**
- Relies on systemd preset semantics and rule ordering against other preset files.
- Assumes specific distro defaults differ and need normalization.
- Assumes certain tests manually start disabled services when needed.

**Integration role**
- Acts as the primary “policy exceptions” file for mkosi images: it shapes boot-time service graph to be deterministic, low-noise, and CI/test-friendly across distributions.

**Risks**
- If unit names change upstream, rules silently stop applying.
- Disabling broad operational units (e.g., trim, tmpfiles-clean, timesyncd) may hide behavior differences vs production systems.
- Manual-start assumptions in tests can fail if tests drift from preset policy.

**Study notes**
- The comments encode historical distro quirks and upstream commit context; treat this file as both policy and compatibility ledger.
- The `dnf-makecache.*` wildcard indicates intent across unit types (service/timer/socket variants if present).

---

### FILE: `.../system-preset/99-mkosi.preset`

**Purpose**
- Enforces a default-deny preset baseline: disable all units not explicitly handled earlier.

**Important symbols / configuration**
- Single catch-all directive: `disable *`.

**Dependencies / assumptions**
- Depends critically on lexical ordering (`99-` runs after lower-numbered preset files).
- Works with earlier explicit rules (e.g., `00-mkosi.preset`) to create allowlist-style behavior.

**Integration role**
- Final guardrail for mkosi images (especially Debian/Ubuntu where many units may otherwise auto-enable), ensuring only intentionally enabled units survive.

**Risks**
- If ordering changes or another preset file precedes with broader matches, expected enables/disables can shift.
- New required services may remain disabled unless explicitly enabled in an earlier preset file.

**Study notes**
- This file turns preset management into an explicit policy model: “enable by exception, otherwise off.”
- Review together with all lower-numbered presets to understand effective unit state.

