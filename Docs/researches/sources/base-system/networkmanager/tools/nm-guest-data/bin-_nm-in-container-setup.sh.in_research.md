# Research: sources/base-system/networkmanager/tools/nm-guest-data/bin-_nm-in-container-setup.sh.in

Source group: `group-004159-d78ababdfa32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/tools/nm-guest-data/.gitignore`
- Purpose: Ignore generated local artifacts from container tooling.
- Important symbols/configuration: `/data-*`, `/containerfile`.
- Dependencies: Git ignore behavior only.
- Integration role: Keeps ephemeral build/runtime files out of VCS during `nm-in-container` workflows.
- Risks: Broad `data-*` pattern may hide unintentionally named files.
- Study notes: Check where `data-*` is produced to confirm naming is intentional.

### `sources/base-system/networkmanager/tools/nm-guest-data/README.md`
- Purpose: Entry doc for running NetworkManager in privileged container or VM for development/testing.
- Important symbols/configuration: Mentions `nm-in-container`, `nm-in-vm`, `/etc/motd`, bash history hints.
- Dependencies: Podman/VM setup and helper scripts.
- Integration role: Human-facing onboarding for this guest-data bundle.
- Risks: Minimal detail; users must inspect script help and MOTD for full behavior.
- Study notes: Treat README as a pointer; operational specifics live in scripts/config templates.

### `sources/base-system/networkmanager/tools/nm-guest-data/bin-_nm-in-container-setup.sh.in`
- Purpose: One-time sysfs mount workaround so `ip -netns ...` can function in container.
- Important symbols/configuration: Checks `/tmp/sys2`; mounts `sysfs` with `--make-private`.
- Dependencies: `mount`, kernel namespace behavior, privileged container.
- Integration role: Early boot/setup prerequisite for namespace-based test networking.
- Risks: Never cleans up mount by design; assumes privileged context and writable `/sys`.
- Study notes: Linked Podman issue explains why duplicate sysfs mount is needed.

### `sources/base-system/networkmanager/tools/nm-guest-data/bin-nm-deploy.sh.in`
- Purpose: Deploy rebuilt NetworkManager into guest and restart service.
- Important symbols/configuration: `meson install -C build`, `systemctl daemon-reload`, restart NM service.
- Dependencies: Meson build tree at `/NetworkManager/build`, systemd.
- Integration role: Fast inner-loop deploy command after code changes.
- Risks: Overwrites system NetworkManager in guest; no validation/rollback.
- Study notes: Used from shell history as standard rebuild/restart path.

### `sources/base-system/networkmanager/tools/nm-guest-data/bin-nm-env-prepare.sh.in`
- Purpose: Create/cleanup reproducible network test topology (netns + veth + DHCP/RA/PPPoE services).
- Important symbols/configuration: Functions `do_setup`, `do_cleanup`, `do_redo`; args `--idx`, `--prefix`, `--peer-prefix`; default prefixes (`net`, derived `d_*`).
- Dependencies: `iproute2`, `dnsmasq`, `radvd`, `pppoe-server`, `pkill`, `logger`.
- Integration role: Core environment provisioning tool used by MOTD instructions and CI test flows.
- Risks: Requires elevated network capabilities; stale PID/state files possible; PPPoE noted as limited in rootless containers (`/dev/ppp` inaccessible).
- Study notes: Device naming convention is coordinated with NM config (`net*` managed, `d_*` unmanaged).

### `sources/base-system/networkmanager/tools/nm-guest-data/etc-bashrc-motd.my.in`
- Purpose: Show MOTD once per shell session.
- Important symbols/configuration: `SHOW_MOTD` gate, then `export SHOW_MOTD=0`.
- Dependencies: `/etc/motd`.
- Integration role: Reduces repeated noise while keeping initial usage hints visible.
- Risks: Behavior depends on inherited env; non-interactive shells may still source this depending on profile setup.
- Study notes: Simple UX helper tied to onboarding flow.

### `sources/base-system/networkmanager/tools/nm-guest-data/etc-bashrc.my.in`
- Purpose: Developer shell customization for NM debugging/testing.
- Important symbols/configuration: Aliases (`n`, `l`), env (`G_DEBUG=fatal-warnings`, `NMCI_DEBUG=1`), helper funcs (`Clean`, `Journald-clear`, `nm_run_gdb`, `nm_run_normal`), git prompt PS1.
- Dependencies: `ninja`, `systemctl`, `gdb`, `tee`, git prompt script.
- Integration role: Standardizes interactive workflows inside guest.
- Risks: `Clean` can remove runtime state aggressively; `Cat-Timestamp` prints constant timestamp (likely placeholder-style output).
- Study notes: Complements seeded bash history to steer common debug commands.

### `sources/base-system/networkmanager/tools/nm-guest-data/etc-motd-container.in`
- Purpose: Container-specific usage guidance for NM development guest.
- Important symbols/configuration: `{{BASEDIR_NM}}` placeholder, `nm-env-prepare.sh` instructions, coredump `core_pattern` workaround, deploy/restart guidance.
- Dependencies: Systemd/coredumpctl behavior, sudo access for `/proc/sys/kernel/core_pattern`.
- Integration role: Primary in-guest operator playbook for container mode.
- Risks: `core_pattern` changes are host-global and easy to forget reverting.
- Study notes: Explicitly documents container namespace limitations for coredumps.

### `sources/base-system/networkmanager/tools/nm-guest-data/etc-motd-vm.in`
- Purpose: VM-specific MOTD instructions for same NM development flow.
- Important symbols/configuration: `{{BASEDIR_NM}}`, interface setup/test commands, deploy/restart hints.
- Dependencies: VM guest with systemd and toolchain.
- Integration role: Variant of onboarding text without container-only coredump caveat.
- Risks: Same “overwrite system NM” caution applies.
- Study notes: Compare with container MOTD to understand mode-specific constraints.

