# Research: sources/base-system/networkmanager/contrib/scripts/test-create-many-device-setup.sh

Source group: `group-003895-96f1cd0315f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/contrib/scripts/NM-log`
- Purpose: interactive NetworkManager log viewer that auto-selects journal vs stdin/files and colorizes key log classes.
- Important symbols/config: `NM-show-journal`, `NM-colorize`, `NM-log`; env flags `NM_LOG_NO_COLOR`, `NM_LOG_GREP`; `-h <term>` builds grep OR filters.
- Dependencies: `systemctl`, `journalctl`, `sed`, `grep`, `less`, `/bin/cat`.
- Integration role: developer troubleshooting helper for NM service startup/runtime logs.
- Risks: heavy multi-`grep` pipeline is fragile/slow; regex-based highlighting can miss new log formats; relies on `NetworkManager` systemd unit presence.

### `sources/base-system/networkmanager/contrib/scripts/anonymize-logs.py`
- Purpose: anonymizes hostnames, MACs, and IPs in NM logs before sharing.
- Important symbols/config: global substitution maps (`hosts_sub`, `macs_sub`, `ips_sub`), options `--show-*`, `--hide-private-ips`, extra `--domain/--hostname`.
- Dependencies: Python stdlib (`argparse`, `ipaddress`, `re`, `subprocess`), external `hostname` command.
- Integration role: privacy pre-processing step for bug reports/support data.
- Risks: heuristic matching only; may miss sensitive strings or over-match; in-memory global state means replacements depend on processing order; script itself warns manual review is required.
- Study notes: private IPs are preserved by default to keep routing diagnostics useful.

### `sources/base-system/networkmanager/contrib/scripts/btmodem.pl`
- Purpose: emulates Bluetooth DUN modem via BlueZ Profile API; speaks minimal AT command subset and launches `pppd` on dial.
- Important symbols/config: DBus handler for `org.bluez.Profile1.NewConnection`, `modemu()` AT state machine, default PPP args `pppd noauth dump debug 172.31.82.1:172.31.82.2`.
- Dependencies: Perl modules `Net::DBus`, `Net::DBus::Reactor`, `IO::Handle`; BlueZ DBus service; `pppd`.
- Integration role: test harness for ModemManager/NetworkManager Bluetooth modem flows.
- Risks: accepts broad AT inputs with minimal validation; forks per connection; profile path fixed to `/`; operational quality depends on external Bluetooth pairing state.

### `sources/base-system/networkmanager/contrib/scripts/checkpatch-feature-branch.sh`
- Purpose: runs `checkpatch.pl` across feature-branch commits (auto-detected or explicit range).
- Important symbols/config: `HEAD` arg handling; optional `NM_CHECKPATCH_FETCH_UPSTREAM=1` temporary remote fetch; computes ranges from `main` and `nm-1-*`; sets `NM_CHECKPATCH_HEADER`.
- Dependencies: `git`, local `contrib/scripts/checkpatch.pl`, shell tools (`sed`, `grep`).
- Integration role: commit-level style/policy gate for branch validation.
- Risks: range inference depends on local refs/remotes shape; uses unquoted command substitutions for arrays; transient remote add/fetch/remove can fail on network/permissions.

### `sources/base-system/networkmanager/contrib/scripts/checkpatch-git-post-commit-hook`
- Purpose: post-commit hook wrapper to run patch checks automatically.
- Important symbols/config: `NM_HOOK_DISABLED`; prefers `checkpatch-feature-branch.sh`, falls back to single-commit `checkpatch.pl`.
- Dependencies: executable scripts in `contrib/scripts`, `git`.
- Integration role: local developer feedback loop immediately after commit.
- Risks: silent no-op if scripts not executable/present; `==` in `/bin/sh` may be shell-dependent.

### `sources/base-system/networkmanager/contrib/scripts/checkpatch.pl`
- Purpose: custom static checker for NM coding/style rules in C files, diffs, and commit messages.
- Important symbols/config: mode detection (`$is_patch/$is_file/$is_commit_message`), `complain()`, commit reference validation, extensive regex rule set, function-order checks.
- Dependencies: Perl runtime, optional `git` for commit existence/message checks.
- Integration role: core policy enforcer used by hook/branch scripts and manual QA.
- Risks: regex-driven parser can false-positive/false-negative; heuristics around comments/types/functions are approximate; rule set is NM-specific and intentionally opinionated.
- Study notes: checks SPDX presence early, discourages many GLib APIs/types, and validates `Fixes:`/`Reverts:` commit reference formatting.

