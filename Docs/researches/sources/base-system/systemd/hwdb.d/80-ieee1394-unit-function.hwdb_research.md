# Research: sources/base-system/systemd/hwdb.d/80-ieee1394-unit-function.hwdb

Source group: `group-008432-b5bb702cf9bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/hwdb.d/80-ieee1394-unit-function.hwdb`
- **Purpose:** Maps IEEE1394/FireWire node+unit identifiers to udev properties, mainly `IEEE1394_UNIT_FUNCTION_{MIDI,AUDIO,VIDEO}` plus vendor/model naming.
- **Important symbols/config:**  
  - Match keys use both custom node form (`ieee1394:node:ven...units...`) and kernel-alias form (`ieee1394:ven...sp...ver...`).  
  - Case rules are explicit: custom-key hex must be lowercase; alias matching is case-insensitive.  
  - Wildcards handle multi-unit nodes and legacy ROM layouts.  
  - `IEEE1394_UNIT_FUNCTION_VIDEO=0` entries are used to override broad default video assumptions.
- **Dependencies:** Consumed by `systemd-hwdb` compilation and later by `udevd`; depends on kernel-exported IEEE1394 modalias/sysfs metadata.
- **Integration role:** Device classification here influences ownership/permissions and feature tagging for FireWire character devices and user-space behavior.
- **Risks:** Large manual table is drift-prone; broad wildcard matches can misclassify; legacy/backward-compat entries can conflict with newer, more specific hardware behavior.
- **Study notes:** Structured in blocks by protocol family (AV/C, DICE, vendor families, multi-unit edge cases); comments encode historical kernel quirks and should be treated as part of behavior.

### `sources/base-system/systemd/hwdb.d/82-net-auto-link-local.hwdb`
- **Purpose:** Marks specific USB networking gadgets as link-local-only.
- **Important symbols/config:** `ID_NET_AUTO_LINK_LOCAL_ONLY=1` for selected USB VID:PID patterns (Prolific USB links and BMC/OpenBMC gadget links).
- **Dependencies:** Applied through hwdb lookup during udev processing; complements `82-net-auto-link-local.rules` (driver-based matching).
- **Integration role:** Prevents inappropriate global routing assumptions on point-to-point gadget links.
- **Risks:** Pattern list is small and static; new gadget IDs may be missed until manually added.
- **Study notes:** Purely identifier-driven policy; no protocol introspection.

### `sources/base-system/systemd/hwdb.d/README`
- **Purpose:** Explains this directory’s contract: text hwdb sources compiled into binary database.
- **Important symbols/config:** References `systemd-hwdb(8)`, `hwdb(7)`, `systemd-udevd.service(8)`, and `systemd-analyze cat-config udev/hwdb.d`.
- **Dependencies:** Build/install tooling and runtime `systemd-hwdb update`.
- **Integration role:** Entry point for contributors; clarifies that files are indirect inputs, not read directly by udev.
- **Risks:** Minimal; mostly documentation.
- **Study notes:** Use this as canonical scope statement before editing generators/data files.

### `sources/base-system/systemd/hwdb.d/acpi-update.py`
- **Purpose:** Generates ACPI/PNP vendor hwdb entries from CSV registries.
- **Important symbols/config:**  
  - `read_table()` loads CSV, skips header, sorts by ID (`row[1]`), prints `acpi:<ID>*:` and `ID_VENDOR_FROM_DATABASE=...`.  
  - Strips trailing whitespace from both vendor and ID fields.
- **Dependencies:** Python stdlib `csv`; expects `acpi_id_registry.csv` and `pnp_id_registry.csv` in cwd.
- **Integration role:** Data-ingest helper for maintaining generated ACPI vendor hwdb content.
- **Risks:** Uses `open()` without context manager; writes to stdout only; assumes CSV column order and well-formed rows.
- **Study notes:** Regeneration pipeline is simple and deterministic; easy to diff output for data updates.

### `sources/base-system/systemd/hwdb.d/acpi_id_registry.csv`
- **Purpose:** Source registry mapping ACPI 4-char IDs to company names with approval dates.
- **Important symbols/config:** Columns: `Company`, `ACPI ID`, `Approved On Date`; includes recent IDs up to 2026.
- **Dependencies:** Consumed by `acpi-update.py`.
- **Integration role:** Provides authoritative vendor labels for ACPI IDs in generated hwdb.
- **Risks:** Upstream data quality issues (naming variants, punctuation, stale/duplicate entities) propagate directly to hwdb labels.
- **Study notes:** Keep as external-data mirror; avoid manual semantic cleanup unless policy explicitly requires normalization.

