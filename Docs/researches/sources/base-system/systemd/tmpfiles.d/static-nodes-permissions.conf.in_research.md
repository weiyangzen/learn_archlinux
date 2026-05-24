# Research: sources/base-system/systemd/tmpfiles.d/static-nodes-permissions.conf.in

Source group: `group-009176-e2a9ab5ffbb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/tmpfiles.d/20-systemd-osc-context.conf.in`
- **Purpose:** Optionally expose a shell profile drop-in for OSC context support.
- **Important symbols/config:** Jinja gate `LINK_OSC_CONTEXT_DROPIN`; symlink rule `L$` from `{{SHELLPROFILEDIR}}/...` to `{{LIBEXECDIR}}/profile.d/...`.
- **Dependencies:** Build-time template variables; runtime `systemd-tmpfiles`; target script must exist in `LIBEXECDIR`.
- **Integration role:** Bridges packaged profile scripts into shell profile search path during tmpfiles processing.
- **Risks:** If variables resolve unexpectedly, symlink can land in wrong shell profile dir; disabled gate silently omits feature.
- **Study notes:** Track where `LINK_OSC_CONTEXT_DROPIN` and `SHELLPROFILEDIR` are set in Meson/configure.

### FILE: `sources/base-system/systemd/tmpfiles.d/20-systemd-shell-extra.conf.in`
- **Purpose:** Optionally install shell “extra” profile drop-in.
- **Important symbols/config:** `LINK_SHELL_EXTRA_DROPIN`; `L$ {{SHELLPROFILEDIR}}/70-systemd-shell-extra.sh -> {{LIBEXECDIR}}/profile.d/...`.
- **Dependencies:** Same template/render path as other `.conf.in`; relies on shell startup sourcing this directory.
- **Integration role:** Ensures packaged shell helper script is reachable without manual admin symlink.
- **Risks:** Ordering (`70-...`) matters vs other drop-ins; missing target script causes ineffective link behavior.
- **Study notes:** Compare with OSC variant for ordering/feature split.

### FILE: `sources/base-system/systemd/tmpfiles.d/20-systemd-ssh-generator.conf.in`
- **Purpose:** Optional SSH client proxy drop-in link and optional sshd privsep dir creation.
- **Important symbols/config:** `LINK_SSH_PROXY_DROPIN`, `CREATE_SSHDPRIVSEPDIR`; rules `L$ ...ssh_config.d...` and `d {{SSHDPRIVSEPDIR}} 0755`.
- **Dependencies:** SSH config include conventions, libexec-provided config, build flags.
- **Integration role:** Connects systemd SSH generator/proxy outputs to OpenSSH config layout.
- **Risks:** Wrong dir mode/path can break sshd hardening expectations; optional branches may diverge across distros.
- **Study notes:** Verify matching feature toggles in build system (`ENABLE_SSH_PROXY_CONFIG` path).

### FILE: `sources/base-system/systemd/tmpfiles.d/20-systemd-stub.conf.in`
- **Purpose:** Copy systemd-stub/initrd metadata into `/run` so it survives initrd transition.
- **Important symbols/config:** `C` copy rules for `profile`, `os-release`, `boot-secret`; TPM-gated copies under `ENABLE_TPM`.
- **Dependencies:** Requires `/.extra/*` files to be present from initrd/stub chain.
- **Integration role:** Feeds later userspace components trusted boot metadata and optional TPM PCR artifacts.
- **Risks:** Sensitive file `boot-secret` must keep strict mode (`0400`); missing source files lead to absent runtime metadata.
- **Study notes:** Map consumers of `/run/systemd/stub/*` and `/run/systemd/tpm2-*`.

### FILE: `sources/base-system/systemd/tmpfiles.d/20-systemd-userdb.conf.in`
- **Purpose:** Optionally link sshd userdb config drop-in.
- **Important symbols/config:** `LINK_SSHD_USERDB_DROPIN`; `L {{SSHDCONFDIR}}/20-systemd-userdb.conf -> {{LIBEXECDIR}}/sshd_config.d/...`.
- **Dependencies:** OpenSSH server include dir conventions and systemd-provided drop-in file.
- **Integration role:** Wires systemd userdb integration into sshd without editing main config.
- **Risks:** If sshd include dir differs from expectation, config may not be loaded.
- **Study notes:** Cross-check with `ENABLE_SSH_USERDB_CONFIG` gating in `meson.build`.

### FILE: `sources/base-system/systemd/tmpfiles.d/20-systemd-varlink.conf`
- **Purpose:** Establishes `/run/varlink/registry` and default well-known Varlink interface symlinks.
- **Important symbols/config:** `d /run/varlink/registry`; `L` links for `io.systemd.Unit`, `io.systemd.Manager`, `io.systemd.Journal`.
- **Dependencies:** Backing sockets in `/run/systemd/...`; optional Varlink HTTP bridge/users.
- **Integration role:** Service discovery layer for Varlink interfaces at stable names.
- **Risks:** Broken relative symlink targets make interfaces disappear; exposing wrong interfaces can widen attack surface.
- **Study notes:** Comments document preferred registration paths (`Symlinks=` in `.socket` units).

