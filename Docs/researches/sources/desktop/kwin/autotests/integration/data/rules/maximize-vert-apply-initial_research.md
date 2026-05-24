# Research: sources/desktop/kwin/autotests/integration/data/rules/maximize-vert-apply-initial

Source group: `group-010902-3ad01b520beb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/autotests/integration/data/rules/force-maximize`

**Purpose**  
Test fixture for KWin integration tests that enforces maximization on matching windows.

**Important symbols/configuration**  
- `[$Version].update_info`: declares rule migration steps (`replace-placement-string-to-enum`, `use-virtual-desktop-ids`) so parser/updater paths are exercised.
- `[General]`:
  - `count=1`
  - `rules=<UUID>` links to one rule block.
- `[ad6fd81c-... ]` rule:
  - `Description=force maximize everything`
  - `maximizehoriz=true`, `maximizevert=true`
  - `maximizehorizrule=2`, `maximizevertrule=2` (rule mode enum; from filename/description this is used as “force” behavior)
  - `types=1` (window type filter enum value)

**Dependencies**  
- KWin rules config loader/parser (INI-style groups).
- KWin rule-mode enum handling and updater pipeline referenced in `update_info`.

**Integration role**  
Used by integration tests under `autotests/integration/data/rules` to validate that force-mode maximize rules are applied during window management.

**Risks**  
- Enum-valued fields (`...rule=2`, `types=1`) are opaque and brittle if enum mappings change.
- Broad description (“everything”) depends on default matching behavior not shown in this file.

**Study notes**  
- Cross-check enum constants in KWin rule code to confirm exact meaning of `2`.
- Compare with other fixtures to see how unspecified match keys imply global matching.

---

## `sources/desktop/kwin/autotests/integration/data/rules/maximize-vert-apply-initial`

**Purpose**  
Targeted fixture for applying **vertical maximization** to a specific app/window only at initial mapping time.

**Important symbols/configuration**  
- Single rule block `[94b936eb-...]` with detailed match criteria:
  - App identity: `wmclass=kpat`, `wmclassmatch=1`, `wmclasscomplete=false`
  - Role/title filters: `windowrole=mainwindow`, `windowrolematch=1`, `title=KPatience`, `titlematch=0`
  - Host filter: `clientmachine=localhost`, `clientmachinematch=0`
  - Action: `maximizevert=true`, `maximizevertrule=3` (from filename, this mode corresponds to “apply initially”)
  - `types=1`
- `[General]` links this one rule via `count=1` and `rules=<UUID>`.

**Dependencies**  
- KWin window matching engine (`wmclass`, title, role, client machine match operators).
- Rule action application timing logic for vertical maximize initial-apply mode.

**Integration role**  
Provides deterministic matching for a known app (`kpat`) so integration tests can verify initial-state rule application without broad side effects.

**Risks**  
- Test fragility if app metadata changes (WM_CLASS/title/role differences across versions or environments).
- Match-mode integers (`*match`, `maximizevertrule`) are non-self-describing and easy to misread.

**Study notes**  
- Confirm numeric match semantics (`0/1`) in KWin rule matcher implementation.
- Validate why `wmclasscomplete=false` is needed in this case (class vs class+name matching behavior).

