# Research: sources/arch-packaging/packages/pambase/REUSE.toml

- Purpose: REUSE compliance metadata assigning SPDX headers/licenses across packaging files.
- Important symbols/config: `version = 1`; one `[[annotations]]` block covering patterns including `PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`, PAM config files, and other packaging artifact globs; assigns `SPDX-FileCopyrightText = "Arch Linux contributors"` and `SPDX-License-Identifier = "0BSD"`.
- Dependencies: Consumed by REUSE/SPDX audit tooling.
- Integration role: Normalizes legal metadata without requiring per-file headers in every small config/script.
- Risks: Pattern-based coverage can miss new files if naming/path doesn’t match listed globs.
- Study notes: Explicitly includes the PAM snippet files (`other`, `system-*`) used in this package.
