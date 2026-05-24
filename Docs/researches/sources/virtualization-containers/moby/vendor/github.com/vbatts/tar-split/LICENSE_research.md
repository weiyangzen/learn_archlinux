# Research: sources/virtualization-containers/moby/vendor/github.com/vbatts/tar-split/LICENSE

Source group: `group-034051-09b63e1aef95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/vbatts/tar-split/LICENSE`

### Purpose
Defines the third-party license terms for vendored `github.com/vbatts/tar-split` code inside Moby. This is the canonical redistribution/compliance text for that dependency.

### Important symbols / configuration
- No code symbols or runtime configuration.
- Legally important clauses:
  - Redistribution allowed in source/binary with or without modification.
  - Must retain copyright, conditions, disclaimer.
  - No endorsement use of author/contributor names without permission.
  - Broad “AS IS” warranty and liability disclaimer.

### Dependencies
- No technical dependencies.
- Compliance dependency: downstream packaging/release docs must preserve this notice when distributing binaries or source.

### Integration role
- Part of vendor metadata required for lawful inclusion of `tar-split` in the repository and distributed artifacts.
- Supports auditability for license scanning and OSS attribution workflows.

### Risks
- If omitted from redistributed binaries/docs, distribution may violate license conditions.
- Teams may incorrectly treat this as permissive “do anything” and miss attribution/notice obligations.
- Endorsement clause can be overlooked in marketing/product language.

### Study notes
- This is functionally a 3-clause BSD-style license text.
- For repo-wide OSS compliance, map this file to the corresponding vendored package and ensure NOTICE/license bundling pipelines include it.

