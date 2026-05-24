# Research: sources/multimedia/v4l-utils/contrib/pci_traffic/kvm-allow-assigned-different-than-4K.patch

Source group: `group-026265-464564e425af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/v4l-utils/contrib/pci_traffic/README`

**Purpose**
- Documents a workflow to observe PCI register traffic from passthrough devices by instrumenting `qemu-kvm`, as an alternative to adding driver `printk`s.

**Important symbols/configuration**
- Patch application order is explicit:
  1. `kvm-allow-assigned-different-than-4K.patch`
  2. `kvm-dev-assign-debug.patch`
  3. `write_log_to_file.patch`
- Log target: `/var/log/qemu_hw_pci.log` with `qemu:qemu` ownership and compatible SELinux context.
- Example passthrough args:
  - `-device pci-assign,host=37:09.0,...`
  - `-device virtio-balloon-pci,...`
- IRQ isolation requirement; check `/proc/interrupts`.

**Dependencies**
- QEMU/KVM device assignment support (example base version: `qemu-kvm-0.12.1.2` on RHEL6).
- Host permissions/SELinux setup for logfile.
- Optional helper script `disconnect_usb.sh` to avoid IRQ sharing.

**Integration role**
- Serves as the operator guide connecting all patch files and runtime setup into one reproducible troubleshooting flow.

**Risks**
- Intercepting all PCI read/write paths is explicitly described as slow and potentially hang-inducing.
- Behavior may differ by workload (reported stable for digital TV, hanging with analog TV).
- IRQ sharing prevents passthrough visibility.

**Study notes**
- This is historical (`pci-assign` era QEMU); map concepts to modern VFIO flows when comparing with current systems.

---

## `sources/multimedia/v4l-utils/contrib/pci_traffic/disconnect_usb.sh`

**Purpose**
- Unbinds USB host controllers from `ehci_hcd`/`uhci_hcd` and binds selected functions to `pci-stub` to reduce IRQ conflicts before passthrough sniffing.

**Important symbols/configuration**
- Iterates function numbers `0..7`.
- Targets hardcoded BDF patterns:
  - `0000:00:1d.$i`
  - `0000:00:1a.$i`
- Sysfs control paths:
  - `/sys/bus/pci/drivers/{ehci_hcd,uhci_hcd}/unbind`
  - `/sys/bus/pci/drivers/pci-stub/bind`

**Dependencies**
- Linux sysfs PCI driver bind/unbind interfaces.
- Presence of these controller addresses and driver names on host.

**Integration role**
- Operational prep step referenced by README’s IRQ-conflict section.

**Risks**
- Highly platform-specific; wrong BDF assumptions can fail or disrupt host USB.
- No checks/error handling; may partially apply silently.
- Can detach input/peripherals on test machine.

**Study notes**
- Treat as disposable lab script, not general automation.

---

## `sources/multimedia/v4l-utils/contrib/pci_traffic/kvm-allow-assigned-different-than-4K.patch`

**Purpose**
- Enables passthrough of devices with non-4K-aligned MMIO BAR sizes by adding a slow userspace-mapped BAR path instead of hard-failing.

**Important symbols/configuration**
- New slow handlers:
  - `slow_bar_read{b,w,l}`
  - `slow_bar_write{b,w,l}`
  - dispatch arrays `slow_bar_read[]`, `slow_bar_write[]`
- New mapping function: `assigned_dev_iomem_map_slow(...)`.
- In `assigned_dev_register_regions(...)`:
  - introduces `slow_map` flag when `cur_region->size & 0xFFF`.
  - keeps ROM slot (`PCI_ROM_SLOT`) alignment as fatal.
  - chooses BAR mapper via conditional:
    - `slow_map ? assigned_dev_iomem_map_slow : assigned_dev_iomem_map`
- Changes `mmap` length from page-rounded size to `cur_region->size` for this path.

**Dependencies**
- QEMU internals: `AssignedDevice`, `AssignedDevRegion`, `PCIRegion`, `cpu_register_io_memory`, `cpu_register_physical_memory`, MSI-X mapping fields.
- Debug macro presence for trace output.

**Integration role**
- Foundational patch that removes a passthrough blocker for small BAR devices; later patches build on this behavior for logging.

**Risks**
- Performance hit from callback-based MMIO.
- Pointer arithmetic/alignment assumptions in typed loads/stores can be fragile across architectures.
- Extra mapping logic around MSI-X page must remain consistent with region bounds.

**Study notes**
- Core semantic shift: from “reject non-4K BAR” to “allow with slower emulation path.”

---

## `sources/multimedia/v4l-utils/contrib/pci_traffic/kvm-dev-assign-debug.patch`

**Purpose**
- Turns on and tunes device-assignment debug logging while reducing noisy map-time logs.

**Important symbols/configuration**
- Enables `#define DEVICE_ASSIGNMENT_DEBUG 1`.
- Wraps selected verbose `DEBUG(...)` map prints in `#if 0` (disabled).
- Keeps `slow_map = 1` behavior for non-4K BAR without stderr warning spam (`#if 0` around warning).
- MSI-X write debug format adjusted (casts `addr` to `unsigned long`; format string modified).

**Dependencies**
- Assumes `DEBUG` macro behavior from file.
- Applies on top of previous patch state (`index c99d986..`).

**Integration role**
- Middle patch in sequence: ensures instrumentation is active before redirecting output to file.

**Risks**
- Debug enabled globally can still be high-volume and expensive.
- Format string change (`0x%ux`) is unusual and worth scrutiny for correctness/readability.

**Study notes**
- Intent is selective observability: keep read/write traces, suppress less useful mapping chatter.

---

## `sources/multimedia/v4l-utils/contrib/pci_traffic/write_log_to_file.patch`

**Purpose**
- Redirects debug output from `stderr` to persistent file logging and forces slow-map mode during debug to maximize PCI access visibility.

**Important symbols/configuration**
- Adds `#include <time.h>`.
- Introduces static `FILE *debugfp` and lazy-open in `DEBUG(...)`:
  - opens `/var/log/qemu_hw_pci.log` with `"a+"`
  - prefixes each line with epoch timestamp and function name.
- In `assigned_dev_register_regions(...)`:
  - under `#ifdef DEVICE_ASSIGNMENT_DEBUG`, sets `slow_map = 1` (for all memory BARs in debug mode).
- Adds init-time debug event in `assigned_initfn(...)` for device BDF/ROM context.

**Dependencies**
- Writable logfile path and correct ownership/SELinux policy.
- Previous patch enabling `DEVICE_ASSIGNMENT_DEBUG`.

**Integration role**
- Final observability patch: captures runtime PCI traces in a stable log sink for offline analysis.

**Risks**
- File I/O in hot paths can heavily degrade performance and perturb timing.
- No explicit `fflush`/rotation/close management in macro path; long runs may create large logs.
- If file open fails, debug silently drops output.

**Study notes**
- This patch intentionally trades fidelity/performance for trace completeness; suited to isolated test hosts only.

