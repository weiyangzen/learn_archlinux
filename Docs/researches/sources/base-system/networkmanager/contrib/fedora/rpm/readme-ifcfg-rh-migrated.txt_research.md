# Research: sources/base-system/networkmanager/contrib/fedora/rpm/readme-ifcfg-rh-migrated.txt

Source group: `group-003893-a7ef8b609514`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `00-server.conf`
- **Purpose:** Server-oriented NetworkManager defaults to avoid desktop-style auto-behavior on unmanaged Ethernet.
- **Important config/symbols:** `[main]`, `no-auto-default=*` (disables implicit DHCP/SLAAC on unmatched Ethernet), `ignore-carrier=*` (permits static profile activation without link/carrier).
- **Dependencies:** Parsed by NetworkManager config loader (`man NetworkManager.conf` semantics).
- **Integration role:** Installed as a conf.d snippet (`config-server` subpackage in spec) to shape baseline behavior for server deployments.
- **Risks:** `ignore-carrier=*` can bring up static configs on disconnected links; may hide physical link issues during troubleshooting.
- **Study notes:** This is policy-only, no scripting logic; precedence can be overridden by higher-priority `/etc/NetworkManager/conf.d/`.

## `20-connectivity-fedora.conf`
- **Purpose:** Enables online-connectivity probing against Fedora infrastructure.
- **Important config/symbols:** `[connectivity]`, `enabled=true`, `uri=http://fedoraproject.org/static/hotspot.txt`, `response=OK`, `interval=300`.
- **Dependencies:** NetworkManager connectivity check engine; external HTTP endpoint availability.
- **Integration role:** Packaged as Fedora-specific connectivity config (`config-connectivity-fedora`).
- **Risks:** False positives/negatives if endpoint blocked/captive/filtered; plain HTTP endpoint integrity assumptions.
- **Study notes:** Comment explicitly warns strict `rp_filter` can break checks.

## `20-connectivity-redhat.conf`
- **Purpose:** Enables connectivity probing for RHEL/Red Hat environments.
- **Important config/symbols:** Same structure as Fedora file, but URI is `http://static.redhat.com/test/rhel-networkmanager.txt`.
- **Dependencies:** NetworkManager connectivity subsystem plus Red Hat test endpoint reachability.
- **Integration role:** Shipped via `config-connectivity-redhat` subpackage; paired with sysctl override file in install phase.
- **Risks:** Same probe reliability and HTTP trust limitations as Fedora variant.
- **Study notes:** Designed as distro policy fork of the same feature.

## `22-wifi-mac-addr.conf`
- **Purpose:** Sets default Wi-Fi profile MAC randomization policy to stable generated addresses.
- **Important config/symbols:** `[connection-22-wifi-mac-addr]`, `match-device=type:wifi`, `wifi.cloned-mac-address=stable-ssid`; `[.config] enable=nm-version-min:1.45`.
- **Dependencies:** NetworkManager settings backend; version-gated feature availability (>=1.45).
- **Integration role:** Default privacy policy snippet (installed only for newer Fedora in spec conditionals).
- **Risks:** MAC changes can affect networks with MAC allowlists; operator confusion if expecting hardware MAC.
- **Study notes:** File is default-level only; per-profile `nmcli` settings override it cleanly.

## `70-nm-connectivity.conf`
- **Purpose:** Sysctl override to avoid strict reverse-path filtering breaking connectivity checks.
- **Important config/symbols:** `net.ipv4.conf.all.rp_filter = 0`.
- **Dependencies:** Linux sysctl processing; NetworkManager connectivity logic that probes candidate default routes.
- **Integration role:** Installed with Red Hat connectivity package to align kernel behavior with NM probe strategy.
- **Risks:** Disabling rp_filter can reduce anti-spoofing posture versus strict mode.
- **Study notes:** Comment documents distro divergence (systemd loose/default vs RHEL historical strict behavior).

