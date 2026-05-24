# Research: sources/base-system/systemd/test/dmidecode-dumps/Lenovo-Thinkcentre-m720s.bin.txt

Source group: `group-008901-04af009a5819`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/dmidecode-dumps/.gitattributes`
- **Purpose:** Declares handling for fixture binaries in this test directory.
- **Important symbols/config:** `/*.bin binary generated` marks all top-level `.bin` files as binary and generated.
- **Dependencies:** Git attributes behavior (diff/merge/text handling).
- **Integration role:** Keeps SMBIOS dump fixtures from being treated as normal text in VCS workflows.
- **Risks:** Binary/generated flags can hide meaningful fixture drift in reviews if contributors rely on text diffs only.
- **Study notes:** Pair this with `.bin.txt` companions for human-readable review.

### `sources/base-system/systemd/test/dmidecode-dumps/HP-Z600.bin`
- **Purpose:** Raw SMBIOS/DMI dump fixture from an HP Z600 workstation.
- **Important symbols/config:** Contains `_SM_`/`_DMI_` signatures, vendor/model strings, BIOS string (`786G4 v03.54`), dual `Intel Xeon X5650`, many connector/device labels, sensor/fan/temperature names, and DIMM slot records.
- **Dependencies:** SMBIOS decoder logic used by systemd test tooling.
- **Integration role:** Input corpus for parser/regression tests, especially server/workstation-era SMBIOS content.
- **Risks:** Binary/opaque fixture; OEM quirks and non-printable bytes can trigger parser edge cases.
- **Study notes:** Compare with `HP-Z600.bin.txt` to understand exactly which memory-related fields are asserted.

### `sources/base-system/systemd/test/dmidecode-dumps/HP-Z600.bin.txt`
- **Purpose:** Golden decoded memory view for `HP-Z600.bin`.
- **Important symbols/config:** `MEMORY_ARRAY_*`, `MEMORY_DEVICE_*`, `MEMORY_ARRAY_NUM_DEVICES=7`; includes ECC type, 8 GiB DIMMs, empty slots (`PRESENT=0`), and a `SYSTEM ROM` flash device represented as memory device 6.
- **Dependencies:** Stable key naming/ordering from dmidecode-style export path.
- **Integration role:** Expected-output fixture for automated comparison in tests.
- **Risks:** Brittle if parser formatting, unit conventions, or inclusion rules change.
- **Study notes:** Good case for odd-but-valid outcomes (flash-as-memory-device, duplicate array entries, partial device fields for empty slots).

### `sources/base-system/systemd/test/dmidecode-dumps/Lenovo-ThinkPad-X280.bin`
- **Purpose:** Raw SMBIOS 3.x fixture from ThinkPad X280.
- **Important symbols/config:** `_SM3_` entry, model/board IDs, BIOS strings (`N20ET56W`/`N20HT28W`), CPU string (`i5-8250U`), cache records, many “Not Available” connector labels, ME/firmware/vPro related OEM strings.
- **Dependencies:** SMBIOS 3 decoder path and OEM type handling.
- **Integration role:** Laptop-oriented fixture with SMBIOS3 layout and OEM-heavy string tables.
- **Risks:** High OEM noise and placeholder text can expose fragile assumptions in string parsing.
- **Study notes:** Use with `.bin.txt` to isolate memory assertions from broader platform metadata.

### `sources/base-system/systemd/test/dmidecode-dumps/Lenovo-ThinkPad-X280.bin.txt`
- **Purpose:** Golden memory decode for X280 fixture.
- **Important symbols/config:** Max capacity `34359738368` (32 GiB), two SODIMM devices (4 GiB each), DDR4-2400, configured voltage `1`, `MEMORY_ARRAY_NUM_DEVICES=2`.
- **Dependencies:** Memory-device decoding and normalization logic.
- **Integration role:** Verifies clean dual-channel laptop memory reporting.
- **Risks:** Small fixture scope may miss multi-slot/empty-slot behaviors handled elsewhere.
- **Study notes:** Useful baseline case with minimal ambiguity and no absent-device entries.

### `sources/base-system/systemd/test/dmidecode-dumps/Lenovo-Thinkcentre-m720s.bin`
- **Purpose:** Raw SMBIOS 3.x fixture from ThinkCentre M720s desktop.
- **Important symbols/config:** `_SM3_` entry, BIOS `M1UKT59A`, CPU `i5-8600K`, multiple DIMM slots, TPM 2.0/Infineon strings, extensive onboard connector labels, firmware version info blocks, multilingual language table (`en|US`, `fr|FR`, `zh|CN`).
- **Dependencies:** Parser support for SMBIOS3 + OEM/firmware records.
- **Integration role:** Rich desktop fixture exercising broader hardware inventory and mixed memory population.
- **Risks:** Dense OEM sections and placeholder strings (`Default string`, `To Be Filled By O.E.M.`) can cause noisy or unstable decoding if filtering changes.
- **Study notes:** Good stress case for separating standardized memory fields from vendor-specific noise.

### `sources/base-system/systemd/test/dmidecode-dumps/Lenovo-Thinkcentre-m720s.bin.txt`
- **Purpose:** Golden memory decode for M720s fixture.
- **Important symbols/config:** Max capacity `68719476736` (64 GiB), four device slots with one absent (`MEMORY_DEVICE_2_PRESENT=0`), mixed SPD speed (`2667`/`2400`) and configured speed (`2400`), voltage fields present, mixed rank values.
- **Dependencies:** Correct handling of absent slots and per-DIMM speed/voltage fields.
- **Integration role:** Regression target for desktop DIMM topology and mixed-module normalization.
- **Risks:** Manufacturer/code formatting (`Samsung` vs `859B`) may vary across decoders and can be fragile in strict comparisons.
- **Study notes:** Strong fixture for validating that configured speed is not conflated with module-rated speed.

