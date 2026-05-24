# Research: sources/desktop/flatpak/subprojects/libglnx/LICENSES/LicenseRef-old-glib-tests.txt

Source group: `group-009714-e6767008800e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/flatpak/subprojects/libglnx/LICENSES/LGPL-2.0-or-later.txt`

- **Purpose**: Canonical license text for GNU Library GPL v2.0-or-later, kept in-tree so downstream packaging and compliance tooling can reference exact terms.
- **Important symbols/configuration**:
  - Defines key legal concepts: `"Library"`, `"work based on the Library"`, `"work that uses the Library"`, `"complete corresponding source code"`.
  - Core operative sections: modification/distribution (Sections 1–4), linking boundary (Sections 5–6), termination/compliance propagation (Sections 8–11), warranty disclaimer/liability limits (Sections 15–16).
  - Includes optional relicensing path to GPLv2 for a given copy (Section 3).
- **Dependencies**: No code/runtime deps; only compliance/process dependency on build/release metadata that maps files/components to this license.
- **Integration role**: Acts as a legal artifact in `libglnx`’s `LICENSES/` bundle, typically consumed by SPDX scanners, distro packagers, and source-distribution workflows.
- **Risks**:
  - Misclassifying static/dynamic linking obligations can create redistribution non-compliance.
  - Failing to provide relinkable objects/source offer when required under Section 6 is a common packaging risk.
  - Ambiguity around header-derived code and “derivative work” threshold can cause policy mismatches.
- **Study notes**:
  - Treat this as historical predecessor language; compare with LGPL-2.1 text in same tree when auditing obligations.
  - For engineering workflows, map obligations to concrete release artifacts: source tarball completeness, notices, and relinking path.

---

### `sources/desktop/flatpak/subprojects/libglnx/LICENSES/LGPL-2.1-or-later.txt`

- **Purpose**: Canonical GNU Lesser GPL v2.1-or-later text for components licensed under LGPL terms, documenting permissions/conditions for linking and redistribution.
- **Important symbols/configuration**:
  - Same core definitions as LGPL-2.0, but Section 6 explicitly includes a “suitable shared library mechanism” compliance route (6b), often operationally important.
  - Operative compliance areas: source provision, user relinking rights, notice requirements, reverse-engineering allowance for debugging modifications.
  - “or later” wording enables use of later FSF LGPL versions where declared by component notices.
- **Dependencies**: No runtime deps; depends on accurate license tagging in source headers/metadata and distribution process that can satisfy Section 6 options.
- **Integration role**: Primary legal reference for modern LGPL-covered pieces; supports automated license reporting and downstream legal review in Flatpak/libglnx supply chain.
- **Risks**:
  - Shipping binaries without one of the valid Section 6 fulfillment paths (6a–6e) can violate terms.
  - Incomplete notice propagation in UI/docs/packages is a recurrent compliance gap.
  - Mixing with proprietary libs may create contradictory obligations (Section 11/6 caveats).
- **Study notes**:
  - In practice, dynamic linking + replaceable ABI-compatible shared library is the most common compliance strategy.
  - Keep this text synchronized with SPDX identifiers used in manifests (`LGPL-2.1-or-later`) to avoid scanner drift.

---

### `sources/desktop/flatpak/subprojects/libglnx/LICENSES/LicenseRef-old-glib-tests.txt`

- **Purpose**: Custom permissive license text (non-standard SPDX short form) for legacy GLib test-derived material.
- **Important symbols/configuration**:
  - Grants unrestricted redistribution/modification.
  - Contains broad “AS IS” warranty disclaimer and liability exclusion.
  - Uses `LicenseRef-...` naming, implying project-local SPDX `LicenseRef` mapping rather than a standard SPDX license ID.
- **Dependencies**: No technical deps; compliance dependency is correct SPDX/documentation mapping so tooling knows how to classify this custom license.
- **Integration role**: Isolates legacy test code licensing from LGPL/GPL files in the same subtree, reducing ambiguity during audits.
- **Risks**:
  - If scanners lack project-specific `LicenseRef` mapping, this may be reported as “unknown license.”
  - Teams may incorrectly assume it is equivalent to a common permissive license (MIT/BSD); text is similar in spirit but not identical.
- **Study notes**:
  - Ensure `REUSE`/SPDX metadata points this `LicenseRef` to this exact file.
  - When redistributing, preserve the disclaimer block verbatim to maintain intended liability protections.

