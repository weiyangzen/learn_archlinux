# Research: sources/virtualization-containers/moby/vendor/github.com/Graylog2/go-gelf/LICENSE

Source group: `group-032888-d4ad02a35851`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Graylog2/go-gelf/LICENSE`

**Purpose**
- Defines the license terms for the vendored `go-gelf` dependency (MIT-style permissive license).

**Important symbols / configuration**
- No code symbols or runtime configuration.
- Key legal conditions:
  - Permission to use, copy, modify, merge, publish, distribute, sublicense, and sell.
  - Must retain copyright and permission notice.
  - Software provided “AS IS” with warranty/liability disclaimer.

**Dependencies**
- None at code/runtime level.
- Legal dependency: downstream redistributions must preserve the notice text.

**Integration role**
- Part of the vendored third-party package metadata in Moby’s source tree.
- Supports license compliance for source/binary redistribution of builds that include `github.com/Graylog2/go-gelf`.

**Risks**
- Compliance risk if notice is omitted from redistributed copies/substantial portions.
- Minimal operational/technical risk since file is non-executable.

**Study notes**
- This is a standard MIT license variant and generally compatible with commercial/internal use.
- For audits/SBOM generation, map this component as permissive licensed and ensure attribution retention in release artifacts.

