# Research: sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/server/v3/LICENSE

Source group: `group-034105-e726f156ec0e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/server/v3/LICENSE`

### Purpose
Defines the legal terms for the vendored `etcd/server/v3` component under **Apache License 2.0**.  
Its role is compliance, not runtime behavior.

### Important symbols / configuration
Key legal constructs in this file:
- `License`, `Licensor`, `Legal Entity`, `You`
- `Work`, `Derivative Works`, `Contribution`, `Contributor`
- Grants:
  - Copyright license (Section 2)
  - Patent license with termination trigger (Section 3)
- Redistribution conditions (Section 4): include license text, mark modified files, retain notices, propagate NOTICE attributions when applicable.
- Warranty/liability disclaimers (Sections 7–8).

No code symbols, runtime flags, or build configuration are defined.

### Dependencies
- Normatively references Apache 2.0 canonical URL: `http://www.apache.org/licenses/`
- Operationally depends on packaging/release processes to preserve license/NOTICE obligations.

### Integration role
- Sits in vendored third-party source tree to document reuse terms.
- Supports legal due diligence for distribution of Moby + vendored etcd code.
- Informs how downstream forks/derivatives must attribute and mark modifications.

### Risks
- **Compliance risk** if redistribution omits required license/NOTICE text or modified-file notices.
- **Patent risk surface** if a distributor initiates patent litigation; Apache 2.0 patent grant can terminate for the litigating party.
- **Process risk** if automated vendoring or release scripts drop legal files.

### Study notes
- This file is standard Apache-2.0 text; likely identical across many dependencies.
- For full compliance analysis, pair with any adjacent `NOTICE` files in the same vendored subtree.
- Treat as governance metadata; no effect on container runtime semantics or etcd protocol behavior.

