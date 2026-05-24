# Research: sources/gaming/proton/fonts/patches/LiberationMono-Regular.patch

Source group: `group-017938-a4a60b040433`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/fonts/patches/LiberationMono-Regular.patch`
- **Purpose**: Patches `LiberationMono-Regular.sfd` to add a `VDMX` TrueType table blob.
- **Important symbols/config**: `TtfTable: VDMX 94`, binary-like payload lines, `EndTtf`.
- **Dependencies**: Requires tooling that can parse/save SFD and preserve embedded TrueType tables (typically FontForge-based workflow).
- **Integration role**: Likely improves Windows-compatible vertical-device metrics behavior for a substituted monospace font under Proton font stack.
- **Risks**: Opaque table payload is hard to review; malformed bytes can cause rendering differences or sanitizer rejection in some font toolchains.
- **Study notes**: Compare generated TTF before/after with `ttx` (`VDMX` presence/contents) and test small-size rasterization in Wine/Proton apps.

### `sources/gaming/proton/fonts/patches/Malgun-FontMenuNameDB`
- **Purpose**: Maps `SourceHanSansK-Regular` menu naming to **Malgun Gothic** naming.
- **Important symbols/config**: Section key `[SourceHanSansK-Regular]`; localized family/style (`0x412` Korean); English fallback `f=Malgun Gothic`, `s=Regular`.
- **Dependencies**: Depends on whichever build step consumes `FontMenuNameDB` files to rewrite name/menu metadata.
- **Integration role**: Enables Korean Windows font name compatibility so apps requesting Malgun Gothic can resolve to replacement font.
- **Risks**: Name-only substitution may not match original metrics/hinting; possible UI clipping/reflow in sensitive layouts.
- **Study notes**: Validate name table IDs after build and test Korean UI/game launchers that hardcode Malgun Gothic.

### `sources/gaming/proton/fonts/patches/NSimSun-FontMenuNameDB`
- **Purpose**: Maps `SourceHanSansSC-Regular` to **NSimSun** naming.
- **Important symbols/config**: Locale `0x804` (Simplified Chinese), Chinese family/style strings, English `NSimSun` + `Regular`.
- **Dependencies**: Same `FontMenuNameDB` consumer in font build pipeline.
- **Integration role**: Compatibility alias for apps expecting NSimSun.
- **Risks**: NSimSun is traditionally Song-style; mapping from Sans source can visibly diverge from expected glyph style/spacing.
- **Study notes**: Check document/editor/game text rendering where NSimSun is used for fallback or fixed-layout text.

### `sources/gaming/proton/fonts/patches/SimSun-FontMenuNameDB`
- **Purpose**: Maps `SourceHanSansSC-Regular` to **SimSun** naming.
- **Important symbols/config**: `0x804` Chinese name strings for SimSun; style regular.
- **Dependencies**: `FontMenuNameDB` parser in build tooling.
- **Integration role**: Satisfies SimSun name lookups in Windows-targeted software under Proton.
- **Risks**: SimSun expectations (serif/Song style, metrics) may not match source font; potential fidelity regressions.
- **Study notes**: Compare against NSimSun mapping behavior; test text-heavy legacy apps.

### `sources/gaming/proton/fonts/patches/UmeGothic-nametable.patch`
- **Purpose**: Rewrites name-table family/full names from `Ume Gothic` to `MS Gothic`.
- **Important symbols/config**: `namerecord` changes for **nameID 1 (Family)** and **nameID 4 (Full)** across platform/language tuples: Macintosh `langID 0x411`, Windows `0x409` and `0x411`; added explanatory comments referencing Adobe name-table note.
- **Dependencies**: TTX/XML workflow (FontTools) plus patch application.
- **Integration role**: Makes a non-Microsoft font present itself as MS Gothic for compatibility with hardcoded font-family requests.
- **Risks**: Font identity spoofing can confuse debugging/licensing audits; glyph/metric mismatch vs genuine MS Gothic may affect UI layout.
- **Study notes**: Verify resulting `name` table consistency (IDs 1/4 vs other IDs like 3) and application font fallback resolution.

### `sources/gaming/proton/fonts/patches/UmePGothic-nametable.patch`
- **Purpose**: Renames `Ume P Gothic` to `MS PGothic` in name table.
- **Important symbols/config**: Same pattern as above: update `nameID 1` and `nameID 4` for Mac/Windows + EN/JA locales; localized Japanese full-width naming (`ＭＳ Ｐゴシック`).
- **Dependencies**: FontTools TTX conversion/edit/rebuild pipeline.
- **Integration role**: Compatibility layer for software requesting MS PGothic.
- **Risks**: Proportional variant expectations may differ; spacing-sensitive UI can regress.
- **Study notes**: Test UI/dialog fonts in Japanese games and installers that explicitly request PGothic.

### `sources/gaming/proton/fonts/patches/UmeUIGothic-nametable.patch`
- **Purpose**: Renames `Ume UI Gothic` to `MS UI Gothic` in name table records.
- **Important symbols/config**: `nameID 1` and `nameID 4` changed across same platform/lang coverage; comments added with Adobe reference.
- **Dependencies**: TTX-based name-table editing and rebuild.
- **Integration role**: Supplies MS UI Gothic-compatible naming for Windows UI font requests under Proton.
- **Risks**: Snippet shows `++    <!--` lines in one hunk; if literal, that could inject stray `+` into XML and break parsing/build. Also same identity/metric mismatch risk as other spoof patches.
- **Study notes**: Confirm patch file syntax is clean (single diff marker only), then run XML/ttx validation before packaging.

### `sources/gaming/proton/fonts/patches/YaHei-FontMenuNameDB`
- **Purpose**: Maps `SourceHanSansSC-Regular` to **Microsoft YaHei** naming.
- **Important symbols/config**: Chinese family string `\5FAE\8F6F\96C5\9ED1`, locale `0x804`, English `Microsoft YaHei`, style regular.
- **Dependencies**: Build stage that applies `FontMenuNameDB` mappings into font metadata.
- **Integration role**: CJK compatibility for modern Simplified Chinese UI/app font requests (YaHei commonly used in Windows-era software).
- **Risks**: Weight/style/metrics mismatches against real YaHei can alter line breaks and UI density.
- **Study notes**: Validate with Chinese UI-heavy launchers and ensure fallback order does not conflict with SimSun/NSimSun aliases.

