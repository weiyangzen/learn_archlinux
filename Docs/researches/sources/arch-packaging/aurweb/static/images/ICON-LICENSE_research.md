# Research: sources/arch-packaging/aurweb/static/images/ICON-LICENSE

## Purpose
Declares third-party licensing for icon assets used by `aurweb` static image files.

## Important symbols/config
- States icons originate from the Open Iconic project.
- Embeds full MIT License grant and disclaimer text.
- Names copyright holder: Waybury (2014).

## Dependencies
- Legal dependency on Open Iconic upstream licensing terms.
- Operationally tied to SVG/icon files in the same directory.

## Integration role
Provides compliance context for distributing icon assets within the packaged web UI.

## Risks
- If icon sources change without updating this file, attribution/compliance drift can occur.
- Downstream repackaging could omit license text if this file is not preserved.

## Study notes
Treat as authoritative provenance for the icon set in this folder; verify this file when auditing redistribution requirements.
