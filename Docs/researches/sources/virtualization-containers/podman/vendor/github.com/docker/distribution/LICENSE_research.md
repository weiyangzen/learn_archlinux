# Research: sources/virtualization-containers/podman/vendor/github.com/docker/distribution/LICENSE

Source group: `group-035223-6bcc64d031de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/docker/distribution/LICENSE`

**Purpose**
- Contains the full Apache License 2.0 text governing reuse, modification, and redistribution of the vendored `github.com/docker/distribution` code.

**Important symbols / configuration**
- Defines core legal terms: `License`, `Licensor`, `Legal Entity`, `Work`, `Derivative Works`, `Contribution`, `Contributor`.
- Key operative sections:
  - `§2` copyright grant
  - `§3` patent grant + patent-termination trigger on litigation
  - `§4` redistribution conditions (`LICENSE` inclusion, modification notices, retention of notices, `NOTICE` handling)
  - `§5` contribution default licensing
  - `§6` trademark restriction
  - `§7-§8` warranty/liability disclaimers
  - `§9` optional paid support/warranty on redistributor’s own responsibility

**Dependencies**
- No code/runtime dependencies; this is a legal artifact.
- Logically tied to any accompanying `NOTICE` file and to redistributed source/binary packaging.

**Integration role**
- Acts as the compliance anchor for this vendored dependency inside Podman’s source tree.
- Enables lawful vendoring and downstream redistribution if Apache-2.0 conditions are preserved.

**Risks**
- Compliance risk if redistributors omit license text, required attribution, or modification notices.
- Patent-license loss risk if a party initiates patent litigation covered by `§3`.
- Potential confusion if downstream assumes trademark rights (explicitly not granted).

**Study notes**
- For this dependency, confirm whether a `NOTICE` file exists and is propagated where required.
- In any modified vendored files, ensure “you changed the file” notices are present.
- Track this as “third-party license: Apache-2.0” in SBOM/license reporting.

