### `sources/base-system/systemd/hwdb.d/20-OUI.hwdb` (chunk `chunk-fc4592f07c23-00002-of-00012`)

- **Purpose**
  - This chunk is a large vendor lookup table mapping MAC address prefixes to vendor names via hwdb properties.
  - It supports device identity enrichment (e.g., assigning `ID_OUI_FROM_DATABASE`) from network interface MAC OUIs.

- **Important symbols / format**
  - Match lines: `OUI:<hex-prefix>*`
  - Data lines: `ID_OUI_FROM_DATABASE=<vendor>`
  - Prefix lengths vary:
    - Standard 24-bit OUI style (e.g., `00125A*`)
    - Longer sub-allocations (e.g., `001BC5000*`) indicating finer-grained assignments.
  - `*` indicates prefix match.
  - The first visible line (`D_OUI_FROM_DATABASE=...`) looks like a chunk-boundary artifact or malformed/truncated context.

- **Dependencies**
  - Consumed by systemd hwdb tooling and udev hwdb lookup path.
  - Operationally tied to hwdb compilation/update workflows (e.g., system database generation).

- **Integration role**
  - Acts as static data, not executable logic.
  - Feeds udev/system metadata so tools and logs can show vendor names for network hardware based on MAC prefixes.

- **Risks / quality concerns in this chunk**
  - Data hygiene issues are visible: inconsistent casing/spelling, legacy company names, occasional generic values (`Private`), and possible truncations.
  - Duplicate vendor coverage across many prefixes is expected but increases maintenance load.
  - Mixed prefix specificity means match precedence matters; incorrect ordering/lookup rules could resolve to less-specific entries.
  - As this is a partial chunk, local anomalies may be from chunk slicing, not actual file defects.

- **Study notes**
  - Treat as authoritative mapping data; avoid “cleanups” that change semantics unless validated against upstream source.
  - If editing, preserve exact hwdb syntax and prefix/value pairing.
  - For debugging lookup behavior, verify longest-prefix behavior and final compiled hwdb output rather than only raw text.
