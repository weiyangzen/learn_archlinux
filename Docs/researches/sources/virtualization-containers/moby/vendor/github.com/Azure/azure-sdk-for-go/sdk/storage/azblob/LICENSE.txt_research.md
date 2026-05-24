# Research: sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/storage/azblob/LICENSE.txt

Source group: `group-032875-387005c60958`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/storage/azblob/LICENSE.txt`

**Purpose**
- Declares the licensing terms for the vendored Azure Blob Storage Go SDK component (`azblob`) under the MIT License.

**Important symbols / configuration**
- No code symbols, APIs, or runtime configuration.
- Key legal clauses present:
  - Broad permission to use/copy/modify/distribute/sublicense/sell.
  - Attribution requirement (copyright + permission notice).
  - Warranty/liability disclaimer (“AS IS”).

**Dependencies**
- No technical dependencies; this is legal metadata attached to the vendored source.

**Integration role in repository**
- Supports compliant redistribution of the vendored `github.com/Azure/azure-sdk-for-go/sdk/storage/azblob` package inside `moby/vendor`.
- Signals that downstream builds/distributions should preserve this license text where required.

**Risks / compliance considerations**
- Main risk is compliance drift: omitting the MIT notice in redistributed substantial portions.
- Mixing with other licenses in the repo requires preserving each component’s notice obligations.

**Study notes**
- Treat as third-party licensing evidence for SBOM/license audits.
- If preparing release artifacts, verify MIT notice retention for this vendored subtree.

