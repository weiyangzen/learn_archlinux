# Research: sources/virtualization-containers/libvirt/tests/virnetworkportxml2xmldata/plug-hostdev-pci-unmanaged.xml

Source group: `group-032227-ee6f30e81e12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `plug-bridge-basic.xml`
- **Purpose:** Minimal bridge plug test case for `networkport` XML parsing/format conversion.
- **Important symbols/config:** `plug type='bridge' bridge='virbr0'`, `group='web1'`, `rxfilters trustGuest='yes'`, fixed `uuid`/owner UUID/MAC fixture values.
- **Dependencies:** Libvirt network port XML schema; bridge backend support (`virbr0`) in test expectations.
- **Integration role:** Baseline for bridge mode with guest RX filter trust and grouping metadata, likely compared against generated `xmldata` output.
- **Risks:** `trustGuest='yes'` can loosen anti-spoof controls; fixture assumes bridge name exists/valid in consuming logic.
- **Study notes:** Good “control” sample for bridge plug semantics without bandwidth/VLAN/macTableManager extras.

## `plug-bridge-mactbl.xml`
- **Purpose:** Validate bridge plug parsing when MAC table handling is explicitly delegated to libvirt.
- **Important symbols/config:** `plug type='bridge' bridge='virbr0' macTableManager='libvirt'`.
- **Dependencies:** Parser/formatter support for `macTableManager`; bridge driver behavior mapping.
- **Integration role:** Extends bridge coverage to include MAC learning/forwarding management policy serialization.
- **Risks:** Behavior may differ across kernels/bridge setups if runtime policy handling diverges from XML intent.
- **Study notes:** Compare against basic bridge case to isolate effect of `macTableManager` attribute.

## `plug-bridge.xml`
- **Purpose:** Full-feature bridge plug scenario including QoS and trusted RX filters.
- **Important symbols/config:** `bandwidth classID='1729'` with inbound/outbound limits (`average/peak/floor/burst`), `group`, `rxfilters`, and `plug type='bridge'`.
- **Dependencies:** Bandwidth/QoS schema handling and bridge plug support.
- **Integration role:** Exercises combined parsing of bridge + traffic shaping metadata in one port definition.
- **Risks:** Invalid or conflicting QoS values could be accepted/rejected differently; `floor` semantics may be backend-sensitive.
- **Study notes:** Useful for testing round-trip stability of nested `bandwidth` structure.

## `plug-direct.xml`
- **Purpose:** Test direct interface attachment with VEPA mode plus 802.1Qbg virtual port parameters.
- **Important symbols/config:** `plug type='direct' dev='ens3' mode='vepa'`; `virtualport type='802.1Qbg'` with `managerid/typeid/typeidversion`.
- **Dependencies:** Direct/macvtap-style plug schema; virtualport extension parsing.
- **Integration role:** Covers non-bridge/non-network direct host NIC attachment path and advanced virtualport metadata.
- **Risks:** Host device name (`ens3`) and VEPA capability are environment-dependent in real deployments.
- **Study notes:** Key case for ensuring virtualport parameter block is preserved through xml→internal→xml conversions.

## `plug-hostdev-pci-unmanaged.xml`
- **Purpose:** Validate hostdev PCI passthrough plug with unmanaged lifecycle.
- **Important symbols/config:** `plug type='hostdev-pci' managed='no'`; PCI address `domain/bus/slot/function`.
- **Dependencies:** Hostdev PCI address parsing and managed-policy handling.
- **Integration role:** Tests explicit “do not manage device bind/unbind” semantics in network port plugs.
- **Risks:** Unmanaged mode can fail at runtime if caller does not pre-configure VFIO/driver binding.
- **Study notes:** Contrast with managed case to verify only lifecycle policy changes, not address model.

## `plug-hostdev-pci.xml`
- **Purpose:** Validate hostdev PCI passthrough plug with libvirt-managed lifecycle.
- **Important symbols/config:** `plug type='hostdev-pci' managed='yes'`; PCI address fields.
- **Dependencies:** Hostdev management stack support; PCI XML parser.
- **Integration role:** Mainline managed passthrough coverage for network port XML conversion tests.
- **Risks:** Managed passthrough may require host privileges/kernel modules; address validity checks are critical.
- **Study notes:** Pair with unmanaged fixture for policy matrix coverage.

## `plug-network-basic.xml`
- **Purpose:** Minimal network-type plug case targeting a bridge name.
- **Important symbols/config:** `plug type='network' bridge='virbr0'`, plus `group` and MAC.
- **Dependencies:** `network` plug schema branch; bridge linkage field handling for this plug type.
- **Integration role:** Baseline for network plug without VLAN/QoS/isolation/rxfilter extras.
- **Risks:** Potential ambiguity between `bridge` attribute usage in `network` vs `bridge` plug types.
- **Study notes:** Serves as simplest network plug fixture for regression comparisons.

## `plug-network.xml`
- **Purpose:** Comprehensive network plug fixture with QoS, VLAN trunking, isolation, and RX filter trust.
- **Important symbols/config:**  
  - `bandwidth classID='1729'` with inbound/outbound limits  
  - `vlan trunk='yes'` with tags `2` and `1729`  
  - `port isolated='yes'`  
  - `rxfilters trustGuest='yes'`  
  - `plug type='network' bridge='virbr0'`
- **Dependencies:** VLAN, port isolation, QoS, and network plug parser paths.
- **Integration role:** High-coverage combined scenario for complex network port policy serialization.
- **Risks:** Multi-feature interactions (trunk + isolation + trustGuest) may expose backend-specific edge cases.
- **Study notes:** Best fixture for validating ordering/preservation of multiple optional blocks.

## `plug-none.xml`
- **Purpose:** Degenerate/minimal `networkport` with identity and MAC only (no plug element).
- **Important symbols/config:** `uuid`, `owner`, `mac`; intentionally absent `plug`.
- **Dependencies:** Schema/parser support for optional plug definition (or default behavior).
- **Integration role:** Negative/baseline case ensuring converter handles ports without explicit attachment mode.
- **Risks:** Downstream components may assume `plug` presence and mis-handle null/default state.
- **Study notes:** Important for testing defaults, validation boundaries, and error messaging paths.

