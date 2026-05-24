## CHUNK Notes — `sources/virtualization-containers/libvirt/po/en_GB.po` (`chunk-0ba110cbe835-00002-of-00005`)

### Purpose
This chunk is a middle slice of libvirt’s `en_GB` gettext catalog, containing user-facing diagnostics/help text (mostly `H` through `T`) for daemon/runtime errors and virsh CLI output.

### Important symbols and formatting conventions
- `msgid` = source string key used by libvirt code paths.
- `msgstr` = British-English localized output.
- Flags seen here:
  - `#, c-format`: positional printf placeholders like `%1$s`, `%2$d` must stay type/order-safe.
  - `#, sh-format`: shell-style expansions (for helper scripts).
  - `#, fuzzy`: translation may be stale/needs review.
- Many `msgstr ""` entries are untranslated in this locale file (will usually fall back to `msgid` at runtime).
- Multiline strings and embedded `\n` indicate exact CLI formatting requirements.

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgfmt`, runtime locale loading).
- libvirt/virsh code emitting these message IDs across multiple drivers (QEMU, Xen, bhyve, VBox, VZ, networking/storage/node subsystems).
- Strict coupling to C format specifiers and argument typing from libvirt source.

### Integration role
- Centralizes UX text for validation failures, capability checks, authorization gates, migration compatibility, and device-model constraints.
- Provides consistent messaging across daemon APIs and virsh commands (e.g., “requires authorization”, “not supported by this QEMU binary”, “Invalid/Missing …”).

### Risks in this chunk
- Placeholder mismatch risk in translated strings (`%1$s/%1$d/%1$zu`), which can cause runtime formatting bugs.
- `fuzzy` entries may be semantically outdated versus current code behavior.
- Empty `msgstr` values reduce localization completeness.
- Inconsistent terminology/spelling variants (e.g., “datacenter/datacentre”, capitalization) can create UX inconsistency.
- Messages about security/migration compatibility are high-impact; wording drift can mislead operators.

### Study notes
- The chunk is heavily dominated by:
  - input/schema validation (`Invalid …`, `Missing …`, `Malformed …`);
  - platform/driver capability constraints (`Only … supported`, `… not supported by this QEMU binary`);
  - migration/source-target compatibility checks (`Target … does not match source …`);
  - authorization controls (`… requires authorization`).
- For deeper source research, cross-reference these `msgid`s against emitting C files to map each message to subsystem and code path.