## `NetworkManager.conf`
- **Purpose:** Base main config template plus operator guidance on config layering and logging.
- **Important config/symbols:** `[main]` (plugins commented), `[logging]` with commented `level=TRACE`, `domains=ALL`; detailed precedence rules for `/usr/lib`, `/run`, `/etc` snippets.
- **Dependencies:** Core NM config parser and logging subsystem.
- **Integration role:** Installed as `%config(noreplace)` under `/etc/NetworkManager/`; acts as central override anchor above packaged snippets.
- **Risks:** Misunderstanding precedence can cause ineffective overrides; enabling TRACE can generate high log volume.
- **Study notes:** Most content is operational documentation embedded in config comments.

## `NetworkManager.spec`
- **Purpose:** Full RPM packaging definition for Fedora/RHEL-like builds, including subpackages, feature toggles, install scripts, and file manifests.
- **Important config/symbols:** Extensive `%bcond_*` feature matrix (wifi/wwan/team/ifcfg/lto/test/debug/etc), source mapping (`Source1..9`), `%build` meson flags, `%install` copy/install logic, `%post/%preun` system hooks, and many `%files` sections.
- **Dependencies:** RPM macros/tooling, meson/ninja toolchain, systemd/dbus/glib/etc build/runtime deps, distro conditionals (`%{?fedora}`, `%{?rhel}`).
- **Integration role:** Canonical bridge from upstream source to distro artifact layout and policy (subpackage split, defaults, obsoletes/conflicts, scriptlets).
- **Risks:** Complex conditional matrix can cause distro-version regressions; mismatched `%with/%without` combinations can break payload expectations; scriptlet behavior impacts live networking during upgrades.
- **Study notes:** Key research hotspot for behavior differences across Fedora/RHEL generations (ifcfg migration, connectivity package choice, plugin defaults).

## `README`
- **Purpose:** Quick-start instructions to build/install NM RPMs from git.
- **Important config/symbols:** Calls `contrib/fedora/REQUIRED_PACKAGES`, `build_clean.sh`, `mockbuild.sh`, and install path example under `latest/RPMS/...`.
- **Dependencies:** Git clone of upstream repo, Fedora tooling (`dnf`, `mock`).
- **Integration role:** Entry-point doc for contributor/local packaging workflow.
- **Risks:** Minimal guardrails; assumes compatible host and dependencies.
- **Study notes:** High-level only; implementation details live in scripts.

## `build.sh`
- **Purpose:** Core build orchestrator that assembles sources/spec, injects placeholders, and runs `rpmbuild` for SRPM or binary RPM.
- **Important config/symbols:** Env-driven inputs (`SOURCE_*`, `BCOND_DEFAULT_*`, `BUILDTYPE`, `SNAPSHOT`, `DO_RELEASE`), helper funcs (`coerce_bool`, `abs_path`, `write_changelog`), placeholder substitution via `sed`, dynamic `dist` suffix from commit/snapshot.
- **Dependencies:** `git`, `rpmbuild`, `sed`, `uuidgen`, `xz`, optional `gpg`; relies on repo layout and spec placeholders.
- **Integration role:** Execution core used by wrapper scripts; ensures reproducible staging tree under temp `_topdir` and exposes results via `latest` symlink.
- **Risks:** Environment-variable misuse can silently alter package identity/behavior; signing path depends on local GPG config; tar source auto-detection may pick unintended artifact if multiple present.
- **Study notes:** Good file for understanding artifact naming/versioning and how spec templating is materialized.

## `build_clean.sh`
- **Purpose:** Higher-level “clean workflow” wrapper from git tree sanity checks through tarball generation and invoking `build.sh`.
- **Important config/symbols:** CLI flags for clean/force/srpm/git/quick/no-dist/with-without toggles; enforces clean git state unless forced; auto-adds `--with test` unless overridden.
- **Dependencies:** `git`, `meson`, `python`, `ninja`, `build.sh`.
- **Integration role:** Recommended day-to-day build entrypoint; standardizes preconditions and source creation strategy.
- **Risks:** `--clean` (`git clean -fdx`) is destructive to untracked files; force/no-dist paths can bypass safety/repro checks.
- **Study notes:** This script encodes policy decisions (default testing behavior, dirty-tree rejection), not just mechanics.

