# Research: sources/multimedia/pipewire/src/modules/module-rt/20-pw-defaults.conf.in

Source group: `group-025643-2f676882d15d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/pipewire/src/modules/module-rt/20-pw-defaults.conf.in`

**Purpose**
- Template for a PAM `limits.d` rule that sets a default `memlock` limit for all PAM-authenticated users, to help PipeWire audio buffer locking work reliably.

**Important symbols / configuration**
- `* - memlock @PAM_MEMLOCK@`
- `@PAM_MEMLOCK@` is substituted at build/install time (from Meson option `pam-memlock-default`).

**Dependencies**
- PAM limits processing (`/etc/security/limits.d`).
- Effective only for sessions that pass through PAM login flow.
- Assumes kernel/systemd defaults may be insufficient on older systems.

**Integration role**
- Acts as a broad fallback policy (all PAM users), separate from PipeWire-specific group matching.
- Comments indicate it is intended mainly for older environments; modern Linux 5.16+ or systemd v253+ already default to `memlock=8192`, reducing need for this file.

**Risks / caveats**
- Broad scope (`*`) can affect all interactive users.
- Raises locked-memory allowance, with potential resource-abuse/OOM side effects (explicitly discussed in comments).
- No effect on system daemons that bypass PAM.

**Study notes**
- This is a distribution policy lever, not PipeWire runtime logic.
- Read alongside `pam-defaults-install` in Meson to understand when distros should ship it.

---

### FILE: `sources/multimedia/pipewire/src/modules/module-rt/25-pw-rlimits.conf.in`

**Purpose**
- Template for PipeWire RT-related rlimit rules (`rtprio`, `nice`, `memlock`) for users matching a configured selector/group.

**Important symbols / configuration**
- `@MATCH@ - rtprio @RTPRIO@`
- `@MATCH@ - nice @NICE@`
- `@MATCH@ - memlock @MEMLOCK@`
- Placeholders are filled from Meson options (`rlimits-match`, `rlimits-rtprio`, `rlimits-nice`, `rlimits-memlock`).

**Dependencies**
- PAM limits (`limits.d`).
- Distribution/user must create/populate the group or match target.
- PipeWire can fall back to RTKit over D-Bus if rlimits are unavailable.

**Integration role**
- Provides targeted privilege settings for low-latency audio scheduling and memory locking.
- More scoped than the global PAM-defaults file.

**Risks / caveats**
- If `@MATCH@` never matches, config is inert.
- Overly permissive values can increase scheduling/resource abuse potential.
- Operational dependency on correct group management by distro/admin.

**Study notes**
- This is the primary explicit PipeWire module-rt limits policy file; fallback path (RTKit) reduces hard failure risk.

---

### FILE: `sources/multimedia/pipewire/src/modules/module-rt/meson.build`

**Purpose**
- Build/install logic generating the two `limits.d` files from templates and Meson options, with install toggles and build summaries.

**Important symbols / configuration**
- `rlimits_install = get_option('rlimits-install')`
- `pam_defaults_install = get_option('pam-defaults-install')`
- Substitutions:
  - Rlimits: `MATCH`, `RTPRIO`, `NICE`, `MEMLOCK`
  - PAM defaults: `PAM_MEMLOCK`
- `configure_file(...)` installs to: `sysconfdir/security/limits.d`.
- `summary(...)` reports whether each config is installed.

**Dependencies**
- Meson option system and `configuration_data()`.
- Target system convention for PAM limits path (`/etc/security/limits.d` via `sysconfdir`).
- Upstream lifecycle note tied to Linux kernel/systemd baseline.

**Integration role**
- Central switchboard deciding whether distro builds ship:
  1. targeted PipeWire rlimits config,
  2. global PAM memlock fallback config.
- Encodes project migration intent: remove PAM-defaults path once pre-5.16 kernels are EOL (comment says projected Dec 2026).

**Risks / caveats**
- Mis-set Meson options can silently disable needed limits or install overly broad ones.
- Distribution packaging choices here directly affect runtime RT behavior and memlock reliability.

**Study notes**
- Key place to inspect for distro-specific behavior differences.
- The summary strings are useful for build-time verification of policy choices.

