# Research: sources/virtualization-containers/libvirt/tests/virnwfilterbindingxml2xmldata/filter-vars.xml

Source group: `group-032228-a427e93bae95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virnwfilterbindingxml2xmldata/filter-vars.xml`

- **Purpose:** Test fixture for a network filter binding that includes explicit filter variables (`<parameter>`), likely used by `virnwfilterbindingxml2xml` test coverage for parameterized bindings.
- **Important symbols/config:**
  - `<owner>`: VM identity (`name=memtest`, fixed UUID).
  - `<portdev name='vnet0'/>`: target host-side interface.
  - `<mac address='52:54:00:7b:35:93'/>`: NIC MAC bound by the filter.
  - `<filterref filter='clean-traffic'>` with `<parameter name='MAC' value='52:54:00:7b:35:93'/>`: passes a variable into filter expansion.
- **Dependencies:** Relies on libvirt nwfilter binding XML schema and the existence/recognition of filter `clean-traffic`; parameter naming must match what that filter expects.
- **Integration role:** Exercises binding parsing/serialization when a filterref carries runtime parameters, and validates variable propagation in test data transforms.
- **Risks:**
  - Redundant MAC values (`<mac>` and `parameter MAC`) can drift and create ambiguous behavior if inconsistent.
  - Assumes `clean-traffic` supports/uses `MAC`; if definitions change, fixture intent can silently weaken.
- **Study notes:** Compare directly with `simple.xml` to isolate the effect of parameter injection; this file is the “with-vars” variant.

---

### FILE: `sources/virtualization-containers/libvirt/tests/virnwfilterbindingxml2xmldata/simple.xml`

- **Purpose:** Baseline filter binding fixture without additional filter parameters.
- **Important symbols/config:**
  - Same identity/device anchors as above: owner `memtest`, UUID, `vnet0`, MAC `52:54:00:7b:35:93`.
  - `<filterref filter='clean-traffic'/>` with no nested `<parameter>`.
- **Dependencies:** Same nwfilter binding schema dependency and `clean-traffic` filter availability, but no variable contract required.
- **Integration role:** Control case for parser/formatter tests; useful to verify minimal valid binding serialization independent of parameter handling.
- **Risks:**
  - If tests only assert structure, they may miss behavioral differences between implicit MAC handling and explicit variable passing.
  - Static identifiers may limit scenario breadth (single VM/interface pattern).
- **Study notes:** Treat as canonical minimal binding; pairwise diff with `filter-vars.xml` is the key signal for parameter-related test behavior.

