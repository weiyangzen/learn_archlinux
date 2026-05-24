# Research: sources/base-system/systemd/man/systemd.net-naming-scheme.xml

Source group: `group-008454-5c2f68fc51a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/man/systemd.link.xml`

- **Purpose**: Defines `.link` files used by `systemd-udevd` (`net_setup_link`) to match network interfaces and apply low-level link properties (naming, MAC policy, ethtool-like tuning, SR-IOV VF config, EEE).
- **Important symbols/configuration**:
  - File resolution/precedence: `/usr/lib` + `/usr/local/lib` + `/run` + `/etc` with lexicographic processing; same-name replacement; `/etc` highest priority; mask via empty file or `/dev/null`.
  - Match/apply model: `[Match]` must match all specified predicates; **first matching file wins**; default `99-default.link` means user files should be named earlier.
  - `[Match]` keys include device identity (`MACAddress=`, `PermanentMACAddress=`, `Path=`, `Driver=`, `Type=`, `Kind=`, `Property=`, `OriginalName=`) and host conditions (`Host=`, `Virtualization=`, `KernelCommandLine=`, `KernelVersion=`, `Version=`, `Credential=`, `Architecture=`, `Firmware=`).
  - `[Link]` includes naming (`NamePolicy=`, `Name=`, `AlternativeName*`), MAC behavior (`MACAddressPolicy=`, `MACAddress=`), queue/MTU/speed/duplex/autoneg, WoL, extensive offload/coalescing controls, IRQ affinity policy, VLAN accel/filter flags, SR-IOV VF count.
  - Additional sections: `[SR-IOV]` per-VF attributes; `[EnergyEfficientEthernet]`; specifier expansion support in some keys.
- **Dependencies**:
  - Runtime dependence on udev properties (`ID_*`), kernel/sysfs capabilities, ethtool-exposed features, MSI/MSI-X presence for IRQ affinity logic.
  - Cross-doc coupling with `systemd.net-naming-scheme(7)` and `systemd.network(5)` semantics (`ID_NET_MANAGED_BY`).
- **Integration role**:
  - Early-stage interface policy layer before higher-level network config (`.network`, NetworkManager, etc.).
  - Primary control point for predictable naming and link hardware tuning during device discovery.
- **Risks**:
  - Misordered filenames or broad `[Match]` can unintentionally capture all devices.
  - `Name=` races/conflicts with kernel names (e.g., `eth0`) can create non-deterministic naming.
  - Hardware/driver feature variance causes silent no-op behavior for many offload/IRQ knobs.
  - Changes may need initramfs rebuild if distro copies `.link` into early boot images.
- **Study notes**:
  - For debugging, `udevadm test-builtin net_setup_link` is central.
  - Keep focus on precedence + first-match semantics; most production surprises come from these two rules.

---

## `sources/base-system/systemd/man/systemd.mount.xml`

- **Purpose**: Specifies `.mount` unit behavior, including mount lifecycle, dependency wiring, and `fstab` conversion/augmentation rules.
- **Important symbols/configuration**:
  - Naming rule: unit name must map to mount path (`/foo/bar` → `foo-bar.mount`); no templates/multi-name symlink aliases.
  - Mandatory `[Mount]` keys: `What=` and `Where=`; optional `Type=`, `Options=`.
  - Mount controls: `SloppyOptions=`, `LazyUnmount=`, `ReadWriteOnly=`, `ForceUnmount=`, `DirectoryMode=`, `TimeoutSec=`.
  - Auto dependency model:
    - Hierarchical mount dependencies.
    - Device-backed mounts get device unit dependencies.
    - Default shutdown conflict/order with `umount.target`.
    - Local vs remote fs target ordering; `_netdev` forces remote classification.
  - `fstab` bridge: extensive `x-systemd.*` options (`requires`, `wants`, `before/after`, `wanted-by/required-by`, `automount`, timeouts, `makefs`, `growfs`, `pcrfs`, `validatefs`, `rw-only`, etc.).
- **Dependencies**:
  - Invokes `mount(8)`/`umount(8)` as root; does not read `/etc/fstab` when started from unit parameters.
  - Integrates with generators (`systemd-fstab-generator`, `systemd-gpt-auto-generator`) and targets (`local-fs.target`, `remote-fs.target`, `network-online.target`).
