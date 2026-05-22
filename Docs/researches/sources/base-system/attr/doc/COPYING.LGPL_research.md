# Research: sources/base-system/attr/doc/COPYING.LGPL

## Purpose
Primary license text for the package: GNU Lesser General Public License `Version 2.1, February 1999`, including package-specific preface noting that most `attr` components are LGPL-2.1 while some are GPL-2.0 (see `COPYING`).

## Important Symbols/Config
- Governing license in this file: LGPL-2.1.
- Critical distribution concepts: "work based on the Library" vs "work that uses the Library", static/shared linking obligations, relinking expectations, reverse-engineering allowance for debugging modifications.
- Notable compliance options: Section 3 option to relicense a copy under ordinary GPL-2.0 terms.

## Dependencies
- Works with file-level license annotations to determine which code is actually covered.
- Interacts with build/distribution format choices (shared-library mechanism vs bundled object code/source provisioning).
- Cross-reference dependency on `doc/COPYING` for GPL-2 text.

## Integration Role
Defines legal integration boundary for `libattr` usage and redistribution, including proprietary/open-source linking scenarios. This file is central for downstream distributors deciding packaging, source publication, and relinkability strategy.

## Risks
- High compliance risk if linking/distribution conditions (especially Section 6 alternatives) are misunderstood or skipped.
- Boundary interpretation risk around headers, inline macros, and derivative-work thresholds.
- Legal text must be consumed directly for policy decisions; summaries alone are insufficient for formal compliance.

## Study Notes
- For engineering-policy mapping, focus on Sections 5-6 first, then validate with legal/compliance review.
- In binary distribution pipelines, explicitly document which Section 6 path is being used (`6a` through `6e` style alternatives).
- Maintain clear provenance between LGPL-governed library components and any GPL-governed components.

