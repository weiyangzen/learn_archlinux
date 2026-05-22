# Research: sources/arch-packaging/aurweb/aurweb/models/package_blacklist.py

- Purpose: Stores blacklisted package names.
- Important symbols/config: `PackageBlacklist` maps `schema.PackageBlacklist`; constructor requires truthy `Name`.
- Dependencies: `IntegrityError`, `aurweb.schema`, `Base`.
- Integration role: Prevents prohibited names from being used in package creation workflows.
- Risks: Enforcement only at model construction; must be consulted consistently by service-layer operations.
- Study notes: Reference/control table with minimal behavior.
