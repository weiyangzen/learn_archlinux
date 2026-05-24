# Research: sources/virtualization-containers/moby/vendor/github.com/moby/docker-image-spec/LICENSE

Source group: `group-033715-8a72304b9ba9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/docker-image-spec/LICENSE`

**Purpose**
- Provides the full Apache License 2.0 text governing use, modification, redistribution, and contribution terms for vendored `docker-image-spec` content.
- Serves as legal metadata, not executable source.

**Important Symbols / Configuration**
- Core structure is Sections `1`–`9` plus an appendix.
- Key defined terms: `License`, `Licensor`, `Legal Entity`, `Work`, `Derivative Works`, `Contribution`, `Contributor`.
- Operational obligations are in Section `4` (redistribution conditions), especially:
  - Include license copy.
  - Mark modified files.
  - Preserve notices.
  - Include/propagate `NOTICE` attributions when applicable.
- Patent clause in Section `3` includes termination on patent litigation.
- Warranty/liability posture is in Sections `7` and `8` (`AS IS`, liability limitation).

**Dependencies**
- No runtime/build dependency.
- Compliance dependency on downstream packaging/release processes to carry required notices and license text.

**Integration Role**
- Part of vendored third-party source governance in the `moby` tree.
- Enables legal redistribution of the vendored package inside this repository and derivative distributions.

**Risks**
- Distribution/compliance risk if Section `4` obligations are missed (license/notice propagation, modification markings).
- Patent-risk awareness: initiating qualifying patent claims can terminate granted patent rights under this license.

**Study Notes**
- Treat this file as authoritative for this vendored subtree unless superseded by package-specific `NOTICE`/additional files.
- For audits, pair this with any nearby `NOTICE`, `COPYING`, or module metadata to verify full attribution chain.

