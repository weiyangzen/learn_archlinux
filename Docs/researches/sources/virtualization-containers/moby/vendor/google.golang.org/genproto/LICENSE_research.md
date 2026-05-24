# Research: sources/virtualization-containers/moby/vendor/google.golang.org/genproto/LICENSE

Source group: `group-034382-b3d7e712d2a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/genproto/LICENSE`

- **Purpose**
  - Contains the full Apache License 2.0 text governing the vendored `google.golang.org/genproto` material in this tree.
  - Defines rights (use/modify/distribute) and obligations for redistribution and derivative works.

- **Important symbols / configuration**
  - No code symbols; key legal sections are:
    - `§2` copyright grant
    - `§3` patent grant + patent-termination trigger on litigation
    - `§4(a–d)` redistribution conditions (include license, mark changes, retain notices, propagate NOTICE attributions when applicable)
    - `§7–§8` warranty disclaimer and liability limitation
  - Appendix provides the standard Apache-2.0 header template for source files.

- **Dependencies**
  - Depends on downstream packaging/compliance behavior, especially preservation of license/notice text during redistribution.
  - Implicitly linked to any `NOTICE` file requirements referenced by `§4(d)`.

- **Integration role**
  - Acts as third-party legal metadata in the vendored dependency subtree.
  - Supports OSS compliance for Moby’s vendored Google protobuf/genproto artifacts.

- **Risks**
  - Compliance risk if redistribution omits required license/attribution text or modified-file notices.
  - Patent-license termination risk if patent litigation is initiated over the covered work (`§3`).

- **Study notes**
  - Treat as immutable legal text; avoid local edits.
  - For audits, verify this file is shipped with binaries/source bundles that include this vendored dependency.
  - Cross-check whether an accompanying `NOTICE` exists in the same dependency context and is propagated where required.

