# Research: sources/desktop/qtbase/tests/auto/bic/data/QtXml.6.1.0.linux-gcc-amd64.txt

Source group: `group-014898-b9bb8db4350c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/bic/data/QtXml.6.1.0.linux-gcc-amd64.txt`

**Purpose**  
Golden ABI snapshot for Qt’s BIC (binary compatibility) tests for module `QtXml`, version `6.1.0`, built on `linux-gcc-amd64`. It records class layouts and virtual dispatch metadata used to detect ABI breaks across builds.

**Important symbols / configuration**  
- Encodes ABI-critical facts: `size`, `align`, base layout, inheritance trees, `vptr` placement.
- Captures virtual ABI surfaces via `Vtable for ...`, `VTT for ...`, and construction vtables.
- Includes mangled symbol identifiers (for example `_ZTV...`, `_ZTI...`) that tie to Itanium C++ ABI output.
- Filename itself is config: Qt version + OS + compiler + architecture, implying this baseline is toolchain/target-specific.

**Dependencies visible from dump**  
- Heavy `libstdc++` and C++ runtime types (`std::exception`, `std::thread`, `std::future`, iterator/category internals, etc.).
- glibc/pthread ABI structs (`pthread_*`, `timespec`, `__locale_struct`, `_IO_FILE`, etc.).
- QtCore/QtConcurrent-style surface (`QObject`, `QAbstractItemModel`, `QThread`, `QProcess`, `QFile`, etc.).
- QtXml domain classes near the end: `QXmlStreamReader/Writer`, `QXmlStreamAttribute(s)`, `QXmlStreamEntityResolver`, `QDom*` hierarchy.

**Integration role**  
Used by `tests/auto/bic` as expected-output data. Test tooling compares current generated ABI dump to this file; diffs indicate potential binary incompatibilities (class size changes, vtable slot shifts, inheritance/base changes).

**Risks / caveats**  
- Highly sensitive to compiler/libstdc++/glibc version drift; non-product changes can trigger noise.
- Large transitive surface (many non-QtXml types) increases false-positive churn.
- Raw pointer/address-like tokens in entries are not semantically stable and should not be treated as ABI guarantees.
- Snapshot validates binary shape, not semantic/runtime behavior.

**Study notes**  
- Prioritize review of: class size/alignment changes, virtual function order changes, and base-class graph changes for public/protected QtXml and QtCore-exposed types.
- Treat this file as platform-specific contract data, not source-of-truth for API semantics.


