# Research: sources/arch-packaging/aurweb/upgrading/longerpkgname.txt

## Purpose
Standalone legacy adjustment to enlarge `Packages.Name` length to 64 characters.

## Important symbols/config
- `ALTER TABLE Packages MODIFY Name CHAR(64) NOT NULL;`

## Dependencies
- Existing `Packages` table.

## Integration role
Early compatibility fix for longer package names prior to broader 3.x length expansions.

## Risks
- `CHAR(64)` fixed-width choice can be less efficient than later `VARCHAR`-based schema.

## Study notes
- Historical artifact; superseded conceptually by later comprehensive field resizing.
