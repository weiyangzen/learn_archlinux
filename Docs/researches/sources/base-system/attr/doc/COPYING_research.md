# Research: sources/base-system/attr/doc/COPYING

## Purpose
Repository license text for GNU GPL version 2, with a short preface clarifying that most of the `attr` package is under LGPL-2.1 and only some components are GPL-2.0 as annotated in source files.

## Important Symbols/Config
- Governing license in this file: GNU General Public License, `Version 2, June 1991`.
- Distribution obligations captured in sections on source availability and derivative licensing.
- Warranty/liability boundaries captured in the NO WARRANTY section.

## Dependencies
- Depends on per-file/license-header annotations in source tree to determine which components are GPL-covered versus LGPL-covered.
- Cross-references `doc/COPYING.LGPL` for the default license context of most components.

## Integration Role
Serves as legal ground truth for GPL-governed portions of the package and for redistribution/compliance activities. It is part of distributed documentation payload and referenced by top-level licensing notices.

## Risks
- Compliance risk if consumers assume all files are GPL or all are LGPL without checking source annotations.
- Operational risk in derivative packaging if source-offer/distribution requirements are not honored for GPL-covered components.
- The file is normative legal text; informal summaries should not replace exact wording in compliance workflows.

## Study Notes
- Treat this as a legal artifact, not implementation guidance.
- For audits, pair this file with file-level license headers and `COPYING.LGPL`.
- When producing downstream packages, verify notice inclusion and source-distribution obligations for GPL-labeled files.

