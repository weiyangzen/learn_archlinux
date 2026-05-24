# Research: sources/virtualization-containers/libvirt/tests/viracpidata/IORT_virt_aarch64

Source group: `group-029837-4ad579c53c2b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/viracpidata/IORT_ampere`

- Purpose: Realistic ARM server IORT fixture (Ampere Altra) used by `viracpitest` to validate multi-node parsing with SMMUv3 present.
- Important symbols/config: ACPI signature `IORT`; OEM strings include `AmpereAltra` / `AMP.`; test expectation is `36` nodes with types including `ITS Group`, `Root Complex`, `SMMUv3`.
- Dependencies: Parsed by `virAcpiParseIORT()` (`src/util/viracpi.c`) using packed `virIORTHeader` + repeated `virIORTNodeHeader`.
- Integration role: Protects behavior used by `virAcpiHasSMMU()` and ARM path in `virt-host-validate` (SMMU detection).
- Risks: Binary fixture is opaque and brittle; parser only validates node-header size and stepping, so deeper per-node payload semantics are not covered.
- Study notes: Good “large-ish real platform” baseline for regression checks on node iteration and type extraction.

## FILE: `sources/virtualization-containers/libvirt/tests/viracpidata/IORT_empty`

- Purpose: Minimal/empty IORT table fixture validating zero-node handling.
- Important symbols/config: `IORT` header with strings `EMPTY`, `LIBVIRT`, `VIRT`; test expects `0` nodes.
- Dependencies: Same parser path (`virAcpiParseIORT`), specifically header read + nodes-offset/end boundary logic.
- Integration role: Ensures parser and tests accept valid table-without-nodes case and do not fabricate types.
- Risks: Does not exercise malformed-header/truncation errors (`IORT table header ended early`) or invalid node lengths.
- Study notes: Useful control sample for comparing parser behavior against populated vendor tables.

## FILE: `sources/virtualization-containers/libvirt/tests/viracpidata/IORT_gigabyte`

- Purpose: Vendor fixture (Gigabyte/Cavium ThunderX family) targeting SMMUv1/v2-style topology.
- Important symbols/config: Contains `CAVIUMTHUNDERX`, `INTL`; test expects `30` nodes and types `ITS Group`, `Root Complex`, `SMMUv1 or SMMUv2`.
- Dependencies: `virIORTNodeType` enum mapping and bitmap-based type comparison in `tests/viracpitest.c`.
- Integration role: Covers non-SMMUv3 ARM hosts so `virAcpiHasSMMU()` remains true for v1/v2 deployments.
- Risks: Large repeated binary blocks make manual review difficult; fixture may hide assumptions about specific firmware layout not checked by parser.
- Study notes: Complements Ampere fixture by testing alternate SMMU generation path.

## FILE: `sources/virtualization-containers/libvirt/tests/viracpidata/IORT_qualcomm`

- Purpose: Complex Qualcomm QDF2400 fixture exercising broader node-type coverage.
- Important symbols/config: Strings include `GQCOM  QDF2400`, `INTL`, and many named component paths (`_SB_.DMxx`, `SDCx`, `XHCx`); test expects `69` nodes with `ITS Group`, `Named Component`, `Root Complex`, `SMMUv3`, `PMCG`.
- Dependencies: Relies on parser’s ability to walk many variable-length nodes and preserve node `type` from each header.
- Integration role: Main high-diversity fixture for validating enum/type extraction beyond basic SMMU discovery.
- Risks: Parser currently ignores type-specific payload internals; this fixture proves traversal/type collection, not semantic correctness of mappings/references.
- Study notes: Best sample in this set for studying how ACPI namespace-like component identifiers appear inside IORT data blobs.

## FILE: `sources/virtualization-containers/libvirt/tests/viracpidata/IORT_virt_aarch64`

- Purpose: Small virtualized ARM fixture (Bochs/BXPC-style OEM fields) for lightweight positive parsing case.
- Important symbols/config: `BOCHS BXPC` / `BXPC`; test expects `2` nodes: `ITS Group` + `Root Complex`.
- Dependencies: Same parser/test harness; validates normal parsing with minimal non-empty topology.
- Integration role: Quick sanity sample representing virtual platform IORT presence without SMMU node types.
- Risks: Does not assert SMMU detection path directly (no SMMUv1/v2/v3 type expected).
- Study notes: Good first-step fixture when debugging parser changes before running larger vendor blobs.

