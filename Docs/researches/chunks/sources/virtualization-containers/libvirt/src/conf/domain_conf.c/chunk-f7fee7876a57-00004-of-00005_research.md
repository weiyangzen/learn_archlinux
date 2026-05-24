### `sources/virtualization-containers/libvirt/src/conf/domain_conf.c` (chunk `f7fee7876a57-00004-of-00005`)

**Purpose**
- This chunk is a large part of libvirt’s domain XML serializer and related domain-definition helpers.
- It converts in-memory `virDomainDef` structures (devices, OS config, features, runtime status) into XML, with behavior gated by format flags (`inactive`, `migratable`, `secure`, `status`, etc.).
- It also contains utility logic for compatibility checks, metadata mutation, network “actual” state handling, and config persistence.

**Important symbols and configuration**
- Core format entry points:
  - `virDomainDefFormatInternalSetRootName()` builds full `<domain>` XML.
  - `virDomainNetDefFormat()`, `virDomainGraphicsDefFormat()`, `virDomainHostdevDefFormat()`, `virDomainChrDefFormat()`, etc. format specific devices.
- Key format flags:
  - `VIR_DOMAIN_DEF_FORMAT_INACTIVE`, `..._MIGRATABLE`, `..._SECURE`, `..._STATUS`, `..._ACTUAL_NET`, `..._PCI_ORIG_STATES`, `..._CLOCK_ADJUST`.
- “Actual vs config” network path:
  - `virDomainNetGetActualType()` and related getters unify `<interface>` configured state with runtime-resolved network state.
  - `publicActual` logic in `virDomainNetDefFormat()` decides whether to inline actual state or emit `<actual>`.
- Security/firmware/launch blocks:
  - Loader/NVRAM/varstore format (`virDomainLoaderDefFormat*`, `virDomainVarstoreDefFormat`).
  - Launch security format (`SEV`, `SEV-SNP`, `TDX`) via `virDomainSecDefFormat`.
- Runtime state + persistence:
  - `virDomainObjFormat()`, `virDomainDefSave()`, `virDomainObjSave()`, `virDomainDeleteConfig()`.

**Dependencies observed**
- Heavy use of libvirt internal helpers:
  - XML/buffer: `virBuffer*`, `virXMLFormatElement*`, `virBufferEscapeString`.
  - Enum/string conversion: many `*TypeToString()`/`FromString()`.
  - Device/network/bitmap helpers: `virNetDev*`, `virBitmap*`, `virUUID*`, `virMacAddr*`.
  - Storage/network APIs: `virNetworkLookupByName`, `virNetworkPortCreateXML`, `virNetworkPortSetParameters`, storage-source format helpers.
- GLib lifetime helpers are pervasive (`g_auto`, `g_autofree`, `g_autoptr`).

**Integration role**
- This is central glue between:
  - Domain runtime structures and canonical XML representation.
  - Migration-safe XML generation and backward-compatibility behavior.
  - Network port lifecycle (create/reclaim/release/update) and `<interface>` actual-state reconciliation.
- Many subsystems depend on these serializers for stable XML ABI/behavior.

**Risks and edge cases**
- Flag-sensitive behavior is complex; subtle regressions can appear when combining `INACTIVE + MIGRATABLE + STATUS`.
- Backward-compatibility branches are delicate (console backcompat, graphics listen/socket migration handling, network actual embedding).
- Numerous enum-switches require updates when adding new enum values; missing cases can silently alter output or error paths.
- Security-sensitive output depends on `SECURE` flag (password/secrets redaction paths).
- Several formatter functions return `-1` on conversion/allocation failures; callers must preserve strict error propagation.
- Chunk is partial and ends mid-function (`virDomainDiskAddISCSIPoolSourceHost`), so full control flow is not visible here.

**Study notes**
- Read this file together with parsers (`*Parse*`) to confirm round-trip invariants.
- Track one device family end-to-end (for example net or graphics) through:
  - `DefFormat` -> `ObjFormat` -> `Save` -> parse path.
- Build a matrix for `VIR_DOMAIN_DEF_FORMAT_*` combinations and expected XML diffs.
- For network behavior, focus on:
  - `virDomainNetDefToNetworkPort()`
  - `virDomainNetDefActualFromNetworkPort()`
  - `virDomainNetDefActualToNetworkPort()`
  - `virDomainNetResolveActualType()`
