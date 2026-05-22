# Research: sources/arch-packaging/aurweb/aurweb/models/official_provider.py

- Purpose: Tracks official repository providers for virtual/provided packages.
- Important symbols/config: `OFFICIAL_BASE = "https://archlinux.org"`; model `OfficialProvider` on `schema.OfficialProviders`; class flag `is_official = True`; constructor enforces `Name`, `Repo`, `Provides`.
- Dependencies: `IntegrityError`, `aurweb.schema`, `Base`.
- Integration role: Complements AUR package relations by modeling providers from official repos.
- Risks: Hard-coded base URL may require updates if external canonical URLs change.
- Study notes: `is_official` parallels `Package.is_official=False` to allow polymorphic handling.
