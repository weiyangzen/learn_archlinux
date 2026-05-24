# Research: sources/virtualization-containers/moby/vendor/github.com/hashicorp/golang-lru/v2/LICENSE

Source group: `group-033491-be91009877d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/hashicorp/golang-lru/v2/LICENSE`

**Purpose**
- Declares the third-party license for vendored `github.com/hashicorp/golang-lru/v2`: Mozilla Public License 2.0 (MPL-2.0).
- Defines legal terms for use, modification, and redistribution of that component.

**Important symbols / configuration**
- Not code symbols; this is a legal policy file.
- Key operative sections:
  - `2` License grants (copyright + patent grants).
  - `3` Distribution responsibilities (source/executable obligations, notices).
  - `5` Termination and reinstatement conditions.
  - `10` Versioning and secondary-license compatibility handling.
- Exhibits:
  - `Exhibit A` required MPL notice text.
  - `Exhibit B` notice for “Incompatible With Secondary Licenses”.

**Dependencies**
- Depends on no runtime/build artifacts.
- Normatively references MPL steward and text at `http://mozilla.org/MPL/2.0/`.

**Integration role**
- Compliance anchor for this vendored subtree in Moby’s dependency set.
- Signals that downstream redistribution of this vendored code must preserve MPL notice and source-form rights.

**Risks**
- Compliance risk if notices are removed/altered or source-form obligations are missed when distributing executables.
- Patent-litigation trigger risk: initiating certain patent claims can terminate granted rights (Section 5.2).
- Potential license-mixing risk if secondary-license compatibility assumptions are wrong for modified redistributions.

**Study notes**
- MPL-2.0 is file-level copyleft: obligations attach to covered source files and their modifications, not automatically the entire larger work.
- For audits: verify presence of MPL notice in covered files/locations and ensure distribution process keeps license text and required notices intact.

