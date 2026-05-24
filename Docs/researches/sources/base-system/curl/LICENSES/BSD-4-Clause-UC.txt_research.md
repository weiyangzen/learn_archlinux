# Research: sources/base-system/curl/LICENSES/BSD-4-Clause-UC.txt

Source group: `group-001312-251539320dcc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/curl/LICENSES/BSD-4-Clause-UC.txt`

- **Purpose**: Stores the UC-specific BSD-4-Clause license text for components vendored or referenced by curl that are under this legacy Berkeley license variant.
- **Important symbols/configuration**: No code symbols; legally significant clauses are the 4 redistribution conditions, especially clause 3 (mandatory advertising acknowledgment) and clause 4 (no endorsement use of UC/contributor names).
- **Dependencies**: No runtime/build dependency; this file depends on distribution/compliance workflows correctly bundling license notices with source/binary artifacts.
- **Integration role**: Part of curl’s `LICENSES/` inventory used for third-party attribution and downstream license packaging in base-system source distributions.
- **Risks**: Clause 3 can be a compliance trap because it imposes advertising-material obligations uncommon in modern permissive licenses; omission in docs/marketing/distribution metadata can create legal exposure.
- **Study notes**: Treat as a “legacy permissive but attribution-heavy” license. Verify whether any shipped curl subcomponents still require this exact text in NOTICE/legal bundles.

## FILE: `sources/base-system/curl/LICENSES/ISC.txt`

- **Purpose**: Provides the ISC license text for applicable code portions in the curl source tree.
- **Important symbols/configuration**: No technical symbols; key terms are broad permission grant and warranty/liability disclaimer.
- **Dependencies**: Procedural dependency on keeping copyright + permission notice in copies.
- **Integration role**: Included in curl’s license catalog so packagers can satisfy third-party notice obligations for ISC-licensed fragments.
- **Risks**: Low legal complexity, but risk remains if notice text is dropped from redistributed source/binary documentation.
- **Study notes**: Functionally similar compliance posture to MIT-style permissive licenses, with concise wording and minimal obligations.

## FILE: `sources/base-system/curl/LICENSES/curl.txt`

- **Purpose**: Primary curl project copyright/permission notice (the project’s own permissive license text).
- **Important symbols/configuration**: References core copyright holder/contributors (`Daniel Stenberg` and `THANKS` file) and includes non-endorsement language restricting promotional use of copyright-holder names.
- **Dependencies**: Depends on preserving this notice in all copies and on contributor attribution chain (`THANKS`) for provenance.
- **Integration role**: Canonical top-level license for curl code, central to redistribution terms in the base-system source package.
- **Risks**: Compliance risk if redistribution omits notice text; branding/marketing risk if holder names are used in promotion without authorization.
- **Study notes**: Operationally close to permissive MIT/ISC family, but explicitly includes third-party-rights/non-endorsement wording that should be mirrored in legal review checklists.

