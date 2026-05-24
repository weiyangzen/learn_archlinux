# Research: sources/base-system/systemd/man/systemd-quotacheck@.service.xml

Source group: `group-008450-ce22a2d0bb61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/man/systemd-nspawn.xml`
- **Purpose**: Primary man page for `systemd-nspawn(1)`, covering lightweight container execution (single command or full OS boot) with namespace/isolation, image/directory roots, networking, mounts, security, resource control, credentials, and service integration.
- **Important symbols/config**:
  - Invocation modes: default command-as-PID1, `--as-pid2`, `--boot`.
  - Root source: `--directory=`, `--image=`, `--mstack=`, `--oci-bundle=`, `--template=`, `--ephemeral`, `--volatile=`.
  - Identity/isolation: `--machine=`, `--hostname=`, `--private-users=*`, `--private-users-ownership=*`, `-U`.
  - Networking: `--private-network`, `--network-veth`, `--network-bridge`, `--network-zone`, `--port=`.
  - Security knobs: capability allow/drop/ambient, `--no-new-privileges`, syscall/address-family filters, SELinux context options.
  - Integrations: `.nspawn` settings files (`--settings=` precedence modes), credential passing, journal linking/forwarding.
- **Dependencies/integration role**:
  - Integrated with `systemd-machined`, `machinectl`, `systemd-nspawn@.service`.
  - Uses/mentions `systemd-mountfsd.service` and `systemd-nsresourced.service` for unprivileged paths.
  - Pulls policy/config semantics from many systemd manuals (`systemd.exec`, `systemd.image-policy`, `systemd.nspawn`, etc.).
- **Risks/footguns**:
  - Explicit warning: container sandbox is bypassable without user namespaces; untrusted code must use `--private-users=`.
  - Precedence complexity (`CLI` vs `.nspawn`, plus `override`/`trusted`) can silently change security posture.
  - Some options are mutually exclusive and some defaults differ between interactive and template-unit execution.
  - `--pipe`/FD passing and writeable binds can expose host attack surface if payload is untrusted.
- **Study notes**:
  - Treat this as a “policy surface map” for nspawn, not just CLI docs.
  - For secure defaults, study together with `systemd.nspawn(5)` and service template defaults.

## `sources/base-system/systemd/man/systemd-nsresourced.service.xml`
- **Purpose**: Documents `systemd-nsresourced`, a Varlink service that allocates transient UID/GID ranges and delegates namespace-related resources for unprivileged container/sandbox workflows.
- **Important symbols/config**:
  - Service/API name: `io.systemd.NamespaceResource` (Varlink).
  - Supports transient ranges (size 1 or 65536), delegated ranges (up to 16 × 65536), identity mappings, foreign range mapping.
  - Describes BPF-LSM write restrictions for transient ranges.
- **Dependencies/integration role**:
  - Consumed by unprivileged `systemd-nspawn`, `systemd-dissect`, and unprivileged `RootImage=` flows.
  - Exposes allocated ranges through system user/group lookup API (Varlink/NSS integration).
- **Risks/footguns**:
  - Transient allocation semantics mean persistence assumptions are unsafe.
  - Identity-mapped users bypass BPF-LSM write restrictions; security model differs materially.
- **Study notes**:
  - Read alongside `systemd-nspawn` user-namespace options to understand managed-mode behavior and nested namespace delegation.

## `sources/base-system/systemd/man/systemd-oomd.service.xml`
- **Purpose**: Man page for userspace OOM daemon (`systemd-oomd`) that preempts kernel OOM by monitoring cgroup-v2 + PSI and killing selected cgroups.
- **Important symbols/config**:
  - Unit-level triggers: `ManagedOOMSwap=` and `ManagedOOMMemoryPressure=` (in resource-control).
  - Kill eligibility constraints: descendants only, plus leaf cgroups or `memory.oom.group=1`.
  - Runtime option: `--dry-run`; signal support: `SIGHUP` reload.
- **Dependencies/integration role**:
  - Requires unified cgroup v2 and memory accounting (`DefaultMemoryAccounting=true` recommended).
  - Requires kernel PSI support (Linux ≥4.20).
  - Interfaces via `oomd.conf`, `oomctl`, D-Bus (`org.freedesktop.oom1`).
- **Risks/footguns**:
  - Without swap, responsiveness degrades and behavior gets abrupt.
  - Monitoring high-level user slices can over-kill broad workloads if processes are co-located in same scope.
- **Study notes**:
  - Key operational document for choosing where to enable OOM policies (root slice vs lower slices) and tuning thresholds.

## `sources/base-system/systemd/man/systemd-path.xml`
- **Purpose**: CLI utility docs for querying canonical system/user path variables from systemd’s file hierarchy model.
- **Important symbols/config**:
  - Prints all known paths with no args; prints selected path variables with names.
  - `search-*` variables return colon-separated path lists.
  - Option: `--suffix=`.