## `configure-for-system.sh`
- **Purpose:** Configure local meson build to mimic Fedora/RHEL RPM install paths/options for system-level replacement testing.
- **Important config/symbols:** Large set of `P_*` tunables (feature toggles/version/distro defaults), `D_*` RPM path evaluations, boolean helpers, meson argument synthesis, optional `--show` dry command print.
- **Dependencies:** `git`, `rpm --eval`, `meson`, `ninja`; host `/etc/os-release` detection.
- **Integration role:** Developer convenience for near-RPM-equivalent local builds without full RPM packaging loop.
- **Risks:** Explicitly warns it can overwrite packaged files under `/usr`; distro inference assumptions may misfit non-Fedora/RHEL systems.
- **Study notes:** Useful map of RPM-equivalent meson options and distro-dependent defaults outside spec context.

## `mockbuild.sh`
- **Purpose:** Minimal SRPM+mock rebuild helper.
- **Important config/symbols:** Derives Fedora version and arch, aliases `mock -r fedora-<ver>-<arch>`, runs `build_clean.sh --srpm --git`, then `mock --rebuild`.
- **Dependencies:** `mock`, Fedora release metadata, prior script outputs at `latest/SRPMS/...`.
- **Integration role:** Quick isolated build verification in mock chroot.
- **Risks:** Fedora-version parsing is brittle (`/etc/fedora-release` regex); shell `alias` in script can be non-portable/confusing.
- **Study notes:** Thin wrapper; useful for local reproducibility checks but not robust automation framework.

## `readme-ifcfg-rh-migrated.txt`
- **Purpose:** User-facing guidance after automatic migration from ifcfg-rh profiles to keyfile format.
- **Important config/symbols:** `migrate-ifcfg-rh` check via `NetworkManager --print-config`, `nmcli connection migrate --plugin ifcfg-rh`, keyfile location and udev renaming caveats.
- **Dependencies:** NM migration feature and `nmcli`; ifcfg plugin availability for reverse migration.
- **Integration role:** Installed documentation to explain behavioral change and operator options in migrated environments.
- **Risks:** Interface-renaming behavior changes when moving from ifcfg to keyfile can break naming assumptions.
- **Study notes:** Captures deprecation path and operational compatibility impacts clearly.

## `readme-ifcfg-rh.txt`
- **Purpose:** General deprecation/migration guidance for legacy ifcfg users.
- **Important config/symbols:** `nmcli connection migrate` (all or specific profile), keyfile benefits, same interface renaming caveat and alternatives.
- **Dependencies:** NM + nmcli; understanding of ifcfg vs keyfile backends.
- **Integration role:** Transitional admin documentation shipped with packages where relevant.
- **Risks:** Partial migration/legacy tooling dependence can create mixed-backend operational complexity.
- **Study notes:** Pairs with migrated variant; this one is proactive guidance rather than post-migration notice.

## `release.sh`
- **Purpose:** End-to-end release automation for multiple release modes (devel/rc1/rc/major/major-post/minor), including version bumps, tagging, build, push, and GitLab release creation.
- **Important config/symbols:** Mode/state machine, strict git cleanliness/upstream-sync checks, optional GitLab pipeline/news/backport checks, `set_version_number`, `build_version`, token-based API uploads/releases.
- **Dependencies:** `git`, `curl`, `jq`, `gpg`, build scripts, GitLab API/token, upstream branch conventions.
- **Integration role:** Governs official release workflow and branch/tag choreography; encapsulates project release policy.
- **Risks:** High-impact automation; misuse can push tags/branches, mutate versions, and publish releases. Heavy reliance on branch naming/version parity and external API responses.
- **Study notes:** Critical control-plane script; best studied alongside project branching policy and CI pipeline expectations.

