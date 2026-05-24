# Research: sources/virtualization-containers/libvirt/tests/virusbtestdata/sys_bus_usb/devices/1-1.5.3.1/idProduct

Source group: `group-032267-93c8fdd5feb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virusbtestdata/sys_bus_usb/devices/1-1.5.3.1/devnum`
- **Purpose:** Fixture value for Linux USB sysfs attribute `devnum` (device address on the bus), used by libvirt USB enumeration/parsing tests.
- **Important symbol/config:** `17` (decimal USB device number).
- **Dependencies:** Consumed by test logic that reads fake sysfs trees under `virusbtestdata`; semantics match kernel sysfs for `/sys/bus/usb/devices/*/devnum`.
- **Integration role:** Helps validate that libvirt correctly captures/propagates per-device bus address data from sysfs.
- **Risks:** Confusion between bus address (`devnum`) and topology path (`devpath`); format assumptions (decimal string with newline) may break if parser is strict.
- **Study notes:** Check where tests assert this value mapping into internal USB device structs/XML output.

### `sources/virtualization-containers/libvirt/tests/virusbtestdata/sys_bus_usb/devices/1-1.5.3.1/devpath`
- **Purpose:** Fixture for sysfs `devpath`, representing physical hop path from root hub to device.
- **Important symbol/config:** `1.5.3.1` (port-chain notation).
- **Dependencies:** Parsed alongside device directory name `1-1.5.3.1`; expected to align with USB topology conventions in kernel sysfs.
- **Integration role:** Supports tests around stable device location/topology discovery (important for hostdev selection and matching behavior).
- **Risks:** Topology string parsing edge cases (dots, multi-level hubs) can regress silently if test coverage is narrow.
- **Study notes:** Compare with sibling fixtures in the same dataset to infer how libvirt distinguishes device identity vs physical location.

### `sources/virtualization-containers/libvirt/tests/virusbtestdata/sys_bus_usb/devices/1-1.5.3.1/idProduct`
- **Purpose:** Fixture for USB product ID attribute from sysfs.
- **Important symbol/config:** `301b` (hex PID string, lowercase).
- **Dependencies:** Interpreted together with `idVendor`; parsers must handle hex text without `0x` prefix.
- **Integration role:** Enables verification of vendor/product-based matching and reporting in libvirt USB handling paths.
- **Risks:** Case-sensitivity or normalization bugs (`301B` vs `301b`), and string-vs-numeric comparison mistakes.
- **Study notes:** Trace whether libvirt stores IDs as strings or integers, and where formatting normalization happens.

### `sources/virtualization-containers/libvirt/tests/virusbtestdata/sys_bus_usb/devices/1-1.5.3.1/idVendor`
- **Purpose:** Fixture for USB vendor ID attribute from sysfs.
- **Important symbol/config:** `04b3` (hex VID string with leading zero).
- **Dependencies:** Must pair with `idProduct` for full USB device identification in tests.
- **Integration role:** Critical for validating correct parsing of canonical 4-hex-digit vendor IDs, including preserved leading zeros.
- **Risks:** Losing leading zero during numeric conversion/formatting can break matching/output stability.
- **Study notes:** Audit tests for explicit assertions on zero-padded formatting, not just numeric equivalence.

