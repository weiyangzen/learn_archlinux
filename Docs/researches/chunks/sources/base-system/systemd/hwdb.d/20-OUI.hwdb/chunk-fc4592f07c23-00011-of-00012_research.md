### `sources/base-system/systemd/hwdb.d/20-OUI.hwdb` (chunk `chunk-fc4592f07c23-00011-of-00012`)

- **Purpose**
  - This chunk is a large vendor lookup table mapping MAC/OUI prefixes to a normalized udev property, `ID_OUI_FROM_DATABASE`.
  - It enables vendor attribution from network hardware addresses.

- **Important symbols / configuration**
  - Match entries use `OUI:<hex-prefix>*` patterns.
  - Matched result sets `ID_OUI_FROM_DATABASE=<vendor name>`.
  - Prefix lengths vary (for example 6 hex chars and longer forms like `C0D3910*`), indicating mixed granularity allocations in one table.
  - This chunk begins and ends mid-stream (`0A0BB*` at start, truncated `OU` at end), so it is a partial slice, not a standalone valid file segment.

- **Dependencies**
  - Relies on systemd hwdb format/parsing and hwdb compilation/loading pipeline.
  - Consumed by udev property resolution for devices that expose MAC addresses.

- **Integration role**
  - Feeds downstream device metadata used by tooling and observability (`udevadm info`, inventory, logs, policy/debug workflows).
  - Acts as a static data source, not executable logic.

- **Risks / quality concerns observed**
  - Data freshness risk: OUI assignments and vendor identities change over time.
  - Naming inconsistency risk: mixed capitalization/spelling/entity encoding (`&amp;`, punctuation variants, “Private” placeholders).
  - Potential ambiguity from repeated/acquired brands and many near-duplicate vendor labels.
  - Very large static table increases maintenance and review difficulty.

- **Study notes**
  - This slice spans prefixes roughly in `C0...` through `E4...`, with dense entries for major vendors (Apple, Huawei, Cisco, Samsung, Intel, Espressif, etc.).
  - The file is effectively a curated external registry snapshot adapted to hwdb key/value format.
