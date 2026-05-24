## `sources/base-system/systemd/hwdb.d/ma-medium.txt` (chunk `00005/00005`)

- **Purpose**: This is raw MA-M (IEEE OUI-28) assignment data used as source material for systemd’s OUI hardware database generation.
- **Important symbols/configuration**:
  - `XX-XX-XX (hex)`: base OUI prefix.
  - `N00000-NFFFFF (base 16)`: MA-M subrange (extends the prefix with a 4-bit block selector plus 20-bit space).
  - Followed by organization name, postal address lines, and country code.
  - Same OUI prefix appears multiple times with different subranges/vendors.
- **Dependencies**:
  - systemd’s hwdb update tooling reads this file during OUI database refresh (not runtime-parsed by udev directly).
  - Generated output feeds `20-OUI.hwdb` entries such as `ID_OUI_FROM_DATABASE=...`, then compiled via `systemd-hwdb update` into `hwdb.bin`.
- **Integration role**:
  - Provides vendor-name resolution for MAC/OUI lookups in the udev/hwdb pipeline, improving device metadata visibility.
- **Risks / quality concerns in this chunk**:
  - Starts mid-record (`.)`), so boundary context is incomplete.
  - Numerous data hygiene issues in-source: inconsistent capitalization, typos, odd placeholders (`Select State`, malformed region strings), HTML entities (`&quot;`), mixed Unicode punctuation.
  - Repeated vendor blocks across multiple OUIs (for example frequent `Annapurna labs`) increase dedupe/merge error risk during updates.
  - At least one visibly sparse record (e.g., near `Mavenir Systems, Inc.`) suggests occasional incomplete address payloads.
- **Study notes**:
  - This is the tail chunk (bytes `1048576-1222102`), heavily populated with newer additions and corrections.
  - For debugging actual runtime behavior, validate the corresponding generated entry in `20-OUI.hwdb` first; this source file is an intermediate import layer.

References:  
- https://fossies.org/linux/systemd/hwdb.d/20-OUI.hwdb  
- https://git.esotericnonsense.com/pub/systemd.git/tree/hwdb/ids-update.pl?id=5efd9f72ca2684ea1e22af5fa8771cd5b0524477  
- https://man.archlinux.org/man/core/systemd/systemd-hwdb.8.en
