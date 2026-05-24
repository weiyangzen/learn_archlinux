# Research: sources/base-system/systemd/sysusers.d/systemd-timesync.conf.in

Source group: `group-008897-8e39ea5f9ff1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/sysusers.d/README`
- Purpose: Declares that this directory provides `systemd-sysusers` configuration for creating system users/groups.
- Important symbols/config: References `sysusers.d(5)` format and `systemd-sysusers(8)` execution model; points to `systemd-analyze cat-config sysusers.d` for effective merged config.
- Dependencies: `systemd-sysusers` tooling and sysusers search path layering.
- Integration role: Operator/developer orientation doc for how these files are interpreted and verified.
- Risks: If ignored, debugging can miss override precedence or generated effective config differences.
- Study notes: Treat this as the entrypoint for understanding semantics and inspection workflow.

### `sources/base-system/systemd/sysusers.d/basic.conf.in`
- Purpose: Template for baseline system accounts/groups (root, nobody, admin, device-access, default users group).
- Important symbols/config:
  - `g` lines define groups; `u`/`u!` define users (with UID/GID, gecos, home).
  - Fixed IDs for `root` and `nobody`-style entries; many IDs injected via placeholders like `{{AUDIO_GID}}`, `{{USERS_GID}}`.
  - Security/privilege-relevant groups: `wheel`, `disk`, `kvm`, `render`, `tty`, `video`, etc.
- Dependencies: Jinja2 templating during build; configured ID variables from Meson/config data.
- Integration role: Core account map shipped into `sysusersdir`, consumed early to ensure predictable system principals.
- Risks: UID/GID collisions or wrong placeholder values can cause privilege leakage or device-access breakage.
- Study notes: High-value file for distro policy differences (names/IDs) and compatibility constraints.

### `sources/base-system/systemd/sysusers.d/meson.build`
- Purpose: Build/install logic for static and templated sysusers files.
- Important symbols/config:
  - `files` array: installs plain files conditionally (`ENABLE_COREDUMP`, `ENABLE_OOMD`, `ENABLE_REMOTE` + `HAVE_MICROHTTPD`).
  - `in_files` array: renders `*.conf.in` via `jinja2_cmdline` into `*.conf`, then conditionally installs.
  - Global gate: `enable_sysusers`.
- Dependencies: Meson, `conf` feature flags, `jinja2_cmdline`, `sysusersdir`.
- Integration role: Connects feature toggles to which service users/groups exist on target systems.
- Risks: Feature flag mismatches can omit required service users; templating failures block install artifacts.
- Study notes: This file defines provisioning surface area per build profile.

### `sources/base-system/systemd/sysusers.d/systemd-coredump.conf`
- Purpose: Declares service user for coredump handling.
- Important symbols/config: `u! systemd-coredump - "systemd Core Dumper"` (dynamic/default UID selection via `-`).
- Dependencies: Installed only when `ENABLE_COREDUMP` is enabled (per Meson).
- Integration role: Least-privilege identity for `systemd-coredump` runtime.
- Risks: Missing user can prevent service startup or force unintended privilege fallback.
- Study notes: Compare with service unit `User=` expectations elsewhere in source tree.

### `sources/base-system/systemd/sysusers.d/systemd-imds.conf.in`
- Purpose: Template for Instance Metadata service user.
- Important symbols/config: `u! systemd-imds {{SYSTEMD_IMDS_UID}} "systemd Instance Metadata"`.
- Dependencies: Jinja2 substitution; install gated by `ENABLE_IMDS`.
- Integration role: Ensures stable UID for IMDS component when enabled.
- Risks: Incorrect UID assignment may conflict with local policy or existing accounts.
- Study notes: UID is explicit (not `-`), so config provenance matters.

### `sources/base-system/systemd/sysusers.d/systemd-journal.conf.in`
- Purpose: Template for journald access group.
- Important symbols/config: `g systemd-journal {{SYSTEMD_JOURNAL_GID}} -`.
- Dependencies: Jinja2 variable `SYSTEMD_JOURNAL_GID`; always included in `in_files`.
- Integration role: Group-based read/access model for journal data.
- Risks: Wrong GID breaks expected log access controls for members.
- Study notes: Group semantics often tie into ACLs and supplementary group assignment.

### `sources/base-system/systemd/sysusers.d/systemd-network.conf.in`
- Purpose: Template for network management service user.
- Important symbols/config: `u! systemd-network {{SYSTEMD_NETWORK_UID}} "systemd Network Management"`.
- Dependencies: Jinja2 substitution; install gated by `ENABLE_NETWORKD`.
- Integration role: Dedicated identity for `systemd-networkd`.
- Risks: UID conflicts or missing account can disrupt network service startup/permissions.
- Study notes: Explicit UID suggests cross-system determinism needs.

### `sources/base-system/systemd/sysusers.d/systemd-oom.conf`
- Purpose: Declares service user for userspace OOM killer.
- Important symbols/config: `u! systemd-oom - "systemd Userspace OOM Killer"`.
- Dependencies: Installed only when `ENABLE_OOMD` is enabled.
- Integration role: Isolated runtime principal for oomd.
- Risks: Account absence can block oomd or weaken sandbox assumptions.
- Study notes: Uses auto UID allocation (`-`) unlike several templated files.

### `sources/base-system/systemd/sysusers.d/systemd-remote.conf`
- Purpose: Declares user for journal remote ingestion/service.
- Important symbols/config: `u! systemd-journal-remote - "systemd Journal Remote"`.
- Dependencies: Installed when both `ENABLE_REMOTE` and `HAVE_MICROHTTPD` are true.
- Integration role: Runtime identity tied to optional remote journal feature.
- Risks: Conditional dependency on microhttpd means feature packaging must stay aligned.
- Study notes: Good example of multi-flag gating in account provisioning.

### `sources/base-system/systemd/sysusers.d/systemd-resolve.conf.in`
- Purpose: Template for resolver service user.
- Important symbols/config: `u! systemd-resolve {{SYSTEMD_RESOLVE_UID}} "systemd Resolver"`.
- Dependencies: Jinja2 variable and `ENABLE_RESOLVE` gate.
- Integration role: Dedicated principal for `systemd-resolved`.
- Risks: UID mismatch may break filesystem/socket permission expectations.
- Study notes: Explicit UID likely intended for stable interoperability across upgrades.

### `sources/base-system/systemd/sysusers.d/systemd-timesync.conf.in`
- Purpose: Template for time synchronization service user.
- Important symbols/config: `u! systemd-timesync {{SYSTEMD_TIMESYNC_UID}} "systemd Time Synchronization"`.
- Dependencies: Jinja2 variable and `ENABLE_TIMESYNCD` gate.
- Integration role: Service account for timesync daemon isolation.
- Risks: Missing/wrong UID can prevent daemon operation or ownership consistency.
- Study notes: Another explicit-UID service identity; review alongside unit sandbox settings.

