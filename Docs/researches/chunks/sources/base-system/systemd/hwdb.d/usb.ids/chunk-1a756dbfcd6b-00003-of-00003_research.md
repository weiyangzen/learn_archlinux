## `sources/base-system/systemd/hwdb.d/usb.ids` (chunk `1a756dbfcd6b-00003-of-00003`)

### Purpose
This chunk is the tail of a large static USB identification database. It maps numeric USB identifiers to human-readable names so tooling can display meaningful vendor/device/class labels instead of raw hex IDs.

### Important symbols / configuration patterns
- **Vendor entries**: `hhhh  Vendor Name` (4-hex vendor ID, no indent).
- **Product entries**: `\thhhh  Product Name` (tab-indented under a vendor).
- **Comment lines**: `# ...` for structure notes and caveats.
- **Class taxonomy blocks** at the end, keyed by prefixes:
  - `C` = USB class/subclass/protocol
  - `AT` = Audio terminal types
  - `HID` = HID descriptor types
  - `R` = HID report item types
  - `BIAS`, `PHY` = HID physical descriptor metadata
  - `HUT` = HID usage tables
  - `L` = Language IDs and dialects
  - `HCC` = HID country codes
  - `VT` = Video terminal types

### Dependencies and likely consumers
- Depends on consistent parsing of indentation and record prefixes.
- Consumed by USB-ID aware userland components (e.g., hardware DB/lookup layers and tools that render device names).
- This chunk is data-only: no executable logic, but parser behavior is tightly coupled to format.

### Integration role
- Provides canonical name resolution for many modern/legacy devices (network dongles, cameras, keyboards, dev boards, modems, etc.).
- The class/protocol tables support richer decoding when VID/PID is missing or generic, improving fallback identification paths.

### Risks
- **Format fragility**: tab indentation and token order are semantically meaningful.
- **Data quality drift**: typos, duplicate IDs, outdated naming, and “wrong ID” notes can propagate confusion.
- **Ambiguity**: some IDs are shared/reused across vendors or firmware modes (normal/bootloader/recovery), so name resolution may still be imperfect.
- **Parser edge cases**: very long names, punctuation, and mixed annotations in brackets can break strict parsers.

### Study notes
- Treat this as an append-only reference table where stability matters more than stylistic cleanup.
- If updating entries, preserve exact structural conventions (hex width, indentation, prefix keys).
- For downstream research, compare how class tables (`C`, `HUT`, etc.) are consumed versus VID/PID blocks; they likely have separate parser paths.
