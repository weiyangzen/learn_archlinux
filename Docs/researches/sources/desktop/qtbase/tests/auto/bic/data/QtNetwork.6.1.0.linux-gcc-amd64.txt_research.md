# Research: sources/desktop/qtbase/tests/auto/bic/data/QtNetwork.6.1.0.linux-gcc-amd64.txt

Source group: `group-014889-8e93837841af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/bic/data/QtNetwork.6.1.0.linux-gcc-amd64.txt`

**Purpose**
- ABI/BIC baseline snapshot for QtNetwork on `Qt 6.1.0`, `linux`, `gcc`, `amd64`.
- Captures class layout (`size`, `align`, inheritance) and virtual dispatch layout (`Vtable`, `VTT`) used for binary compatibility regression checks.

**Important symbols/configuration**
- Filename encodes the ABI target matrix: module/version/platform/compiler/arch.
- Core ABI anchors in this dump include `QNetworkAccessManager`, `QNetworkReply`, `QAbstractSocket`, `QTcpSocket`, `QSslSocket`, `QUdpSocket`, `QNetworkDiskCache`, `QNetworkCookieJar`, `QLocalSocket`, `QLocalServer`, `QDnsLookup`.
- ABI-critical data shown:
- Exact object sizes/alignments (e.g., many Qt public classes are `size=16 align=8` on this target).
- Inheritance chains (e.g., `QSslSocket -> QTcpSocket -> QAbstractSocket -> QIODevice -> QObject`).
- Vtable slot ordering, including inherited overrides and pure-virtual slots.

**Dependencies revealed by the dump**
- Heavy C++ runtime/libstdc++ surface (`std::*`, `__gnu_cxx::*`, RTTI/vtables, futures/threading primitives).
- glibc/pthread/time structs (`pthread_*`, `timespec`, `timeval`, etc.).
- Broad QtCore/Qt metaobject/event/model ecosystem (`QObject`, `QEvent`, `QAbstractItemModel`, `QIODevice`, `QThread`, `QTimer`, `QMetaType`, etc.), showing QtNetwork’s ABI depends on shared Qt foundation types.

**Integration role**
- Serves as a golden reference input for qtbase auto BIC tests under `tests/auto/bic`.
- Test tooling compares current build ABI against this snapshot; differences indicate potential binary compatibility breaks in public API surface.

**Risks / fragility**
- Toolchain-sensitive: small compiler/libstdc++/ABI mode differences can change non-Qt internal entries and produce noisy diffs.
- Architecture-specific: sizes/alignments here are valid for amd64 only.
- High churn potential from transitive/runtime symbols can obscure meaningful Qt API regressions if filtering is weak.
- Vtable order changes are high-severity ABI breaks even when source compatibility appears intact.

**Study notes**
- Prioritize review of QtNetwork public classes and their vtables over `std::__*` internals when triaging diffs.
- Treat changes in class size, base-class order, or virtual function position as binary-compatibility red flags.
- Use this file in combination with current generated dump from the same target matrix to avoid false positives from environment drift.