### `sources/base-system/networkmanager/tools/nm-guest-data/etc-rc.local.in`
- Purpose: Guest boot-time initialization.
- Important symbols/configuration: Runs `/_nm-in-container-setup.sh`; rewrites `/etc/resolv.conf` with `8.8.8.8`.
- Dependencies: rc.local execution enabled, script path present.
- Integration role: Ensures namespace workaround and deterministic DNS resolver baseline.
- Risks: Clobbers resolver config; may conflict with DHCP/systemd-resolved policies.
- Study notes: Boot-time DNS forcing is likely for predictable test behavior.

### `sources/base-system/networkmanager/tools/nm-guest-data/home-bash_history.in`
- Purpose: Seeded command history with common NM dev/test operations.
- Important symbols/configuration: Rebuild/install commands, `nm-env-prepare`, `nmcli`, `behave` scenarios, gdb/systemctl patterns.
- Dependencies: Commands referenced must exist in guest.
- Integration role: Speeds discovery of known-good workflows.
- Risks: Historical commands can become stale or misleading as tooling evolves.
- Study notes: Good source to infer intended day-to-day developer loop.

### `sources/base-system/networkmanager/tools/nm-guest-data/home-behaverc.in`
- Purpose: Configure Behave formatter alias.
- Important symbols/configuration: `[behave.formatters] html = behave_html_formatter:HTMLFormatter`.
- Dependencies: `behave_html_formatter` Python package/module.
- Integration role: Enables HTML test reporting for BDD scenarios.
- Risks: Missing formatter dependency breaks HTML output path.
- Study notes: Matches bash history usage of `behave -f html`.

### `sources/base-system/networkmanager/tools/nm-guest-data/home-gdb_history.in`
- Purpose: Seed minimal GDB command history.
- Important symbols/configuration: `run`, `run --debug ... | tee /tmp/nm-log.txt`.
- Dependencies: GDB runtime behavior.
- Integration role: Nudges debugging sessions toward logging patterns used elsewhere.
- Risks: Piping in `run` line may not match all GDB usage contexts.
- Study notes: Small convenience artifact, not core logic.

### `sources/base-system/networkmanager/tools/nm-guest-data/home-gdbinit.in`
- Purpose: Persist GDB history across sessions.
- Important symbols/configuration: `set history save`, `set history filename ~/.gdb_history`.
- Dependencies: GDB init loading.
- Integration role: Improves iterative debugging ergonomics in guest.
- Risks: Low; writes history to home dir.
- Study notes: Works with seeded `.gdb_history` template.

### `sources/base-system/networkmanager/tools/nm-guest-data/nm-90-my.conf.in`
- Purpose: Opinionated NetworkManager runtime config for test guest.
- Important symbols/configuration: `no-auto-default=*`, debug `RLIMIT_CORE,fatal-warnings`, logging `TRACE`/`ALL`, device match blocks controlling managed/unmanaged interfaces.
- Dependencies: NetworkManager keyfile config parsing and match-device semantics.
- Integration role: Aligns NM behavior with synthetic interfaces from `nm-env-prepare.sh` and debugging needs.
- Risks: TRACE/ALL logging is noisy and expensive; aggressive debug settings unsuitable for production.
- Study notes: Interface policy is central: `d_*` and `host_net` unmanaged, `net*`/`eth*` managed.

### `sources/base-system/networkmanager/tools/nm-guest-data/nm-95-user.conf.in`
- Purpose: Reserved user override layer (currently empty).
- Important symbols/configuration: None.
- Dependencies: NM config include ordering by filename.
- Integration role: Late-order hook for ad hoc user customization without editing baseline config.
- Risks: Empty by default; behavior depends on external population.
- Study notes: Filename suggests precedence after `nm-90-my.conf`.

### `sources/base-system/networkmanager/tools/nm-guest-data/systemd-10-host-net.link.in`
- Purpose: Force stable name `host_net` for `virtio_net` interfaces.
- Important symbols/configuration: `[Match] Driver=virtio_net`; `[Link] NamePolicy=` and `Name=host_net`.
- Dependencies: systemd-udevd `.link` processing.
- Integration role: Provides deterministic interface name used by DHCP host service and NM unmanaged rule.
- Risks: Broad driver match may collide if multiple virtio NICs exist.
- Study notes: Must stay consistent with `systemd-dhcp-host.service` and `nm-90-my.conf`.

### `sources/base-system/networkmanager/tools/nm-guest-data/systemd-20-nm.override.in`
- Purpose: Service override for NetworkManager debugging in container.
- Important symbols/configuration: `Environment=G_DEBUG=fatal-warnings`, `Environment=NM_OBFUSCATE_PTR=0`.
- Dependencies: systemd drop-in mechanism for `NetworkManager.service`.
- Integration role: Enforces deterministic debug-friendly env at service start.
- Risks: Disabling pointer obfuscation can expose addresses in logs.
- Study notes: Complements shell-level debug env but applies to daemon service context.

### `sources/base-system/networkmanager/tools/nm-guest-data/systemd-dhcp-host.service.in`
- Purpose: Run `dhclient` on `host_net` to provide host connectivity in guest.
- Important symbols/configuration: `ExecStart=dhclient -d host_net`, `ExecStop=dhclient -r host_net`, restart policy.
- Dependencies: `dhclient`, `host_net` interface availability, systemd.
- Integration role: Boot-time connectivity helper independent of NM-managed test interfaces.
- Risks: Potential race if `host_net` not ready by `network.target`; could conflict with other DHCP management paths.
- Study notes: Design matches explicit unmanaged `host_net` policy in NM config.