### `sources/base-system/networkmanager/contrib/scripts/code-style-git-post-commit-hook`
- Purpose: post-commit hook to run C/H style check via formatter script in dry-run mode.
- Important symbols/config: `NM_HOOK_DISABLED`; finds changed `*.c/*.h` from last commit; invokes `nm-code-format.sh -n`.
- Dependencies: `git`, `grep`, `tr`, `contrib/scripts/nm-code-format.sh`.
- Integration role: immediate formatting feedback after commit.
- Risks: word-splitting of file list can break odd filenames; `/bin/sh` with `==` test is non-portable in strict POSIX shells.

### `sources/base-system/networkmanager/contrib/scripts/find-backports`
- Purpose: finds upstream commits likely needing backport by correlating `Fixes:` and cherry-pick metadata.
- Important symbols/config: memoized git query helpers, `refs/notes/bugs` requirement, `git_ref_commit_body_get_fixes()`, cherry-pick recursion, branch auto-upstream inference (`nm-1-*` -> newer stable + `main`).
- Dependencies: Python stdlib + extensive `git` CLI usage.
- Integration role: maintenance automation for stable-branch backport candidate discovery.
- Risks: correctness depends on commit message hygiene and notes completeness; heavy git subprocess usage may be slow on large histories; implicit assumptions about branch naming conventions.

### `sources/base-system/networkmanager/contrib/scripts/git-backport-merge`
- Purpose: recreates/backports a merge commit onto an older branch using cherry-picks then re-merge.
- Important symbols/config: `backport_merge()`, auto-select merge-side commits when refs omitted, `git cherry-pick -x --allow-empty`, merge + amend message reuse from original merge.
- Dependencies: `git`, `sed`.
- Integration role: specialized helper for preserving merge semantics in stable backports.
- Risks: uses destructive operations (`reset --hard`); requires clean tree; trap/reset flow is sensitive to shell behavior and failure paths; misuse can rewrite local work.

### `sources/base-system/networkmanager/contrib/scripts/git-subtree-reimport.sh`
- Purpose: re-imports vendored subtree dependencies under `src/` from upstream projects.
- Important symbols/config: default project list (`c-list`, `c-rbtree`, `c-siphash`, `c-stdaux`, `n-acd`, `n-dhcp4`); source remotes `c-util` vs `nettools`; `git subtree pull --squash`.
- Dependencies: `git subtree`, network access to GitHub via SSH.
- Integration role: vendor dependency refresh workflow.
- Risks: SSH remote requirement; subtree conflicts possible; output diff is for inspection but no additional validation.

### `sources/base-system/networkmanager/contrib/scripts/modemu.pl`
- Purpose: serial modem emulator using PTY + netlink uevent to make ModemManager detect a fake tty modem.
- Important symbols/config: `send_netlink()` uevent payload, `/dev/<name>` symlink creation, AT command state machine with rudimentary PDP context handling, `pppd` spawn on `ATD`.
- Dependencies: Perl modules `IO::Pty`, `Socket`, `Errno`, `IO::Handle`; root privileges; `pppd`.
- Integration role: local functional testing for modem/PPP flows without hardware.
- Risks: requires privileged operations and manipulates `/dev`; limited AT command emulation; intended for testing only and may break across MM/kernel variations.

### `sources/base-system/networkmanager/contrib/scripts/nm-ci-run.sh`
- Purpose: CI build-and-test driver for meson/ninja with distro-aware feature toggles.
- Important symbols/config: `_is_true`, `_with_valgrind`, many `-D` meson options, optional docs/libteam/nbft/clat toggles, random seed export `NMTST_SEED_RAND`.
- Dependencies: `meson`, `ninja`, toolchain, `pkgconf`, optional `ccache`, optional `valgrind`, distro package managers (`rpm/dpkg` for leak-workarounds).
- Integration role: standardized CI execution path used across environments.
- Risks: many environment-sensitive branches; valgrind gating relies on specific distro/package version checks; failures can be hard to reproduce outside matching CI images.

