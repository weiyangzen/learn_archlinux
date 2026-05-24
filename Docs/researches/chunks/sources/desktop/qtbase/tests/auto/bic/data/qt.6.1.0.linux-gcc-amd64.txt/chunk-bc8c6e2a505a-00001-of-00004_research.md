## CHUNK Notes: [qt.6.1.0.linux-gcc-amd64.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/bic/data/qt.6.1.0.linux-gcc-amd64.txt) (bytes `0-262144`)

### Purpose
This chunk is an ABI snapshot text dump for Qt 6.1.0 on Linux/GCC/amd64. It records C++ object layout and virtual dispatch metadata (`size`, `align`, inheritance, vtables/VTTs), used as a reference artifact for binary compatibility checks.

### Important symbols/configuration observed
- Core record types:
  - `Class ... size=... align=...`
  - `Vtable for ...` with slot indices and symbol targets
  - `VTT for ...` and construction vtables (multiple inheritance construction paths)
- ABI/Toolchain fingerprints:
  - Itanium ABI mangling (`_ZTV*`, `_ZTI*`, `_ZTT*`)
  - `__cxa_pure_virtual` placeholders for abstract slots
  - `std::__cxx11`, `std::_V2`, `__gnu_cxx` namespaces (libstdc++ ABI/version traits)
- Very broad surface is included, not just Qt public classes:
  - STL/runtime/glibc/pthread types
  - QtCore/QtGui/QtDBus/QtConcurrent-heavy class hierarchies
  - QObject, QEvent tree, model/view classes, IO classes, accessibility interfaces, painting/windowing types

### Dependencies
- C++ runtime + libstdc++ internals (`std::*`, `__gnu_cxx::*`)
- libc/glibc and pthread-related structs (`pthread_*`, `timespec`, etc.)
- Qt module symbols across core GUI stacks and DBus/concurrency/accessibility layers

### Integration role
This file acts as a golden ABI baseline in `tests/auto/bic/data`. A BIC test can diff current generated layouts/vtables against this snapshot to detect ABI drift (intentional or accidental) for this platform/compiler tuple.

### Risks
- Highly toolchain-sensitive: GCC/libstdc++ or flags changes can alter dump text without source-level API changes.
- Captures many private/internal and standard-library details, which increases noise and fragility.
- Large inheritance/vtable graphs make review difficult; accidental baseline updates can mask real ABI breaks.
- Chunk is partial (ends mid-symbol at `QFileSystemModel::_ZTV16QFileSyste`), so conclusions must remain scoped.

### Study notes
- Treat as mechanical ABI evidence, not semantic API docs.
- For ABI break triage, prioritize:
  1. Qt exported class size/align changes
  2. vtable slot order/added-removed virtuals
  3. base-class layout/offset changes
- De-emphasize churn in libstdc++/glibc internals unless Qt-exposed ABI is directly affected.

