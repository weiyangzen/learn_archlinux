# Research: sources/desktop/qtbase/tests/auto/bic/data/QtXml.6.0.0.linux-gcc-amd64.txt

Source group: `group-014897-db7e8eb64bbf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/bic/data/QtXml.6.0.0.linux-gcc-amd64.txt`

- **Purpose:** ABI baseline snapshot for Qt’s binary-compatibility test suite (`tests/auto/bic`). It records class layouts, inheritance, vtables/VTTs, sizes, and alignments for the `QtXml` target on **Qt 6.0.0 / Linux / GCC / amd64**.
- **Important symbols/configuration:**  
  - Filename encodes the test matrix: module/version/platform/toolchain/arch (`QtXml.6.0.0.linux-gcc-amd64`).  
  - Data includes `Class ... size= align=` blocks and `Vtable for ...` / `VTT for ...` sections.  
  - QtXml-facing types visible in this excerpt: `QXmlStreamReader`, `QXmlStreamWriter`, `QXmlStreamAttribute(s)`, `QXmlStreamEntityResolver`, and `QDom*` (`QDomNode`, `QDomDocument`, `QDomElement`, etc.).
- **Dependencies surfaced by the dump:** Heavy transitive ABI exposure from `libstdc++` (`std::*`, `__gnu_cxx::*`), glibc/pthread structs, and broad QtCore/Qt object model (`QObject`, `QIODevice`, model/proxy classes, threading primitives), not just XML classes.
- **Integration role in repo:** Serves as golden reference input for BIC regression checks; generated/current ABI output is diffed against this file to detect binary-incompatible changes.
- **Risks:**  
  - Highly toolchain-specific baseline; compiler/STL/libc changes can cause noise unrelated to QtXml logic.  
  - Large transitive surface increases churn and review cost.  
  - ABI-sensitive edits (virtual methods, inheritance, member layout/alignment) can break compatibility even when source-level API looks unchanged.
- **Study notes:**  
  - Prioritize QtXml-relevant lines when triaging diffs; many `std`/system entries are background ABI context.  
  - Vtable sections are key for compatibility decisions (virtual order/shape).  
  - Repeated small value-type sizes (`8/16/24`) in `QDom*`/stream wrappers suggest handle/d-pointer style types, where private layout changes can still ripple into ABI if public class size/virtuals change.

