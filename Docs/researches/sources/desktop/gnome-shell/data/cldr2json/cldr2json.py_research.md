# Research: sources/desktop/gnome-shell/data/cldr2json/cldr2json.py

Source group: `group-010203-d5b3ddf03146`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gnome-shell/data/cldr2json/README.md`

- **Purpose:** Documents a conversion utility that turns Unicode CLDR Android keyboard XML layouts into GNOME Shell-consumable JSON layout files.
- **Usage contract:** `./cldr2json <input file or directory> <output directory>`, with support for converting a whole CLDR Android layout directory.
- **Key configuration concept:** Locale-to-XKB mapping is heuristic and imperfect; explicit fixes live in `LOCALE_TO_XKB_OVERRIDES` in the script.
- **Integration role:** Serves as operator/developer guidance for feeding upstream CLDR keyboard data (`keyboards.zip`) into GNOME Shell’s keyboard layout data pipeline.
- **Risks called out by doc:** Heuristic locale mapping can fail (example: `en` should map to `us`), producing warnings and requiring manual override additions.
- **Study notes:** The README defines mapping priority order clearly; when analyzing conversion mismatches, start with override table before debugging XML parsing.

### FILE: `sources/desktop/gnome-shell/data/cldr2json/cldr2json.py`

- **Purpose:** CLI converter that parses CLDR Android keyboard XML (`*-t-k0-android.xml`) and writes per-layout JSON files named by XKB layout ID.
- **Important symbols/configuration:**
- `ESCAPE_PATTERN`: decodes CLDR-style `\u{...}` sequences.
- `ISO_PATTERN`: validates key ISO codes (`[A-E][0-9]+`) and filters invalid keys.
- `LOCALE_TO_XKB_OVERRIDES`: explicit locale→XKB mapping fixes (including disable via `None`, e.g., `zu`).
- `name_to_xkb`: global map built from GNOME Desktop XKB metadata at import time.
- `DEBUG` env var enables debug logging.
- **Core functions and behavior:**
- `parse_single_key()`: unescapes Unicode codepoint notation.
- `parse_rows()`: builds keyboard rows from `<map>` entries, includes long-press alternatives in `strings`, sorts rows/keys by ISO coordinates.
- `convert_xml()`: extracts locale/name and translates `<keyMap>` entries into `levels` with mode heuristic (`default` / `latched` for shift / `locked`).
- `locale_to_xkb()`: tries override, exact name match, token-based fallback heuristics, then raises `KeyError` on unresolved mapping.
- `convert_file()`: parses XML, resolves XKB name, writes JSON with exclusive create (`'x'`) and skips existing files.
- `load_xkb_mappings()`: queries `GnomeDesktop.XkbInfo` for display-name→layout-id mapping.
- **Dependencies:**
- Python stdlib: `glob`, `json`, `locale`, `logging`, `os`, `re`, `sys`, `xml.etree.ElementTree`.
- GI stack: `gi` + `GnomeDesktop` introspection (`require_version('GnomeDesktop', '3.0')`), so runtime requires GNOME desktop introspection packages.
- **Integration role:** Bridge between upstream CLDR XML naming and GNOME/XKB layout identifiers; output JSON appears intended for GNOME Shell keyboard layout assets.
- **Risks/limitations:**
- Heuristic XKB resolution can mis-map or fail; correctness depends on `display_name` matching and override maintenance.
- `locale.setlocale(LC_ALL, "C")` affects process-wide locale behavior.
- Global initialization (`load_xkb_mappings()` at import) can fail early if GI/GNOMEDesktop unavailable.
- Existing outputs are never overwritten (`FileExistsError` path), which avoids clobbering but can leave stale data.
- `convert_xml()` assigns `locale`/`name` from iteration variables without guarding missing elements.
- **Study notes:** For debugging conversion gaps, inspect `locale_to_xkb()` decision path with `DEBUG=1`; for data freshness, remove old JSON outputs before rerun since updates are skipped on existing files.

