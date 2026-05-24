# Research: sources/base-system/systemd/mkosi/mkosi.extra/usr/lib/sysctl.d/99-apparmor-unpriv-userns.conf

Source group: `group-008496-bc068507cd3e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/mkosi/mkosi.extra/usr/lib/sysctl.d/99-apparmor-unpriv-userns.conf`

### Purpose
Overrides Ubuntu Noble’s default AppArmor hardening to re-enable unprivileged user namespaces during mkosi-built test environments, specifically to support integration tests that require user namespaces.

### Important Symbols / Configuration
- `kernel.apparmor_restrict_unprivileged_unconfined = 0`
  - Disables restriction on unprivileged operations from unconfined profiles.
- `kernel.apparmor_restrict_unprivileged_userns = 0`
  - Disables AppArmor restriction that blocks unprivileged user namespace creation.

Both are set in a late-order sysctl file (`99-*`), implying intentional override behavior.

### Dependencies
- Linux kernel sysctl interface (`/proc/sys/kernel/...`).
- AppArmor-enabled kernel/userspace behavior (settings are AppArmor-specific).
- Systemd/sysctl loader processing files under `/usr/lib/sysctl.d/`.

### Integration Role
- Lives under `mkosi.extra/usr/lib/sysctl.d/`, so it is injected into mkosi-produced images.
- Acts as test-environment policy tuning, not a generic production hardening baseline.
- Supports components/tests that rely on unprivileged user namespace creation.

### Risks
- Reduces security hardening by re-enabling namespace-related privilege surfaces often restricted to mitigate kernel attack paths.
- If this file leaks into non-test images, it can weaken host/container defense posture.
- Could mask issues that only appear under stricter default AppArmor settings.

### Study Notes
- Confirm scope: ensure this override is only present in test/integration images.
- Check whether test suite can be narrowed to avoid global re-enable.
- Validate precedence with other sysctl snippets (filename ordering and directory priority).

