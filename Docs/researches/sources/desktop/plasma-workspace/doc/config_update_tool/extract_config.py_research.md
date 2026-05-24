# Research: sources/desktop/plasma-workspace/doc/config_update_tool/extract_config.py

Source group: `group-012520-66bef622a023`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/doc/config_update_tool/extract_config.py`

### Purpose
Small documentation utility that scans installed Plasma applets (`plasmoids`), reads each applet’s `contents/config/main.xml`, and prints configuration keys in MediaWiki markup for KDE UserBase docs.

### Important symbols and configuration
- `xdg_data_dir`: optional manual override for where Plasma data is installed.
- `XDG_DATA_DIRS` environment fallback:
  - Reads `os.getenv("XDG_DATA_DIRS").split(":")`
  - Appends `/usr/share`
  - Uses first directory as base.
- `root = xdg_data_dir + "/plasma/plasmoids"`: target directory containing plasmoid packages.
- `configPath = "/contents/config/main.xml"`: fixed relative config path per plasmoid.
- XML traversal:
  - `<group name="...">` → section heading
  - `<entry name="..." type="...">` → key rows
  - skips hidden entries (`hidden="true"`)
  - reads `<default>` and `<label>` if present
  - applies type-based fallback defaults (`Bool`, `Int`, `StringList`, `String`, else `null`)

### Dependencies
- Python stdlib only: `os`, `sys`, `xml.dom.minidom`.
- Requires a Plasma installation layout with per-plasmoid `main.xml` files.
- Output format implicitly depends on MediaWiki syntax expectations.

### Integration role
- Lives under `doc/config_update_tool`, so it acts as a docs-maintenance helper rather than runtime Plasma code.
- Bridges source/distributed plasmoid config metadata into user-facing documentation (config key reference pages).

### Risks / limitations
- `os.getenv("XDG_DATA_DIRS")` can be `None`; calling `.split(":")` would crash.
- Uses only the first XDG data dir; may miss plasmoids in later paths.
- `except IOError` is narrow; parse errors or XML structure errors will abort (comment says this is intentional for debugging).
- `type` variable shadows Python built-in `type` (not fatal, but reduces clarity).
- String concatenation for paths instead of `os.path.join` reduces portability/readability.
- Assumes simple text nodes in `<default>`/`<label>`; mixed content/localization complexities are not handled.

### Study notes
- The script encodes KDE config schema conventions (`group`, `entry`, `default`, `label`, hidden keys) in a minimal extractor.
- Good candidate for modernization:
  - robust env fallback (`os.getenv(..., "")`)
  - iterate all XDG dirs
  - structured output abstraction (MediaWiki now, other formats later)
  - safer path handling and explicit XML error reporting.