### `sources/base-system/networkmanager/contrib/scripts/nm-code-format-container.sh`
- Purpose: runs NM clang-format workflow in a podman Fedora container matching CI clang-format version.
- Important symbols/config: parses Fedora tier from `.gitlab-ci/config.yml`; image tag `nm-code-format:f<version>`; sets `_NM_CODE_FORMAT_CONTAINER`.
- Dependencies: `podman`, `sed`, `realpath`, repo `.gitlab-ci/config.yml`, `nm-code-format.sh`.
- Integration role: reproducible local formatting aligned with CI toolchain.
- Risks: relies on specific config file shape; container build needs network/package repos; interactive `-ti` may not suit non-interactive environments.

### `sources/base-system/networkmanager/contrib/scripts/nm-code-format.sh`
- Purpose: primary C/H formatting checker/fixer using `clang-format`.
- Important symbols/config: exclude lists for vendored/generated paths, modes `-i`/`-n`, upstream diff scope `-u`, fast mode `-F`, filename discovery helpers.
- Dependencies: `git`, `clang-format`, standard shell utilities.
- Integration role: canonical code-style tool used directly and by hooks/container wrapper.
- Risks: filename handling via shell arrays/IFS can be brittle for unusual paths; excludes are hardcoded and must be maintained as tree changes.
- Study notes: dry-run path is optimized by batch check first, then per-file diff output on failure.

### `sources/base-system/networkmanager/contrib/scripts/nm-copr-build-nm-git-bundle.sh`
- Purpose: builds a `nm-git-bundle.git` and SRPM package to speed later COPR builds.
- Important symbols/config: clones upstream, includes refs `main` + `nm-1-*`, generates spec with date-based version/release, outputs source RPM.
- Dependencies: `git`, `rpmbuild`, rpm tooling, network access.
- Integration role: artifact producer for `nm-copr-build.sh` bootstrap optimization.
- Risks: branch discovery depends on remote state; generated spec is ephemeral and date-versioned; large clone/bundle operations may be expensive.

### `sources/base-system/networkmanager/contrib/scripts/nm-copr-build.sh`
- Purpose: COPR build script that fetches NM source (optionally preseeded by bundle) and emits RPM SOURCES/SPECS.
- Important symbols/config: envs `GIT_REF`, `DEBUG`, `LTO`, `NM_GIT_BUNDLE`; dual remotes (`origin` GitLab, `github`); bundle download/extract path.
- Dependencies: `git`, `curl`, `rpm2cpio`, `cpio`, NM RPM build helper `contrib/fedora/rpm/build_clean.sh`.
- Integration role: production packaging path for NetworkManager COPR jobs.
- Risks: external URL for default bundle can stale/break; assumes rpm toolchain availability; ref resolution logic may fail with unexpected ref forms.

### `sources/base-system/networkmanager/contrib/scripts/nm-import-openconnect`
- Purpose: converts OpenConnect config to NM keyfile or imports directly via libnm (`lgi`).
- Important symbols/config: mapping table `vpn2nm`, global `g_con_data/g_vpn_data`, modes normal vs `--import`, UUID/keyfile generation.
- Dependencies: Lua runtime; optional `lua-lgi`; NetworkManager D-Bus/libnm for import mode.
- Integration role: migration utility from legacy OpenConnect configs into NM-managed profiles.
- Risks: parser is line-oriented/simple; ignores unknown options; randomness-based UUID seeding each run; requires manual validation for edge-case configs.

### `sources/base-system/networkmanager/contrib/scripts/nm-import-openvpn`
- Purpose: converts/imports OpenVPN configs into NM keyfiles/connections with route translation.
- Important symbols/config: large `vpn2nm` mapping and option handlers (`remote`, proxies, routes, cert checks), `g_vpn_data/g_ip4_data/g_switches`, connection-type inference.
- Dependencies: Lua + `bit32`; optional `lua-lgi`; NM/libnm for import mode.
- Integration role: compatibility bridge from `.ovpn` style configs to NM.
- Risks: complex parser/option logic may diverge from OpenVPN semantics; script appears to contain a likely typo (`ve_ca` vs `have_ca`) affecting connection-type derivation; unsupported keywords are dropped with warnings.