### FILE: `sources/base-system/systemd/tmpfiles.d/README`
- **Purpose:** Directory-level guidance for tmpfiles config.
- **Important symbols/config:** References `tmpfiles.d(5)`, `systemd-tmpfiles(8)`, and `systemd-analyze cat-config tmpfiles.d`.
- **Dependencies:** System documentation/man pages.
- **Integration role:** Operator/developer entrypoint for understanding effective merged config.
- **Risks:** None in runtime behavior (doc only), but stale docs can mislead.
- **Study notes:** Useful first stop when auditing precedence/override behavior.

### FILE: `sources/base-system/systemd/tmpfiles.d/credstore.conf`
- **Purpose:** Creates/normalizes credential store directories and runtime credential dirs.
- **Important symbols/config:** `d /etc/credstore*` with `0700`; `z /run/credstore*` with `0700`.
- **Dependencies:** systemd credential loading features and services that read these paths.
- **Integration role:** Baseline filesystem permissions for secure credential material.
- **Risks:** Mode drift here is high impact (secret disclosure); `/run` entries are volatile and must be recreated each boot.
- **Study notes:** Distinguish `/etc` persistent stores from `/run` transient stores.

### FILE: `sources/base-system/systemd/tmpfiles.d/etc.conf.in`
- **Purpose:** Core `/etc` canonicalization and default config file provisioning.
- **Important symbols/config:** Links `/etc/os-release`, `/etc/mtab`; optional SMACK xattr rule; `C!` provisioning for locale/nsswitch/vconsole/issue/pam.d.
- **Dependencies:** `HAVE_SMACK_RUN_LABEL`, `HAVE_PAM`; Jinja rendering; `/usr/lib/os-release`.
- **Integration role:** Keeps key `/etc` files present/canonical while allowing admin overrides.
- **Risks:** Forced link semantics on critical files (`/etc/mtab`) can conflict with custom setups; provisioning can mask packaging gaps.
- **Study notes:** Review exact `C!` semantics during override troubleshooting.

### FILE: `sources/base-system/systemd/tmpfiles.d/home.conf`
- **Purpose:** Ensures base top-level data dirs exist (`/home`, `/srv`).
- **Important symbols/config:** `Q /home 0755`, `q /srv 0755`.
- **Dependencies:** tmpfiles type semantics (`Q`/`q`) and filesystem capabilities.
- **Integration role:** Boot-time normalization of expected hierarchy.
- **Risks:** On specialized systems, auto-creating these may conflict with alternate mount layouts.
- **Study notes:** Confirm behavior differences between `Q` and `q` in `tmpfiles.d(5)`.

### FILE: `sources/base-system/systemd/tmpfiles.d/journal-nocow.conf`
- **Purpose:** Applies NOCOW attribute to journal directories (Btrfs-focused performance tuning).
- **Important symbols/config:** `h ... +C` for `/var/log/journal`, machine subdir, remote dir.
- **Dependencies:** Filesystem support for `+C` attribute (mainly Btrfs).
- **Integration role:** Improves journal write performance and fragmentation profile.
- **Risks:** Explicitly documented checksum/recovery tradeoff on redundant Btrfs setups.
- **Study notes:** Keep paired with site storage policy; not universally safe to enable.

### FILE: `sources/base-system/systemd/tmpfiles.d/legacy.conf.in`
- **Purpose:** Backward-compat layer for legacy SysV-style paths.
- **Important symbols/config:** `/run/lock` dir, `/var/lock -> ../run/lock`, optional `/var/log/README` symlink via `CREATE_LOG_DIRS`.
- **Dependencies:** `ENABLE_COMPAT_SYSV_INTERFACES` and `CREATE_LOG_DIRS`.
- **Integration role:** Smooths compatibility for older tools/scripts expecting historical paths.
- **Risks:** Legacy path support can hide outdated tooling and delay migration.
- **Study notes:** Useful signal when auditing “legacy-free” hardening efforts.

### FILE: `sources/base-system/systemd/tmpfiles.d/meson.build`
- **Purpose:** Build/install orchestration for tmpfiles snippets (plain and Jinja-rendered).
- **Important symbols/config:** Global gate `ENABLE_TMPFILES`; `files` and `in_files` arrays with feature flags; `custom_target` invoking `jinja2_cmdline`; `subdir('user')`.
- **Dependencies:** Meson `conf` keys, Jinja2 commandline tool, install dirs (`tmpfilesdir`, `sysconfdir`).
- **Integration role:** Determines which tmpfiles policies ship on a given build configuration.
- **Risks:** Mis-set flags silently drop critical snippets; template variable mismatches produce incorrect runtime rules.
- **Study notes:** This is the control plane for all `.conf.in` feature activation.

