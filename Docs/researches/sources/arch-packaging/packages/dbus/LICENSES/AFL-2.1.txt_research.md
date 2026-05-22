# Research: sources/arch-packaging/packages/dbus/LICENSES/AFL-2.1.txt

## Purpose
Stores the full Academic Free License v2.1 text for dbus package license documentation. It grants broad copyright/patent rights while imposing attribution and acceptance-related conditions.

## Important Symbols / Config
- Title/version marker: `The Academic Free License v.2.1`.
- Rights structure is sectioned (1-15), including:
  - Section 1: copyright grant.
  - Section 2: patent grant.
  - Section 3: source code availability obligation by Licensor when distributing.
  - Section 6: attribution retention and prominent modification notice.
  - Section 10: termination triggered by patent litigation against Licensor/licensees.
  - Sections 11-12: jurisdiction/venue and attorneys' fees clauses.

## Dependencies
- Legal/compliance dependency for components tagged AFL-2.1.
- No executable or build-time dependency.

## Integration Role
- Serves as archival license text in the package `LICENSES` directory.
- Enables reproducible license scans and manual legal review for dbus packaging artifacts.

## Risks
- Longer, condition-heavy license can be misinterpreted by simplistic scanners if section-level obligations are not parsed.
- Patent-action termination clause can be missed in downstream policy summaries.

## Study Notes
- Compared with permissive licenses, AFL-2.1 is broader in explicit legal framing (patents, venue, fees, acceptance mechanics).
- File appears complete and internally coherent with no local Arch-specific edits.