### `sources/base-system/networkmanager/contrib/scripts/nm-import-vpnc`
- Purpose: converts/imports Cisco `.pcf` VPN settings for NetworkManager vpnc plugin.
- Important symbols/config: mapping table for Cisco keys, secret handling (`g_vpn_pwds`), NAT traversal mode derivation, optional route/interface-name support.
- Dependencies: Lua runtime; optional `lua-lgi`; NM/libnm for import mode.
- Integration role: migration path for legacy Cisco VPN profiles.
- Risks: encrypted password keys map to `handle_enc_pwd`, but that function is not defined in the provided script; can break when such options appear; parser is permissive and may silently degrade fidelity.

### `sources/base-system/networkmanager/contrib/scripts/nm-python-black-format.sh`
- Purpose: formats/checks Python code in repo using `black`.
- Important symbols/config: `BLACK` override, modes `-i`/`--check`, file discovery by `git ls-tree` + python shebang grep, vendored-path exclusions.
- Dependencies: `git`, `black`, `grep`, `sed`.
- Integration role: Python style normalization complementary to C formatter.
- Risks: selection based on `HEAD` tree/shebang may miss non-tracked files; global formatting run can be broad in large trees.

### `sources/base-system/networkmanager/contrib/scripts/nm-setup-git.sh`
- Purpose: configures recommended local git settings for NM contributors (or dry-runs them).
- Important symbols/config: `NO_TEST`/`--no-test`, repo-origin validation, helpers `git_config_add/reset`, settings for blame ignore, notes fetch, push URL, alias `backport-merge`.
- Dependencies: `git`, shell.
- Integration role: onboarding/consistency script for contributor local setup.
- Risks: hard fails if `remote.origin.url` does not match expected upstream patterns; edits local repo config directly when enabled.

### `sources/base-system/networkmanager/contrib/scripts/test-create-many-device-setup.sh`
- Purpose: stress/setup script creating many veth (and optional VLAN) devices with dnsmasq and NM config.
- Important symbols/config: operations `setup|cleanup`, env tunables `NUM_DEVS`, `NUM_VLAN_DEVS`, flags `DO_SERVICE`, `DO_ADD_CON`, `DO_ADD_VLAN_CON`, netns `T`.
- Dependencies: root, `ip`, `dnsmasq`, `systemctl`, `nmcli`.
- Integration role: scalability and behavior testing for many managed interfaces.
- Risks: invasive system changes (masks dispatcher, edits `/etc/NetworkManager/conf.d`, deletes matching connections/links); should run only on isolated test hosts.

### `sources/base-system/networkmanager/contrib/scripts/test-macsec`
- Purpose: end-to-end MACsec PSK test using namespace peer, `wpa_supplicant`, and NM connection activation.
- Important symbols/config: static `MKA_CAK`/`MKA_CKN`, temporary `wpa_supplicant.conf`, helper mode when script called with 2 args to run DHCP service.
- Dependencies: `ip`, `nmcli`, `wpa_supplicant`, `dnsmasq`, `ping`.
- Integration role: quick functional validation of NM MACsec configuration workflow.
- Risks: hardcoded test secrets/addresses; requires privileges and modifies network namespaces/interfaces; cleanup relies on trap/jobs state.

### `sources/base-system/networkmanager/contrib/scripts/test-ppp.sh`
- Purpose: sets up PPPoE test topology in netns and creates NM PPPoE connection profile.
- Important symbols/config: env defaults (`IFACE`, `NETNS`, creds, IP range), `do_setup`/`do_cleanup`, transient files in `/tmp`, pppoe-server launch in namespace.
- Dependencies: root, `ip`, `nmcli`, `pppoe-server`, `bash`.
- Integration role: reproducible PPPoE integration test scaffold for NM.
- Risks: writes/binds `/etc/ppp/*-secrets`; kills services by pidfile; assumes PPP tools and namespace behavior available.

### `sources/base-system/networkmanager/contrib/scripts/test-prefix-delegation.sh`
- Purpose: tests IPv6 prefix delegation/shared mode between namespaces via RA + DHCPv6.
- Important symbols/config: modes `ll|slaac|dhcp-stateful|dhcp-stateless`; generated `radvd.conf`/`dhcpd.conf`; NM profiles `v1+` (auto) and `v2+` (shared).
- Dependencies: `nmcli`, `ip`, `jq`, `radvd`, `dhcpd`, `ping`.
- Integration role: functional validation of delegated prefix handling and downstream IPv6 connectivity.
- Risks: aggressive cleanup/removal of namespaces/links/connections; sensitive timing (`sleep`) can cause flaky outcomes; requires root and multiple daemons.

