# Research: sources/desktop/plasma-workspace/runners/bookmarks/autotests/firefox/firefox-config-home/atnsd8ae.testmekde/favicons.sqlite.license

Source group: `group-013116-344d330f7f49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/runners/bookmarks/autotests/firefox/firefox-config-home/atnsd8ae.testmekde/favicons.sqlite.license`

- **Purpose**: License sidecar for the test fixture `favicons.sqlite` used by Firefox bookmark runner autotests.
- **Important symbols/configuration**:
  - `SPDX-FileCopyrightText: 2021 Alexander Lohnau <alexander.lohnau@gmx.de>`
  - `SPDX-License-Identifier: CC0-1.0`
- **Dependencies**: No code/runtime dependencies; relies on SPDX tooling/conventions for automated license detection.
- **Integration role**: Supports repository licensing compliance (likely REUSE-style) for bundled test database artifacts.
- **Risks**:
  - If detached from `favicons.sqlite`, compliance scanners may flag unknown licensing for fixture data.
  - Incorrect sidecar naming/path would reduce traceability.
- **Study notes**:
  - Verify the paired `favicons.sqlite` exists in the same fixture directory.
  - Confirm project-wide license checks include `*.license` sidecar files.

### FILE: `sources/desktop/plasma-workspace/runners/bookmarks/autotests/firefox/firefox-config-home/atnsd8ae.testmekde/places.sqlite.license`

- **Purpose**: License sidecar for the test fixture `places.sqlite` in Firefox-related bookmark runner tests.
- **Important symbols/configuration**:
  - `SPDX-FileCopyrightText: 2021 Alexander Lohnau <alexander.lohnau@gmx.de>`
  - `SPDX-License-Identifier: CC0-1.0`
- **Dependencies**: No functional dependency surface; metadata-only file interpreted by license/compliance processes.
- **Integration role**: Ensures legal metadata coverage for shipped SQLite test fixtures under autotests.
- **Risks**:
  - Missing/misplaced file can create compliance gaps for non-source test assets.
  - Divergence from SPDX format could break automated parsing.
- **Study notes**:
  - Check consistency with neighboring fixture sidecars (`favicons.sqlite.license` etc.).
  - Keep SPDX lines exact to maintain machine-readability.