### FILE: `sources/base-system/systemd/tmpfiles.d/portables.conf`
- **Purpose:** Ensures storage root for portable service images exists.
- **Important symbols/config:** `Q /var/lib/portables 0700`.
- **Dependencies:** Portable services (`systemd-portabled`) and filesystem support.
- **Integration role:** Prepares secure state directory for portable artifacts.
- **Risks:** Too-open permissions would leak image metadata; absent dir breaks portable workflows.
- **Study notes:** Installed only when `ENABLE_PORTABLED` in Meson list.

### FILE: `sources/base-system/systemd/tmpfiles.d/provision.conf`
- **Purpose:** Provision selected config/content from credentials on first boot or when missing.
- **Important symbols/config:** `f^` for motd/issue/hosts/root authorized_keys; `d-` for `/root` and `/root/.ssh` with strict modes.
- **Dependencies:** system credentials (`login.motd`, `network.hosts`, `ssh.authorized_keys.root`), tmpfiles credential-aware operations.
- **Integration role:** Supports image provisioning/immutable base flows without direct file baking.
- **Risks:** Credential injection path is security-sensitive; wrong permissions on `authorized_keys` can block SSH or weaken security.
- **Study notes:** Verify precedence: rules are designed as no-ops if files already exist.

### FILE: `sources/base-system/systemd/tmpfiles.d/root.conf`
- **Purpose:** Normalizes root directory mode/ownership metadata.
- **Important symbols/config:** `z / 555 - - -`.
- **Dependencies:** tmpfiles metadata-fix operation on `/`.
- **Integration role:** Enforces baseline permissions on filesystem root.
- **Risks:** Aggressive root-mode normalization can conflict with nonstandard setups.
- **Study notes:** Confirm why `555` chosen in this tree and distro-specific overrides.

### FILE: `sources/base-system/systemd/tmpfiles.d/static-nodes-permissions.conf.in`
- **Purpose:** Applies permissions/group ownership to static device nodes after `kmod-static-nodes`.
- **Important symbols/config:** Multiple `z /dev/...` lines; templated `{{DEV_KVM_MODE}}` for KVM-related nodes.
- **Dependencies:** Device node presence, matching udev policy (`50-udev-default.rules`), Jinja variable resolution.
- **Integration role:** Aligns static-node permissions with dynamic udev defaults.
- **Risks:** Incorrect device modes/groups directly affect privilege boundaries (audio/disk/kvm/tun/fuse/vfio).
- **Study notes:** Critical for virtualization and container host usability/security balance.

### FILE: `sources/base-system/systemd/tmpfiles.d/systemd-network.conf`
- **Purpose:** Creates runtime/state dirs for `systemd-networkd`.
- **Important symbols/config:** `d$` directories under `/run/systemd/netif/*` and `/var/lib/systemd/network` owned by `systemd-network`.
- **Dependencies:** Existence of `systemd-network` user/group; networkd enabled.
- **Integration role:** Required writable paths for links/leases/state persistence.
- **Risks:** Ownership mismatches can break DHCP lease handling or interface state tracking.
- **Study notes:** Installed only with `ENABLE_NETWORKD`.

### FILE: `sources/base-system/systemd/tmpfiles.d/systemd-nologin.conf`
- **Purpose:** Creates boot-time `/run/nologin` message to block unprivileged logins until ready.
- **Important symbols/config:** `f+! /run/nologin ... "System is booting up..."`.
- **Dependencies:** PAM stack with `pam_nologin`, `systemd-user-sessions.service`.
- **Integration role:** Part of boot/login gating sequence.
- **Risks:** If not removed later by session service, users remain locked out.
- **Study notes:** Behavior tied to PAM presence (`HAVE_PAM` in build install list).

### FILE: `sources/base-system/systemd/tmpfiles.d/systemd-nspawn.conf`
- **Purpose:** Prepares nspawn machine storage and cleans stale ephemeral snapshots; optional host socket links.
- **Important symbols/config:** `Q /var/lib/machines`; boot cleanup `R!` on `.#*`; optional symlinks `L?` to `/run/host/*`.
- **Dependencies:** systemd-nspawn/machined workflows; potential host-mounted namespace resource sockets.
- **Integration role:** Keeps machine image area sane and integrates container host helper sockets.
- **Risks:** Cleanup rules must stay narrowly scoped to avoid deleting unrelated files.
- **Study notes:** Comments explain why cleanup differs in root dir vs machine dir.

