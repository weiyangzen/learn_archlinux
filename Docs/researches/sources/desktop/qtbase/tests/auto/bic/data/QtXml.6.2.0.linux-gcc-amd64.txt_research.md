# Research: sources/desktop/qtbase/tests/auto/bic/data/QtXml.6.2.0.linux-gcc-amd64.txt

Source group: `group-014899-26eaed4e50bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/bic/data/QtXml.6.2.0.linux-gcc-amd64.txt`

### Purpose
ABI baseline snapshot for Qt’s binary-compatibility (`bic`) testing on **QtXml**, targeting **Qt 6.2.0 / Linux / GCC / amd64**.  
It records class layouts and virtual tables so later builds can be diffed for ABI regressions.

### Important symbols / configuration captured
- **Object layout metadata**: `Class ... size=... align=... base size=...` entries.
- **Vtable/VTT metadata**: `Vtable for ...`, `VTT for ...`, construction vtables for MI classes.
- **Inheritance chains**: explicit base/primary-for relationships.
- **Config encoded in filename**:
  - module: `QtXml`
  - version baseline: `6.2.0`
  - toolchain/platform: `linux-gcc-amd64`
- **Notable symbol families present**:
  - Qt XML-facing types: `QXmlStreamReader`, `QXmlStreamWriter`, `QXmlStreamEntityResolver`, `QDom*`.
  - Core Qt infrastructure types that affect ABI surface: `QObject`, `QIODevice`, `QAbstractItemModel`, animation/model/proxy classes, etc.
  - libstdc++/glibc internals (`std::__...`, pthread/glibc structs), showing toolchain-coupled ABI context.

### Dependencies inferred from snapshot
- Heavy dependency on **QtCore** ABI (QObject/metaobject/event/model/threading/file classes).
- **libstdc++ ABI** details (`std::__cxx11`, exception hierarchy, iostream internals, filesystem).
- **glibc/pthread** data structures and ABI-affecting runtime types.

### Integration role in repository
- Acts as a **golden ABI reference artifact** under `qtbase/tests/auto/bic/data/`.
- Consumed by ABI-check tests to detect breaks (size/alignment/vtable slot/order/inheritance changes).
- Enables release/patch verification for binary compatibility guarantees across Qt versions.

### Risks / maintenance concerns
- **Toolchain sensitivity**: GCC/libstdc++ version drift can change many `std::__...` entries without Qt code changes.
- **Platform specificity**: valid only for the exact tuple in filename; reusing across targets causes noise.
- **High churn surface**: vtable slot shifts or class-size changes in core Qt types can cascade into many diffs.
- **False-positive potential** from private/internal STL/glibc symbols if environment is not pinned.

### Study notes
- Treat this as **generated ABI data**, not hand-maintained logic.
- Focus review on:
  - Qt-owned exported types (`QXml*`, `QDom*`, `QObject`-derived public classes),
  - vtable slot order/virtual additions,
  - class size/alignment deltas.
- When comparing updates, separate:
  1. expected toolchain drift,
  2. true Qt public ABI changes requiring compatibility review.

