# Research: sources/virtualization-containers/libvirt/tests/virusbtestdata/sys_bus_usb/devices/1-1.6/idProduct

Source group: `group-032272-6e833a32e5d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/virusbtestdata/sys_bus_usb/devices/1-1.6/devnum`
- Purpose: Fixture value for USB device number (`5`) in mocked sysfs.
- Important symbols/configuration: Parsed by `virUSBSysReadFile("devnum", ..., 10, &found_devno)` in `src/util/virusb.c` (base-10).
- Dependencies: Consumed through `/sys/bus/usb` redirection in `tests/virusbmock.c` (`FAKE_USB_SYSFS`), then used by `virUSBDeviceSearch`/`virUSBDeviceFind`.
- Integration role: Works with directory name `1-1.6` (bus `1`) to satisfy bus+dev matching; aligns with test case `DO_TEST_FIND_BY_DEVICE("integrated camera", 1, 5)` in `tests/virusbtest.c`.
- Risks: Non-numeric or mismatched value breaks device lookup; missing `devnum` is explicitly exercised as a failure path in tests.
- Study notes: Keep `devnum` consistent with expected test selectors; it is not inferred from directory name.

## `sources/virtualization-containers/libvirt/tests/virusbtestdata/sys_bus_usb/devices/1-1.6/devpath`
- Purpose: Fixture USB port path string (`1.6`) for this device.
- Important symbols/configuration: Read via `virUSBSysReadFileStr("devpath", ...)`, newline-trimmed by `virStringTrimOptionalNewline`, matched with `STREQ_NULLABLE(found_port, port)`.
- Dependencies: Same mocked sysfs pipeline (`virusbmock.c`) and search loop in `virusb.c`.
- Integration role: Enables `USB_DEVICE_FIND_BY_PORT` and combined vendor+port matching logic.
- Risks: Any formatting drift (extra chars, wrong path) causes exact-match failures for port-based queries.
- Study notes: `devpath` should correspond to topology encoded by directory name (`1-1.6` -> port chain `1.6`).

## `sources/virtualization-containers/libvirt/tests/virusbtestdata/sys_bus_usb/devices/1-1.6/idProduct`
- Purpose: Fixture USB product ID (`b221`) for vendor/product matching tests.
- Important symbols/configuration: Parsed as hex by `virUSBSysReadFile("idProduct", ..., 16, &found_prod)`.
- Dependencies: Used in the same `virUSBDeviceSearch` scan together with `idVendor`.
- Integration role: Participates in `USB_DEVICE_FIND_BY_VENDOR` filtering and vendor+device / vendor+port combinations.
- Risks: Invalid hex or mismatch with paired `idVendor` can silently exclude this device from vendor-targeted queries.
- Study notes: Treat as normalized lowercase hex text in fixtures; parser behavior is numeric, so case typically not semantically important.

## `sources/virtualization-containers/libvirt/tests/virusbtestdata/sys_bus_usb/devices/1-1.6/idVendor`
- Purpose: Fixture USB vendor ID (`04f2`) for vendor/product identity.
- Important symbols/configuration: Parsed as hex by `virUSBSysReadFile("idVendor", ..., 16, &found_vend)`.
- Dependencies: Coupled with `idProduct` in search filtering; same mocked sysfs read path.
- Integration role: Determines whether this device survives vendor-based prefiltering before bus/devnum or port checks.
- Risks: If `idVendor` is changed without coordinated `idProduct`/test expectation updates, vendor-based tests may fail or match different devices.
- Study notes: For fixture maintenance, verify cross-file consistency (`idVendor`, `idProduct`, `devnum`, `devpath`) because all are read in one scan pass and any read/parse failure aborts search.