### FILE: `sources/base-system/systemd/tmpfiles.d/systemd-pstore.conf`
- **Purpose:** Supports pstore archival service by ensuring storage dir; documents optional kernel parameter toggles.
- **Important symbols/config:** `d /var/lib/systemd/pstore ... 14d`; commented `w-` writes for kernel params.
- **Dependencies:** `systemd-pstore.service`, kernel pstore support, optional kdump interplay.
- **Integration role:** Persists crash logs off pstore at boot and manages retention.
- **Risks:** Enabling `crash_kexec_post_notifiers` can impact kdump reliability (explicitly documented).
- **Study notes:** Mostly operational guidance; active rules are minimal by default.

### FILE: `sources/base-system/systemd/tmpfiles.d/systemd-resolve.conf`
- **Purpose:** Forces canonical `/etc/resolv.conf` symlink to systemd-resolved stub.
- **Important symbols/config:** `L! /etc/resolv.conf -> ../run/systemd/resolve/stub-resolv.conf`.
- **Dependencies:** `systemd-resolved` runtime stub file and resolver integration.
- **Integration role:** Central DNS resolver wiring for systems using resolved.
- **Risks:** Can conflict with other resolv.conf managers (NetworkManager, resolvconf, custom static file).
- **Study notes:** Installed only when `ENABLE_RESOLVE`.

### FILE: `sources/base-system/systemd/tmpfiles.d/systemd-tmp.conf`
- **Purpose:** Cleanup policy for private tmp namespaces and orphaned coredump temp files.
- **Important symbols/config:** Exclusions `x/X` for active PrivateTmp mountpoints; boot removals `R!`; coredump orphan cleanup `r!`.
- **Dependencies:** Services using `PrivateTmp=yes`, systemd-coredump behavior.
- **Integration role:** Prevents tmp pollution while avoiding active namespace damage.
- **Risks:** Over-broad patterns could delete needed files; exclusion logic is safety-critical.
- **Study notes:** Good example of balancing cleanup with namespace isolation.

### FILE: `sources/base-system/systemd/tmpfiles.d/systemd.conf.in`
- **Purpose:** Core runtime/state directory, journal permissions/ACLs, and key systemd paths.
- **Important symbols/config:** `ENABLE_UTMP`, `HAVE_ACL`, `ENABLE_ADM_GROUP`, `ENABLE_WHEEL_GROUP`; many `d`, `z/Z`, `a+/A+` rules; retention on coredump dir (`2w`).
- **Dependencies:** System users/groups (`systemd-journal`, optional `adm`/`wheel`), ACL support, Jinja config.
- **Integration role:** Foundational tmpfiles policy for systemd runtime and journal accessibility model.
- **Risks:** Misconfigured ACL branches alter log visibility; journal perms are security-sensitive; ephemeral-trees cleanup relies on lock semantics.
- **Study notes:** Highest-impact file in this set; inspect rendered output per build flavor.

### FILE: `sources/base-system/systemd/tmpfiles.d/tmp.conf`
- **Purpose:** Age-based cleanup policy for shared temp dirs.
- **Important symbols/config:** `q /tmp ... 10d`, `q /var/tmp ... 30d`.
- **Dependencies:** systemd-tmpfiles periodic/boot cleanup execution.
- **Integration role:** Default hygiene policy with easy override granularity.
- **Risks:** Too-aggressive retention can break apps expecting long-lived temp files.
- **Study notes:** Classic override target for distro/site policy tuning.

### FILE: `sources/base-system/systemd/tmpfiles.d/var.conf.in`
- **Purpose:** Baseline `/var` hierarchy creation and compatibility link for `/var/run`.
- **Important symbols/config:** `q /var`, `L /var/run -> ../run`, dirs for log/cache/lib/spool; optional utmp files.
- **Dependencies:** `ENABLE_UTMP`; Jinja rendering.
- **Integration role:** Ensures expected mutable hierarchy exists early with standard modes.
- **Risks:** `/var/run` symlink conflicts on nonstandard roots; utmp file ownership must match user/group database.
- **Study notes:** Pairs with `etc.conf.in` and `systemd.conf.in` for core FHS normalization.

### FILE: `sources/base-system/systemd/tmpfiles.d/x11.conf`
- **Purpose:** Creates protected X11 socket dirs in `/tmp` and removes stale X lock files.
- **Important symbols/config:** `D! /tmp/.X11-unix`, `.ICE-unix`, `.XIM-unix`, `.font-unix`; `r! /tmp/.X[0-9]*-lock`.
- **Dependencies:** X11 runtime conventions and tmpfiles boot processing.
- **Integration role:** Prevents startup races/DoS around shared X socket directories.
- **Risks:** Incorrect modes could allow socket hijacking or break X clients.
- **Study notes:** Security-sensitive historical hardening pattern for multi-user systems.

