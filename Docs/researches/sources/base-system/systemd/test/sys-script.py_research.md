# Research: sources/base-system/systemd/test/sys-script.py

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/systemd/test/sys-script.py`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/systemd/test/sys-script.py/chunk-1c6d0b55828b-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/systemd/test/sys-script.py/chunk-1c6d0b55828b-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/systemd/test/sys-script.py/chunk-1c6d0b55828b-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/systemd/test/sys-script.py/chunk-1c6d0b55828b-00004-of-00005_research.md` |
| 5 | 1048576-1190558 | `Docs/researches/chunks/sources/base-system/systemd/test/sys-script.py/chunk-1c6d0b55828b-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-1c6d0b55828b-00001-of-00005`

### `sources/base-system/systemd/test/sys-script.py` (chunk `1c6d0b55828b-00001-of-00005`)

**Purpose**
- Builds a synthetic `sys/` tree inside a caller-provided target directory for tests.
- Emulates many Linux sysfs/debugfs nodes with realistic permissions and payloads, especially `/sys/kernel/slab/*`, `/sys/kernel/debug/*`, `/sys/kernel/uids/*`, `/sys/power/*`, and `/sys/firmware/memmap/*`.

**Important symbols/configuration**
- `d(path, mode)`: mkdir helper with explicit mode.
- `l(path, src)`: symlink helper (defined here; not used in this chunk).
- `f(path, mode, contents)`: write binary contents then chmod.
- CLI contract:
- Requires one arg `<target dir>`.
- Exits if target dir missing.
- `chdir` into target, deletes pre-existing `sys/` via `shutil.rmtree`, then recreates fixture from scratch.
- Uses octal modes (`0o775`, `0o664`, etc.) to mimic kernel pseudo-file permissions.
- Stores many multi-line `alloc_calls`/`free_calls` blobs under slab caches to simulate allocator trace data.
- Chunk ends mid-write (`sys/firmware/...`), so file construction continues in later chunks.

**Dependencies**
- Standard library only: `os`, `shutil`, `sys`.
- No external modules, no runtime kernel/sysfs dependency (data is fully synthetic).

**Integration role**
- Acts as deterministic test data generator for systemd tests that parse/interact with sysfs-like structures.
- Provides broad coverage across memory caches, block/network/filesystem/kernel debug nodes, likely for robustness of parsers and status collectors under realistic-but-static input.

**Risks**
- Very large hardcoded fixture is brittle and hard to review.
- Data likely kernel-version-specific; parser tests may overfit to this snapshot.
- Destructive behavior (`rmtree('sys')`) is safe only within controlled test targets.
- Permission/format assumptions may differ on non-Linux filesystems or unusual umask behavior.

**Study notes**
- Treat this as a fixture compiler, not business logic.
- For understanding consumers, map which tests read which subtree (`slab`, `debug/bdi`, `uids`, `memmap`) to identify minimal required fixture shape.
- Later chunks are needed to confirm full tree completion and whether `l()` gets used.

### Chunk 2: `chunk-1c6d0b55828b-00002-of-00005`

### `sources/base-system/systemd/test/sys-script.py` (chunk `00002/00005`)

**Purpose (chunk-level)**
- This segment is a large fixture-construction block that populates a synthetic `sysfs` tree via helper calls like `d(...)`, `f(...)`, and `l(...)`.
- It models a realistic ThinkPad-era Linux hardware/firmware environment: ACPI tables, firmware memory map, PCI/USB/SCSI buses, driver bindings, and loaded kernel modules.

**Important symbols/configuration seen**
- `f('sys/firmware/acpi/tables/...', ...)` stores raw ACPI blobs (`DSDT`, `SSDT*`, `FACP`, `APIC`, `HPET`, etc.), including binary AML content.
- `sys/firmware/memmap/*` and `sys/firmware/edd/*` encode firmware memory ranges and EDD boot-disk metadata.
- Bus topology is represented mostly via symlinks:
  - `sys/bus/{pci,acpi,usb,scsi,platform,pnp,serio}/devices/*`
  - `sys/bus/*/drivers/*` with bound-device links.
- Module state is heavily enumerated under `sys/module/*` (`initstate`, `refcnt`, `parameters`, `sections`, `notes`), including ThinkPad-related modules (`thinkpad_acpi`, `thinkpad_hwmon`) and many storage/network/audio modules.
- Notable fixed values appear (e.g., `cfg80211 ieee80211_regdom=US`, many `drivers_autoprobe=1`, ACPI interrupt counters).

**Dependencies and integration role**
- Depends on fixture helper primitives (`d/f/l`) defined elsewhere in the file to materialize directories/files/symlinks.
- Serves as high-fidelity input for tests that parse kernel/sysfs state (firmware, buses, modules, hotkeys, power/thermal paths) without needing real hardware.
- Integration appears broad: this single fixture can drive multiple subsystems’ tests by offering cross-linked device-driver-module relationships.

