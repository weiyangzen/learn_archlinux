# Research: sources/arch-packaging/arch-install-scripts/COPYING

## Purpose
Provides the full legal license text governing redistribution/modification of the project.

## Important Symbols/Config
- GNU GPL Version 2 (June 1991) full terms.
- Core clauses covered: copying/distribution/modification conditions, source availability obligations, termination on violation, patent-related constraints, no-warranty disclaimer.
- Includes “How to Apply These Terms to Your New Programs” appendix text.

## Dependencies
- Legal dependency for downstream packagers/distributors and contributors; referenced by README and SPDX headers (`GPL-2.0-only`).

## Integration Role
Defines the binding licensing contract for all scripts and generated artifacts in this package.

## Risks
- Noncompliant redistribution (missing source or license notices) creates legal exposure.
- Mixing with incompatible licensing in downstream bundles can block distribution.

## Study Notes
- Treat as canonical legal source; SPDX headers in code should remain consistent with this file.