### `sources/base-system/systemd/hwdb.d/ids_parser.py`
- **Purpose:** Parses upstream ID databases (USB/PCl/SDIO/OUI) and emits multiple generated `20-*.hwdb` files.
- **Important symbols/config:**  
  - Grammar builders: `usb_ids_grammar`, `pci_ids_grammar`, `sdio_ids_grammar`, `oui_grammar`.  
  - Generators: `usb_vendor_model`, `usb_classes`, `pci_vendor_model`, `pci_classes`, `sdio_vendor_model`, `sdio_classes`, `oui`.  
  - `add_item()` keeps first duplicate and logs ignored duplicates.
- **Dependencies:** `pyparsing`, `re`, `sys`, local source files (`usb.ids`, `pci.ids`, `sdio.ids`, `ma-*.txt`).
- **Integration role:** Central generator for the large “notest” hwdb datasets listed in Meson.
- **Risks:** Parser performance/scalability; duplicate handling may hide upstream conflicts; command-line path assumptions; sdio path in `__main__` uses `pci_ids_grammar()` (works for current format but is coupling-by-accident risk).
- **Study notes:** Output headers explicitly record data origin URLs; this file defines transformation policy, not just parsing.

### `sources/base-system/systemd/hwdb.d/meson.build`
- **Purpose:** Build/install/test orchestration for hwdb source files and generated artifacts.
- **Important symbols/config:**  
  - `hwdb_files_notest` vs `hwdb_files_test` split.  
  - `ENABLE_HWDB` gate for install/update behavior.  
  - `custom_target` for `60-autosuspend-chromiumos.hwdb`.  
  - `test('parse-hwdb', parse_hwdb.py, args: [hwdb_files_test, auto_suspend_rules])`.  
  - `run_target('update-hwdb', ...)` and `run_target('update-hwdb-autosuspend', ...)`.
- **Dependencies:** Meson config vars (`conf`, `want_tests`, `install_sysconfdir`, paths/scripts), Python parser test script.
- **Integration role:** Defines what ships, what gets syntax-checked, and post-install db update behavior.
- **Risks:** “notest” generated files bypass parser test coverage; install script runs `systemd-hwdb update` only when not in `DESTDIR`.
- **Study notes:** If adding new hwdb files, decide explicitly whether they enter test set or notest set.

### `sources/base-system/systemd/hwdb.d/parse_hwdb.py`
- **Purpose:** Validates hwdb syntax and selected semantic constraints for test-target hwdb files.
- **Important symbols/config:**  
  - `hwdb_grammar()` parses match/property groups.  
  - `property_grammar()` whitelists allowed property names and value shapes.  
  - Checks: duplicate matches/properties, pattern validation (`usb/pci/bluetooth`), mount matrix sanity, keycode validity, wheel-click dependency rules.
- **Dependencies:** `pyparsing` (required), `evdev.ecodes` (optional), `glob/os/sys`.
- **Integration role:** Quality gate invoked by Meson `parse-hwdb` test.
- **Risks:** Validation is partial by design (limited match-prefix checks, curated property set); optional `evdev` absence weakens keycode checking; global `ERROR` state is simple but coarse.
- **Study notes:** Parser whitespace/config decisions are strict and easy to break; update grammar when introducing new property keys in hwdb files.

### `sources/base-system/systemd/hwdb.d/pnp_id_registry.csv`
- **Purpose:** Source registry mapping 3-char PNP IDs to companies/dates.
- **Important symbols/config:** Columns: `Company`, `PNP ID`, `Approved On Date`; very large historical dataset with mixed formatting quality.
- **Dependencies:** Consumed by `acpi-update.py` together with ACPI registry.
- **Integration role:** Expands `acpi:*` vendor identification coverage beyond ACPI-native IDs.
- **Risks:** Contains legacy anomalies (whitespace artifacts, casing inconsistencies, odd punctuation); generator currently does minimal cleanup, so output inherits quirks.
- **Study notes:** Because of size, review changes via sorted/diff-based workflows; avoid manual edits unless syncing from authoritative source.

### `sources/base-system/systemd/hwdb.d/sdio.ids`
- **Purpose:** Local SDIO vendor/device/class ID database used to generate SDIO hwdb mappings.
- **Important symbols/config:**  
  - Vendor/device blocks (tab-indented devices).  
  - Class section prefixed by `C <hex> <name>`.
- **Dependencies:** Parsed by `ids_parser.py` to produce `20-sdio-vendor-model.hwdb` and `20-sdio-classes.hwdb`.
- **Integration role:** Supplies SDIO naming and class decoding for udev metadata enrichment.
- **Risks:** Manual sorted list can drift; formatting (tabs, class syntax) is parser-sensitive.
- **Study notes:** Comments define canonical syntax; keep ordering and indentation strict to preserve parser compatibility.

