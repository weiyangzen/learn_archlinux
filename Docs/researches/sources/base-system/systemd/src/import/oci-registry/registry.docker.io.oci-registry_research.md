# Research: sources/base-system/systemd/src/import/oci-registry/registry.docker.io.oci-registry

Source group: `group-008658-fca6c47514dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/import/oci-registry/registry.docker.io.oci-registry`

**Purpose**
Defines OCI registry behavior overrides for Docker Hub within systemd’s OCI import logic.

**Important symbols / configuration**
- `shortImagePrefix: "library/"`  
  Indicates that short/unqualified image names should be expanded with Docker Hub’s default namespace prefix.
- `overrideRegistry: "registry-1.docker.io"`  
  Forces resolved pulls to target Docker Hub’s canonical registry endpoint.

**Dependencies**
- Consumed by systemd OCI import code that reads `*.oci-registry` JSON metadata.
- Depends on image name normalization behavior in the importer (short name expansion + registry override path).

**Integration role**
- Acts as per-registry policy data, likely selected when source is `docker.io`.
- Ensures interoperability with Docker Hub naming conventions and endpoint routing.

**Risks**
- If `shortImagePrefix` is wrong/removed, short image pulls may fail or resolve unexpectedly.
- Hardcoded registry endpoint can become stale if provider infrastructure changes.
- Name rewriting may hide ambiguity/security issues with unqualified image references.

**Study notes**
- Verify where systemd maps registry aliases (`docker.io` vs `registry-1.docker.io`).
- Confirm precedence rules when multiple registry config files or CLI overrides are present.
- Trace exact code path for short-name expansion to assess trust/supply-chain implications.

---

## `sources/base-system/systemd/src/import/oci-registry/registry.fedora.oci-registry`

**Purpose**
Defines OCI registry override for Fedora image sources in systemd’s OCI importer.

**Important symbols / configuration**
- `overrideRegistry: "registry.fedoraproject.org"`  
  Directs pulls to Fedora’s registry endpoint.

**Dependencies**
- Parsed by the same systemd OCI registry config loader for `*.oci-registry` files.
- Depends on registry name matching logic to apply this override for Fedora references.

**Integration role**
- Provides vendor-specific endpoint resolution for Fedora images.
- Keeps registry routing declarative (data file instead of hardcoded mapping in code paths).

**Risks**
- Endpoint drift or DNS/service migration would break pulls until config is updated.
- If matching logic is too broad/narrow, override may not apply or may apply incorrectly.
- No namespace prefix field here; behavior for short names depends entirely on importer defaults.

**Study notes**
- Compare with other registry files to understand schema variability (optional keys like `shortImagePrefix`).
- Confirm whether signature verification/policy checks are registry-specific elsewhere in systemd.
- Check tests (if any) covering override application for Fedora registry names.

