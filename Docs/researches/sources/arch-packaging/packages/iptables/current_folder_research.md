# Folder Research: sources/arch-packaging/packages/iptables

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 20
- Recursive files: 25
- Direct child folders: 2

## Direct Child Folders

- `sources/arch-packaging/packages/iptables/LICENSES`
- `sources/arch-packaging/packages/iptables/keys`

## Direct File Signals

### `sources/arch-packaging/packages/iptables/.SRCINFO`

- Status: `OK`
- Machine-readable package metadata for Arch build tooling, defining `pkgbase=iptables` and split packages `iptables` and `iptables-legacy`.
- - Core versioning: `epoch=1`, `pkgver=1.8.13`, `pkgrel=1`.

### `sources/arch-packaging/packages/iptables/.git`

- Status: `OK`
- Git submodule/worktree pointer file that redirects this package directory to its actual git metadata location.
- - Single directive: `gitdir: ../../../../.git/modules/sources/arch-packaging/packages/iptables`.

### `sources/arch-packaging/packages/iptables/.nvchecker.toml`

- Status: `OK`
- Version-tracking configuration for automation that checks upstream iptables releases.
- - Table: `[iptables]`.

### `sources/arch-packaging/packages/iptables/0001-fix-iptables-apply-FS-75401.patch`

- Status: `OK`
- Downstream patch adapting `iptables-apply` defaults to Arch filesystem paths (FS#75401).
- - Rewrites defaults from `/etc/network/*` to `/etc/iptables/*` for IPv4 and IPv6 rules and optional run scripts.

### `sources/arch-packaging/packages/iptables/LICENSE`

- Status: `OK`
- Repository-local license text for packaging-layer artifacts authored by Arch contributors.
- - License body grants broad use/copy/modify/distribute rights.

### `sources/arch-packaging/packages/iptables/PKGBUILD`

- Status: `OK`
- Primary Arch packaging script building and splitting iptables into nft-default and legacy variants.
- - Split outputs: `package_iptables` (nft interface) and `package_iptables-legacy`.

### `sources/arch-packaging/packages/iptables/REUSE.toml`

- Status: `OK`
- REUSE compliance manifest assigning SPDX metadata across packaging files in this directory.
- - `version = 1`.

### `sources/arch-packaging/packages/iptables/arptables.service`

- Status: `OK`
- Systemd oneshot unit to load and maintain ARP table rules at boot and on reload.
- - Runs before `network-pre.target` and wants that target.

### `sources/arch-packaging/packages/iptables/ebtables.service`

- Status: `OK`
- Systemd oneshot unit for Ethernet bridge firewall table restore/flush lifecycle.
- - Boot ordering: `Before=network-pre.target`, `Wants=network-pre.target`.

### `sources/arch-packaging/packages/iptables/empty-filter.rules`

- Status: `OK`
- Template ruleset representing an empty `filter` table with ACCEPT defaults.
- - Declares `*filter` and built-in chains `INPUT/FORWARD/OUTPUT` with `ACCEPT` policy.

### `sources/arch-packaging/packages/iptables/empty-mangle.rules`

- Status: `OK`
- Empty template for `mangle` table reset operations.
- - Declares `*mangle` with `PREROUTING`, `INPUT`, `FORWARD`, `OUTPUT`, `POSTROUTING` all set to `ACCEPT`.

### `sources/arch-packaging/packages/iptables/empty-nat.rules`

- Status: `OK`
- Canonical empty `nat` table definition for flush workflows.
- - Chains: `PREROUTING`, `INPUT`, `OUTPUT`, `POSTROUTING`, all policy `ACCEPT`.

### `sources/arch-packaging/packages/iptables/empty-raw.rules`

- Status: `OK`
- Minimal empty rules template for the `raw` table.
- - Declares `PREROUTING` and `OUTPUT` built-ins with `ACCEPT` policies.

### `sources/arch-packaging/packages/iptables/empty-security.rules`

- Status: `OK`
- Empty template for `security` table cleanup.
- - Defines `INPUT`, `FORWARD`, `OUTPUT` chains with `ACCEPT` policy under `*security`.

### `sources/arch-packaging/packages/iptables/empty.rules`

- Status: `OK`
- General default empty firewall rules file installed into `/etc/iptables/{ip,ip6}tables.rules`.
- - Contains only `filter` table with ACCEPT policies for `INPUT/FORWARD/OUTPUT`.

### `sources/arch-packaging/packages/iptables/ip6tables.service`

- Status: `OK`
- Systemd oneshot service that restores IPv6 firewall rules and flushes them on stop.
- - Ordered with `After=iptables.service` plus `Before/Wants=network-pre.target`.

### `sources/arch-packaging/packages/iptables/iptables-legacy-flush`

- Status: `OK`
- Stop-time flush helper for legacy xtables backend, clearing only currently present tables.
- - Resolves command target as `iptables=ip$1tables` (IPv4 default, IPv6 when arg `6`).

### `sources/arch-packaging/packages/iptables/iptables-nft-flush`

- Status: `OK`
- Stop-time flush helper for nft backend, clearing xtables-nft managed tables based on nftables state.
- - Selects family with `iptables=ip$1tables` (optional `6`).

### `sources/arch-packaging/packages/iptables/iptables.service`

- Status: `OK`
- Primary IPv4 iptables restore service for boot-time firewall activation.
- - Oneshot unit ordered before `network-pre.target`.

### `sources/arch-packaging/packages/iptables/simple_firewall.rules`

- Status: `OK`
- Example conservative IPv4 filter policy template intended as a quick starting firewall.
- - Base policies: `INPUT DROP`, `FORWARD DROP`, `OUTPUT ACCEPT`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