**Risks / maintenance concerns**
- Very high brittleness and review cost due to massive embedded binary/text blobs and path volume.
- Easy to introduce silent inconsistencies (broken symlinks, mismatched module-driver-device relations, stale ACPI/module values).
- Hard to understand intent of individual entries without tooling; fixture changes can cause wide test fallout.

**Study notes**
- Read this chunk as data, not logic: the core behavior is in tree shape and value realism.
- For analysis/debugging, focus on path families (`sys/firmware`, `sys/bus/*`, `sys/module/*`) and cross-link integrity rather than raw AML bytes.
- If extending tests, prefer adding minimal targeted fixture slices instead of expanding this monolith unless full-system realism is required.

### Chunk 3: `chunk-1c6d0b55828b-00003-of-00005`

### `sources/base-system/systemd/test/sys-script.py` (chunk `chunk-1c6d0b55828b-00003-of-00005`)

**Purpose (in this chunk)**
- This chunk is a large static fixture builder for a Linux `sysfs` tree, likely used by systemd tests that need deterministic hardware/kernel metadata.
- It encodes a realistic machine snapshot (kernel/module/device/class topology) rather than generating data dynamically.

**Important symbols / configuration patterns**
- Repeated helper calls (defined outside this chunk):
  - `d(path, mode)` create directory
  - `f(path, mode, bytes)` create file with exact bytes
  - `l(path, target)` create symlink
- Heavy use of canonical sysfs attributes:
  - `uevent`, `modalias`, `idVendor`, `idProduct`, `class`, `resource`, `config`, `power/*`
  - USB descriptors/endpoints (`usb_endpoint/*`, `bEndpointAddress`, `bmAttributes`, `wMaxPacketSize`)
  - CPU topology/freq/idle (`sys/devices/system/cpu/*`)
- Includes raw binary-ish payloads (`config`, `descriptors`, `nvram`) and exact permissions.

**Dependencies and data modeled**
- Kernel module view: `ipv6`, `microcode`, `usbcore`, `intel_agp`, `evdev`, etc.
- Class graph: `net`, `block`, `tty`, `input`, `sound`, `scsi_*`, `usb_*`, `leds`, etc.
- Device tree + buses: `pnp0`, `pci0000:00`, USB UHCI/EHCI controllers, PCIe root ports.
- Concrete peripheral chains:
  - USB flash disk via `usb-storage` -> SCSI host/target/device -> block `sdb/sdb1`
  - Nokia composite USB device (many interfaces, multiple `cdc_acm` bindings, `ttyACM0`)
  - Bluetooth/biometric USB devices and endpoints

**Integration role**
- Serves as a golden, high-fidelity sysfs fixture for tests that parse/enumerate devices, infer relationships (symlinks), and react to subsystem metadata.
- Enables test coverage across multiple subsystem interactions (PCI/USB/SCSI/TTY/network/power) in one snapshot.

**Risks / maintenance concerns**
- Extremely brittle to edit manually: one typo in path, mode, symlink, or descriptor can silently invalidate test assumptions.
- Snapshot appears legacy (e.g., old kernel strings), so behavior may diverge from modern kernels/devices.
- Huge embedded blobs reduce readability and make intent hard to review.
- Partial chunk boundaries here (starts/ends mid-token) mean local consistency can’t be fully validated from this slice alone.

**Study notes**
- Treat this as fixture data, not logic: understand consumers first, then trace only relevant subtree(s).
- For debugging tests, follow chains:
  1. `sys/class/*` symlink
  2. target under `sys/devices/*`
  3. driver binding (`.../driver`)
  4. `uevent/modalias` and endpoint/interface attributes
- Candidate refactor direction (if touched later): split fixture by subsystem (CPU, PCI, USB, SCSI) and keep binary blobs in external data files to reduce script noise.

### Chunk 4: `chunk-1c6d0b55828b-00004-of-00005`

## `sources/base-system/systemd/test/sys-script.py` (chunk `00004/00005`)

### Purpose
This chunk is a large **sysfs fixture builder**: it enumerates synthetic filesystem nodes with helper calls like `f(...)` (file), `d(...)` (directory), and `l(...)` (symlink). It models a realistic Linux hardware tree for test consumption rather than runtime logic.

