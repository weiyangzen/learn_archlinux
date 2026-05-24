# Research: sources/virtualization-containers/containerd/vendor/github.com/opencontainers/runtime-spec/LICENSE

Source group: `group-028935-cf384135ce38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/runtime-spec/LICENSE`

**Purpose**
- Declares the governing license for vendored `opencontainers/runtime-spec` content in this repository: Apache License 2.0.
- Establishes legal terms for use, modification, redistribution, contribution, patent rights, warranty, and liability.

**Important symbols/configuration**
- Not code symbols; key legal constructs include: `License`, `Licensor`, `Legal Entity`, `Work`, `Derivative Works`, `Contribution`, `Contributor`.
- Core operative sections:
  - `§2` copyright grant
  - `§3` patent grant + patent-litigation termination trigger
  - `§4` redistribution conditions (`LICENSE` copy, change notices, retain notices, `NOTICE` handling)
  - `§7-§8` warranty disclaimer and liability limitation
- Includes copyright line: `Copyright 2015 The Linux Foundation`.

**Dependencies**
- Depends on downstream compliance processes, not software libraries.
- Implicit process dependency: packaging/release workflows must preserve required attribution and license text.

**Integration role**
- Acts as the legal basis allowing containerd’s vendored OCI runtime-spec code to be distributed within this tree.
- Supports third-party license aggregation and audit trails for redistribution.

**Risks**
- Compliance risk if redistribution conditions in `§4` are missed (missing license text, missing modification notices, missing required notices).
- Legal risk if teams assume trademark rights or warranties that Apache 2.0 explicitly does not grant.
- Patent-license termination risk if an entity initiates relevant patent litigation (`§3`).

**Study notes**
- For research mapping, classify this file as “governance/compliance artifact,” not executable source.
- Cross-check whether any associated `NOTICE` file exists for this vendored component and whether release artifacts include it where required.
- In repo-wide SBOM/license scans, tag this dependency as `Apache-2.0` with patent grant and standard disclaimer language.