- **Dependencies/integration role**:
  - References `file-hierarchy(7)` definitions.
  - Useful for scripts/tools that need manager-style path constants.
- **Risks/footguns**:
  - Environment-sensitive output: computed from caller env, not necessarily system/user manager env.
- **Study notes**:
  - Best treated as a diagnostics/introspection utility for path resolution assumptions.

## `sources/base-system/systemd/man/systemd-pcrlock.xml`
- **Purpose**: Experimental TPM2 policy tooling docs for analyzing measured boot event logs, predicting PCR states, and generating/updating NV-index-backed access policies.
- **Important symbols/config**:
  - Core verbs: `log`, `cel`, `list-components`, `predict`, `make-policy`, `remove-policy`, `is-supported`.
  - Many `lock-*`/`unlock-*` verbs generate component `.pcrlock` files from firmware, SecureBoot, GPT, UKI/PE, machine-id, fs identity, cmdline/initrd, raw input.
  - Central files: `/var/lib/systemd/pcrlock.json`, component dirs under `/etc|run|var/lib|usr*/pcrlock.d/`.
  - Key options: `--pcr=`, `--components=`, `--location=`, `--nv-index=`, `--recovery-pin=`, `--policy=`, `--entry-token=`.
- **Dependencies/integration role**:
  - Depends on TPM2 features (`PolicyAuthorizeNV`, SHA-256), firmware+userspace event logs, and systemd measured-boot stack.
  - Integrates with `systemd-cryptenroll`, `systemd-repart`, `systemd-stub`, `bootctl`.
- **Risks/footguns**:
  - Firmware/config/boot changes can invalidate policy; lock/unlock workflow must surround updates.
  - Incomplete/mismatched event recognition intentionally suppresses predictions for safety.
  - Explicitly marked experimental; interface/behavior can evolve.
- **Study notes**:
  - This is a policy lifecycle tool, not just a checker; understand `make-policy` update semantics and recovery PIN model.

## `sources/base-system/systemd/man/systemd-pcrphase.service.xml`
- **Purpose**: Documents services and helper (`systemd-pcrextend`) that measure boot phases and system identity into TPM PCRs/NvPCRs.
- **Important symbols/config**:
  - Boot-phase markers into PCR 11: `enter-initrd`, `leave-initrd`, `sysinit`, `ready`, `shutdown`, `final`.
  - Identity measurements: machine-id and filesystem identity into PCR 15; product UUID into NvPCR `hardware`.
  - CLI options for helper: `--bank=`, `--pcr=`, `--nvpcr=`, `--machine-id`, `--product-id`, `--file-system=`, `--event-type=`.
  - Event log file: `/run/log/systemd/tpm2-measure.log` (JSON-SEQ/CEL-like).
- **Dependencies/integration role**:
  - Requires UKI flow with `systemd-stub`; otherwise services no-op.
  - Auto-pulled for root/`/var` via `systemd-gpt-auto-generator`; extra mounts via `x-systemd.pcrfs` in `fstab`.
- **Risks/footguns**:
  - Policy binding to phase paths can lock secrets to narrow lifecycle windows; mis-scoping can break access.
  - Consistent quoting needs file-lock handling on measurement log.
- **Study notes**:
  - Pair with `systemd-measure` and TPM policy docs to precompute/verify expected PCR values per phase path.

## `sources/base-system/systemd/man/systemd-portabled.service.xml`
- **Purpose**: Service docs for `systemd-portabled`, manager for attaching/detaching/inspecting portable service images.
- **Important symbols/config**:
  - D-Bus API reference: `org.freedesktop.portable1`.
  - User-facing control path is primarily `portablectl`.
- **Dependencies/integration role**:
  - Sits as backend daemon for portable service lifecycle operations.
- **Risks/footguns**:
  - Minimal page; operational/security details must come from portable-services concept docs and `portablectl` docs.
- **Study notes**:
  - Treat this as an API/service entry point reference, not full behavior spec.

## `sources/base-system/systemd/man/systemd-poweroff.service.xml`
- **Purpose**: Describes shutdown path services (`poweroff/halt/reboot/kexec`) and `systemd-shutdown` final-stage logic.
- **Important symbols/config**:
  - Target bindings: `poweroff.target`, `halt.target`, `reboot.target`, `kexec.target`.
  - Final binary: `/usr/lib/systemd/systemd-shutdown`.
  - Late hooks: executables in `/usr/lib/systemd/system-shutdown/` with action argument.
- **Dependencies/integration role**:
  - Implements PID1 handoff for safe shutdown after library/package changes.
  - Hook scripts run after most services/mounts are gone.
