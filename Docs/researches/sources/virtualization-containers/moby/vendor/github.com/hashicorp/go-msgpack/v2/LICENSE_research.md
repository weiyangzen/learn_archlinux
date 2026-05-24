# Research: sources/virtualization-containers/moby/vendor/github.com/hashicorp/go-msgpack/v2/LICENSE

Source group: `group-033484-a9c109fc5845`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/hashicorp/go-msgpack/v2/LICENSE`

**Purpose**
- Declares the upstream license for vendored `go-msgpack/v2`: MIT License (copyright 2012–2015 Ugorji Nwoke).
- Establishes reuse permissions and warranty/liability disclaimers for this dependency.

**Important symbols / configuration**
- No code symbols or runtime configuration.
- Legally important clauses:
  - Permission to use/copy/modify/distribute/sublicense/sell.
  - Condition: preserve copyright + license notice.
  - “AS IS” warranty disclaimer and liability limitation.

**Dependencies**
- None at code/runtime level.
- Compliance dependency: downstream packaging/distribution processes must retain this notice.

**Integration role**
- Serves as legal metadata for a vendored third-party library under `moby/vendor/...`.
- Supports repository-wide license traceability and redistribution compliance.

**Risks**
- Compliance risk if notice is omitted in redistributed binaries/source bundles.
- Operational/legal risk is otherwise low due to permissive MIT terms.

**Study notes**
- Track this component in SBOM/license inventory as MIT.
- Verify build/release artifact pipelines preserve third-party license texts (including this file).

