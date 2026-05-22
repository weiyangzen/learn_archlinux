# Research: sources/arch-packaging/packages/openssl/LICENSES/Apache-2.0.txt

## Purpose
This file contains the complete `Apache License 2.0` text for components or packaging assets under Apache-2.0 terms within the Arch Linux OpenSSL package source tree.

## Important Symbols / Config
- License identity/version: `Apache License, Version 2.0 (January 2004)`.
- Structural sections: definitions, copyright grant, patent grant, redistribution conditions, contribution terms, trademark limitations, warranty disclaimer, liability limitation.
- Compliance-critical clauses:
- Redistribution requires preserving license and notices.
- Modified files must carry change notices.
- Patent license includes termination trigger upon patent litigation.
- NOTICE handling rules apply when NOTICE content exists.

## Dependencies
- No execution dependency.
- Strong legal dependency for packaging/compliance tooling that inventories third-party licenses and validates redistributability conditions.

## Integration Role
- Provides canonical legal text colocated with other license artifacts under `LICENSES/`.
- Enables packagers and downstream redistributors to satisfy "include license text" obligations.
- Serves as reference for interpreting contribution, patent, and attribution obligations in package-related artifacts.

## Risks
- Incomplete or modified wording can create legal ambiguity.
- Missing this file may break automated license checks or compliance gates.
- Misunderstanding Section 3 (patent termination) or Section 4(d) (NOTICE behavior) can lead to policy violations in redistribution workflows.

## Study Notes
- This is the standard full Apache-2.0 body, including appendix boilerplate guidance.
- No custom rider, exception, or project-specific amendment is present.
- For policy interpretation, pair this file with package metadata that maps which files/components are governed by Apache-2.0.