- **Risks/footguns**:
  - `system-shutdown` hooks run in constrained environment; relying on `/var` or network/service stack is unsafe.
  - Units should not be invoked directly; use `systemctl poweroff|reboot|...`.
- **Study notes**:
  - Important for last-phase customization and understanding why shutdown logic is out-of-process from PID1.

## `sources/base-system/systemd/man/systemd-pstore.service.xml`
- **Purpose**: Documents archival service for kernel pstore crash/panic records to journal and optionally persistent storage.
- **Important symbols/config**:
  - Processor binary: `systemd-pstore`; config: `/etc/systemd/pstore.conf` (+ drop-ins).
  - Source: `/sys/fs/pstore/`; optional archive dir: `/var/lib/systemd/pstore/`.
  - Disable path: `Storage=none`.
- **Dependencies/integration role**:
  - Complements kernel pstore backends (ERST, EFI vars, etc.); independent of `kdump`.
  - Mentions tmpfiles-managed kernel params for what gets written to pstore.
- **Risks/footguns**:
  - Small backend capacity can quickly fill; failure to extract can lose later crash data.
  - Cloud/network dump paths may fail; local pstore may still survive reboot and be the only evidence.
- **Study notes**:
  - Useful in post-mortem strategy design where kdump reliability is uncertain.

## `sources/base-system/systemd/man/systemd-pty-forward.xml`
- **Purpose**: Utility docs for running a command while temporarily altering terminal background/title, with PTY forwarding behavior controls.
- **Important symbols/config**:
  - `--background=`, `--title=`, `--quiet/-q`, `--read-only`.
  - Focused wrapper around command execution in terminal context.
- **Dependencies/integration role**:
  - Terminal UX helper; conceptually related to console features also exposed in `systemd-nspawn`.
- **Risks/footguns**:
  - Cosmetic/interaction tool; principal risk is confusion if terminal state changes are unexpected.
- **Study notes**:
  - Small, focused command; likely intended for operator UX and container/session differentiation.

## `sources/base-system/systemd/man/systemd-quotacheck@.service.xml`
- **Purpose**: Documents quota-check boot services (`systemd-quotacheck@.service`, root variant) and helper binary.
- **Important symbols/config**:
  - Kernel cmdline knob: `quotacheck.mode=auto|force|skip`.
  - Credential equivalent: `quotacheck.mode` via systemd credential import/load/set mechanisms.
- **Dependencies/integration role**:
  - Pulled in only when at least one filesystem has quotas enabled.
  - Runs after needed filesystems are mounted.
- **Risks/footguns**:
  - `force` can increase boot-time overhead; `skip` can bypass necessary consistency checks.
  - Credential + kernel cmdline interactions matter for fleet policy overrides.
- **Study notes**:
  - Good example of systemd’s “kernel cmdline <-> credential” control parity for early-boot behavior.

## `sources/base-system/systemd/man/systemd-random-seed.service.xml`
- **Purpose**: Service docs for loading/saving OS random seed between boots.
- **Important symbols/config**:
  - Seed file: `/var/lib/systemd/random-seed`.
  - Env control: `SYSTEMD_RANDOM_SEED_CREDIT` (`false|true|force`) for entropy crediting behavior.
- **Dependencies/integration role**:
  - Runs relatively late (after `/var`), so does not solve very-early-boot entropy needs.
  - Recommends bootloader-seeded entropy path (`systemd-boot`/`bootctl random-seed`) for earliest stage.
- **Risks/footguns**:
  - Replicated images with same seed can produce predictable randomness; requires image hygiene.
  - Enabling entropy crediting without proper uniqueness checks can weaken security.
- **Study notes**:
  - Key operational security note for image builders and immutable-image pipelines.

## `sources/base-system/systemd/man/systemd-remount-fs.service.xml`
- **Purpose**: Early boot service that remounts root, `/usr`, and kernel API filesystems with configured options from `fstab`/GPT metadata.
- **Important symbols/config**:
  - Applies only to `/`, `/usr`, and API FS (`/proc`, `/sys`, `/dev`), not general mounts.
  - Can be pulled by `systemd-fstab-generator` and/or `systemd-gpt-auto-generator`.
- **Dependencies/integration role**:
  - Bridges pre-mounted filesystems (kernel/initrd/container/manager pre-mounts) to final configured mount options.
  - Indirectly affected by generator-related kernel cmdline knobs (`fstab=`, `systemd.gpt_auto`, etc.).
- **Risks/footguns**:
  - If generators are disabled, expected remount behavior may disappear.
  - Misconfigured root/API mount options can affect core system behavior early.
- **Study notes**:
  - Essential when debugging why effective root/API mount flags differ between initrd and steady state.