- **Integration role**:
  - Core abstraction linking static mounts (`fstab`), native unit control, and boot ordering.
  - Foundation for reliable startup/shutdown sequencing of storage.
- **Risks**:
  - Wrong unit filename/path escaping breaks association.
  - Misuse of `nofail`/`x-systemd.wanted-by=` can drop default ordering and hide boot failures.
  - `x-systemd.*-timeout` options only apply in `fstab` context, not generic unit `Options=`.
  - Network/local misclassification (missing `_netdev`) can cause early boot stalls or mount failures.
- **Study notes**:
  - Distinguish clearly: generator-time `fstab` semantics vs runtime `.mount` directives.
  - When debugging order issues, inspect implicit/default dependencies before custom `Before=/After=`.

---

## `sources/base-system/systemd/man/systemd.mstack.xml`

- **Purpose**: Defines `.mstack/` directory convention for declarative mount stacks (overlay + bind) for `systemd-nspawn --mstack=` and service `RootMStack=`.
- **Important symbols/configuration**:
  - Layering primitives:
    - `layer@id/` and `layer@id.raw` (DDI-backed) as overlay lower layers, version-sorted by `id`.
    - `rw/` top writable layer (`data/` as `upperdir`, `work/` as `workdir`, auto-created).
  - Bind primitives:
    - `bind@location/` and `.raw` for RW bind.
    - `robind@location/` and `.raw` for RO bind.
    - `location` uses mount-unit escaping style.
  - `root/` changes composition mode: overlay mounted under `/usr` within a writable root hierarchy.
  - Symlinks are allowed for entries; `systemd.v` version-selection can apply.
- **Dependencies**:
  - Relies on overlayfs behavior, bind mounts, DDI image mounting, and consumers (`systemd-mstack(1)`, `systemd-nspawn(1)`, service manager root stack support).
- **Integration role**:
  - Portable image/layer composition mechanism for container/service rootfs assembly without hand-written mount units.
- **Risks**:
  - Ordering mistakes in `layer@id` change effective filesystem precedence.
  - RO/RW bind confusion can accidentally expose mutable state.
  - Documentation/examples need careful reading: naming form must be consistent with parser expectations.
- **Study notes**:
  - Treat `.mstack` as a structured DSL on top of mount semantics; verify generated mount tree explicitly during testing.

---

## `sources/base-system/systemd/man/systemd.net-naming-scheme.xml`

- **Purpose**: Documents predictable network interface naming schemes used by `udev` `net_id`, including property formats and versioned scheme history.
- **Important symbols/configuration**:
  - Core exported properties: `ID_NET_NAME_ONBOARD`, `ID_NET_LABEL_ONBOARD`, `ID_NET_NAME_MAC`, `ID_NET_NAME_SLOT`, `ID_NET_NAME_PATH`.
  - Prefix taxonomy by link type (`en`, `ib`, `wl`, `ww`, `mc`, etc.).
  - Detailed naming grammars for onboard, slot, and path naming across PCI/USB/BCMA/VIO/Xen/SR-IOV/SF and special platforms (CCW, ACPI/devicetree).
  - Scheme selection/versioning: `net.naming_scheme=` kernel cmdline; named schemes `v238`…`v261` with behavior deltas.
  - Attribute gating: `ID_NET_NAME_ALLOW=` and `ID_NET_NAME_ALLOW_<ATTR>=` for allow/deny control over sysfs inputs.
- **Dependencies**:
  - Tight coupling to kernel-exposed sysfs attributes and udev rule application (`NamePolicy=` in `.link`).
  - Affects `systemd-nspawn` host-side veth naming behavior.
- **Integration role**:
  - Canonical source of “why interface got this name” and compatibility contract across systemd upgrades.
  - Feeds `.link` naming policy decisions and downstream network manager assumptions.
- **Risks**:
  - Upgrading naming scheme or kernel can change derived names even with same hardware.
  - 15-char name limit causes truncation/non-export in long USB chain paths.
  - Slot/path ambiguity handling differs by scheme versions (notably bridge/multifunction/SR-IOV eras), which can break automation if pinned assumptions are outdated.
- **Study notes**:
  - For reproducibility, pin scheme explicitly when needed.
  - Debug with `udevadm test-builtin net_id …` and compare `ID_NET_NAMING_SCHEME` + derived `ID_NET_NAME_*` fields.

