# Research: sources/desktop/qtbase/tests/auto/bic/data/QtDBus.6.2.0.linux-gcc-amd64.txt

Source group: `group-014887-10cb57280052`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/bic/data/QtDBus.6.2.0.linux-gcc-amd64.txt`

- **Purpose:** ABI baseline snapshot for QtDBus on **Qt 6.2.0 / Linux / GCC / amd64**. It records class sizes, alignments, inheritance graphs, and vtable layouts so later builds can be checked for binary compatibility regressions.
- **What this data is:** A generated C++ ABI/class-hierarchy dump (not hand-written source). It includes QtDBus classes plus all reachable QtCore/std/libc types that affect exposed ABI.
- **Key symbols to track:**
  - QtDBus API surface: `QDBusAbstractAdaptor`, `QDBusError`, `QDBusMessage`, `QDBusConnection`, `QDBusPendingCall`, `QDBusPendingCallWatcher`, `QDBusAbstractInterface(Base)`, `QDBusConnectionInterface`, `QDBusInterface`, `QDBusServer`, `QDBusServiceWatcher`, `QDBusVirtualObject`, `QDBusUnixFileDescriptor`, `QDBusArgument`, `QDBusMetaType`.
  - Polymorphic ABI-critical entries: vtables for `QDBusAbstractInterface`, `QDBusConnectionInterface`, `QDBusInterface`, `QDBusVirtualObject`, etc. (method order/slot positions matter).
  - Layout-sensitive multiple inheritance example: `QDBusPendingCallWatcher` (`QObject` + `QDBusPendingCall` subobject at offset 16).
- **Configuration encoded by filename:** `QtDBus.6.2.0.linux-gcc-amd64` tightly scopes this baseline to one module/version/toolchain/arch tuple; comparisons must use matching tuple.
- **Dependencies visible in dump:**
  - QtCore object model (`QObject`, metaobject/vtable machinery, model/proxy classes).
  - C++ runtime/libstdc++ ABI types (`std::exception`, iostream/future/thread/filesystem internals, etc.).
  - libc/pthread/glibc structs (`pthread_*`, `timespec`, `_IO_FILE`, etc.).
- **Integration role in repo/tests:** Input data for `qtbase/tests/auto/bic` compatibility checks; CI/test logic likely diffs new generated ABI dumps against this baseline and flags incompatible changes.
- **Risks / caveats:**
  - Highly toolchain- and platform-sensitive; GCC/libstdc++ updates can create noise unrelated to Qt API intent.
  - Large amount of transitive std/libc symbols can obscure real QtDBus regressions during review.
  - Any change in class size, base offsets, or virtual method order for exported classes can break downstream binary consumers even if source compatibility remains.
- **Study notes:**
  - Prioritize reviewing QtDBus-prefixed classes first; treat std/libc entries as environmental context unless they leak through public API.
  - For failures, classify by type: size/alignment drift, inheritance/offset drift, or vtable order drift.
  - Pay extra attention to QObject-derived DBus interfaces/adaptors and mixed-in classes, since those are most ABI-fragile.

