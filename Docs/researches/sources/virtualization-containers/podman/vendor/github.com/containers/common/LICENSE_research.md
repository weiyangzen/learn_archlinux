# Research: sources/virtualization-containers/podman/vendor/github.com/containers/common/LICENSE

Source group: `group-035145-6d787bd75ddf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/common/LICENSE`

- **Purpose**
  - Provides the full Apache License 2.0 terms governing use, modification, redistribution, contribution, patent grant, warranty disclaimer, and liability limits for vendored `github.com/containers/common` code.

- **Important Symbols / Configuration**
  - Core defined legal terms: `License`, `Licensor`, `Legal Entity`, `Source`, `Object`, `Work`, `Derivative Works`, `Contribution`, `Contributor`.
  - Operative obligations are structured by sections:
    - `§2` copyright grant
    - `§3` patent grant + termination on patent litigation
    - `§4` redistribution conditions (`LICENSE` copy, change notices, preservation of notices, `NOTICE` handling)
    - `§5` contribution default licensing
    - `§6-§9` trademark limits, warranty/liability disclaimers, optional paid warranty/support terms.

- **Dependencies**
  - No code/runtime dependencies.
  - Compliance dependency: if upstream distribution includes a `NOTICE` file, redistributions must carry required attributions per `§4(d)`.

- **Integration Role**
  - Acts as legal metadata in vendor tree; defines the legal basis for including and distributing third-party code inside this repository and downstream artifacts (source/binaries).

- **Risks**
  - Compliance risk if redistribution obligations are missed (especially modified-file notices and notice retention).
  - Patent risk trigger: patent license terminates for a party that initiates qualifying patent litigation (`§3`).
  - Trademark misuse risk if product names/logos are used beyond allowed descriptive scope (`§6`).

- **Study Notes**
  - For repo-wide audits, pair this file with any adjacent `NOTICE` and per-file copyright headers.
  - Treat this as a standard Apache-2.0 template; project-specific obligations usually come from added notices, not altered license text.