### Important symbols / configuration seen in this chunk
- Core constructors: `f`, `d`, `l` repeatedly define content, modes, and links.
- Heavy population under `sys/devices/...` for:
  - PCI hierarchy (`0000:00:*`, bridges, endpoints, `resource`, `config`, `uevent`, `modalias`)
  - Network devices (`eth0`, `wlan0`, `wmaster0`, `lo`) with statistics and wireless attrs
  - USB host/device/interface/endpoint trees (`usb1`, `usb2`, `usb3`, hub + HID mouse path)
  - Storage stack (`ahci`/`ata_piix`, SCSI hosts/devices, block `sda`, `sr0`, partitions)
  - Virtual classes (`virtual/mem`, `virtual/misc`, `virtual/vc`, `virtual/bdi`, `virtual/dmi`)
- Test-oriented oddities:
  - Special filenames (`test:colon+plus`)
  - Whitespace-sensitive contents (`WHITE  SPACE   \n`)
  - Empty files and NUL-terminated payloads (`\x00`)
  - Very large/binary `config` blobs
  - High/atypical device numbers (`misc-fake89999`)

### Dependencies
- Relies on a test harness that provides `f/d/l` primitives and materializes this tree.
- Relies on consumers that parse Linux sysfs conventions (`uevent`, `modalias`, `subsystem` symlinks, class links).

### Integration role
This fixture chunk provides the **realistic device graph** needed for systemd-side tests that walk sysfs and derive metadata (bus/class relationships, driver binding, device IDs, interface characteristics, and block/USB topology).

### Risks
- Highly brittle to parser assumptions: unusual filenames, embedded NULs, and whitespace can break naive parsing.
- Large static payload increases maintenance cost and obscures intent.
- Data appears kernel-era-specific (e.g., legacy drivers/attributes), so expectations may drift from modern sysfs behavior.
- Binary/config blobs are opaque, making regressions hard to diagnose.

### Study notes
- Treat it as a **topology dataset**, not executable logic.
- Track relationships via `subsystem`/`device` symlinks first; then layer `uevent` and `modalias`.
- Pay attention to edge-case nodes intentionally inserted for parser robustness.
- For future analysis, map this chunk to specific test cases that consume these paths to identify which subtrees are essential vs legacy ballast.

### Chunk 5: `chunk-1c6d0b55828b-00005-of-00005`

### `sources/base-system/systemd/test/sys-script.py` (chunk `00005/00005`)

- **Purpose (inferred from chunk):** this tail section is a large, declarative synthetic `/sys` fixture builder for systemd tests, emitting directories/files/symlinks to model a realistic Linux device tree.
- **Core symbols used here:** repeated calls to `d(...)`, `f(...)`, `l(...)` (likely “make dir/file/link” helpers defined earlier), with `# fmt: on` closing a long formatter-disabled literal block.
- **Configuration/data patterns:**
  - Heavy `uevent` payload modeling (`MAJOR/MINOR`, `DEVTYPE`, `DRIVER`, `MODALIAS`, `DEVNAME`).
  - Class linkage via `subsystem` symlinks (`class/input`, `class/tty`, `class/block`, etc.).
  - Device identity and capabilities in nested nodes (`id/*`, `capabilities/*`, `power/wakeup`).
  - Realistic platform/ACPI topology (`LNXSYSTM:00`, `PNP*`, `ACPI*`, `LNX*`) and input stacks (`event*`, `mouse*`).
- **Important modeled subsystems in this chunk:**
  - `virtual/*`: misc, vtconsole, input, thermal, block, graphics, tty.
  - Block edge cases: `fake!blockdev0` with `DEVNAME=fake/blockdev0`; `md0` raid metadata (`degraded=1`, `level=raid1`).
  - Power/input devices: AC adapter + battery `power_supply`, lid/sleep/power buttons, ThinkPad hotkeys/LEDs/rfkill/hwmon.
  - Legacy platform buses: `i8042` keyboard/trackpoint (`serio0/1`), `serial8250`, `vesafb`, `pcspkr`, dock.
- **Dependencies and integration role:**
  - Depends on sysfs-like semantic consistency across entries (path structure, symlink targets, uevent keys).
  - Serves as integration test substrate for components that enumerate/parse device metadata and resolve parent-child/class relationships.
  - Likely exercises naming/escaping and rule behavior across heterogeneous buses (ACPI/platform/virtual/serio/block/input).
- **Risks / maintenance concerns:**
  - Very large static fixture is brittle and hard to review; small typos can silently alter test intent.
  - Ordering may matter if tests assume deterministic traversal from this exact emitted tree.
  - Snapshot realism can drift from modern kernels/drivers.
  - Non-trivial edge literals (e.g., `brightness` values containing `\x00`) can break naive parsers.
- **Study notes:**
  - Treat this chunk as fixture data, not logic-heavy code; analysis value is in schema/pattern coverage.
  - Track “special-case” entries (`fake!blockdev0`, degraded `md0`, ThinkPad-specific nodes) since they are likely intentional regression targets.
  - For full understanding, cross-read earlier chunks for helper implementations and the test entrypoints consuming this generated tree.
