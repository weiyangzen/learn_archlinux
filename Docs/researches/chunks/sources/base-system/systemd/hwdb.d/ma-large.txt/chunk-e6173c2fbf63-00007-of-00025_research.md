## CHUNK: `sources/base-system/systemd/hwdb.d/ma-large.txt` (bytes 1572864–1835008)

### Purpose
This chunk is part of a large **MAC/OUI vendor registry dataset**: mappings from 24-bit prefixes to organization identity and address metadata. It is reference data, not executable logic.

### Important symbols / structure
- Repeating record pattern:
  - `XX-XX-XX   (hex)    <Vendor>`
  - `XXXXXX     (base 16) <Vendor>`
  - Following address lines (street/city/postal/country).
- Key identifiers are the 6-hex-digit OUI prefixes (e.g., `78-B4-6A`, `F8-FF-C2`).
- Vendor names include many aliases/legacy variants (e.g., `HUAWEI TECHNOLOGIES CO.,LTD` repeated across many OUIs).
- Data quality artifacts are visible:
  - inconsistent spacing/casing/punctuation,
  - occasional malformed locale text and encoding oddities,
  - partial/truncated end of chunk (last line cuts mid-record).

### Dependencies
- Depends on an upstream OUI assignment source format (IEEE-style textual export).
- Likely consumed by a parser/generator in the systemd hwdb data pipeline; this file itself is **not in compiled hwdb key-value syntax**.

### Integration role
- Acts as a source-of-truth input for deriving vendor lookup entries used by base-system tooling (e.g., MAC vendor attribution in udev/hwdb-related flows).
- High cardinality/static data file supporting identity enrichment rather than runtime behavior.

### Risks
- **Staleness risk**: OUI ownership changes over time.
- **Normalization risk**: duplicate vendors under variant names can fragment downstream matching.
- **Parser fragility risk**: irregular formatting/encoding can break strict parsers.
- **Truncation risk**: chunk/file boundary cuts through a record; processing must handle incomplete tail records safely.
- **Size/perf risk**: very large text source may impact update/parse time if not streamed.

### Study notes
- Verify where this file is transformed into final hwdb artifacts (update scripts/generators).
- Check parser tolerance for:
  - non-ASCII spacing,
  - malformed postal/state fields,
  - duplicate OUIs/vendor aliases.
- If doing diff-based updates, track semantic changes (OUI reassignment) separately from formatting noise.
