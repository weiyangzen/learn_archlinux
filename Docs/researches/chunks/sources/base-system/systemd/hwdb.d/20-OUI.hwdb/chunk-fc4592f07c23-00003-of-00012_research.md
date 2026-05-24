### `sources/base-system/systemd/hwdb.d/20-OUI.hwdb` (chunk `00003/00012`)

- **Purpose**
  - This chunk is part of systemd’s hardware database mapping MAC address prefixes to vendor names, via `ID_OUI_FROM_DATABASE`.

- **Key symbols / format**
  - Repeating record shape:
    - `OUI:<hex-prefix>*`
    - `ID_OUI_FROM_DATABASE=<vendor string>`
  - `<hex-prefix>` is variable-length in this chunk (many classic 24-bit OUIs like `0023B9`, plus longer prefixes like `0055DA0`, `0411190`, `04C98B0`), indicating mixed registry granularities represented through hwdb glob keys.
  - Values are plain vendor labels; no additional attributes in this section.

- **What this chunk contains**
  - A very large vendor mapping span (roughly prefixes from `0023B9*` through `08003F*` in this excerpt), including many repeated vendors (for example Cisco, Apple, Huawei, Samsung, Intel, Commscope) and many legacy/industrial org names.
  - The first visible token is truncated (`,Ltd`), confirming this is a mid-file slice and not a standalone-valid file boundary.

- **Dependencies**
  - Consumed by systemd/udev hwdb tooling (`systemd-hwdb` compile + udev hwdb lookup path).
  - Operationally tied to MAC-based device metadata lookup during udev processing.

- **Integration role**
  - Enriches device metadata so userspace tools/rules can expose vendor attribution from MAC prefixes (for diagnostics, inventory, policy rules, logging, etc.).
  - Acts as a static data source, not executable logic.

- **Risks / quality concerns observed**
  - **Data drift/staleness:** vendor ownership and naming can change over time.
  - **Inconsistent naming/noise:** mixed punctuation/casing, occasional typos, HTML entities (for example `&amp;`), and odd spacing can hurt downstream normalization.
  - **Ambiguity/overlap potential:** variable prefix lengths rely on hwdb match precedence; incorrect precedence handling could mis-attribute vendors.
  - **“Private” entries:** intentional non-attribution for some prefixes may reduce usefulness in strict inventory workflows.

- **Study notes**
  - Treat this file as authoritative lookup data, not business logic.
  - When debugging vendor attribution, verify:
    - exact MAC prefix normalization,
    - hwdb compile/update status,
    - longest/specific match behavior for overlapping prefixes,
    - whether the prefix is marked `Private` in this dataset.
