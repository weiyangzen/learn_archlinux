## CHUNK Notes — `sources/desktop/gtk/demos/gtk-demo/color.names.txt` (bytes `2621440-2883584`)

**Purpose**
- This chunk is a dense color-catalog data segment (entries roughly `7856` through `8642`).
- It maps color names to multiple color-space representations and similarity metadata.

**Observed Record Structure**
- Most lines follow a fixed schema:
- `<id> <name> rgb R G B hex #RRGGBB hsv H S V xyz X Y Z lab L a b lch L C H cmyk C M Y K <nearest1>[id][r,g,b](dist):... <n> <keyword1:keyword2:...>`
- The chunk begins and ends mid-record, so parser logic must tolerate partial lines at boundaries.

**Important Symbols / Data Conventions**
- Canonical name tokens include underscores/apostrophes/slashes/numbers (examples: `st._patrick's_blue`, `cyan_/_aqua`, `PMS803_2X`).
- Many aliases/duplicates exist with identical RGB (e.g., `teal`/`stormcloud`, `tawny`/`tenn`/`tenne`).
- “Nearest” list encodes related colors with an internal id, RGB triplet, and a distance score in parentheses.
- Final integer + colon-delimited token list appears to be a compact search/index hint set.

**Dependencies / Contract**
- This is data-only; dependency is the consumer/parser in `gtk-demo` (inference).
- Any loader depends on strict token order, numeric parsing, delimiter handling (`[]`, `()`, `:`, `_`, `/`, apostrophes), and UTF-8-safe text handling.

**Integration Role (inference)**
- Likely feeds demo features like color search, name lookup, and nearest-color suggestions.
- Supports both canonical names and broad alias vocabulary (PMS, style/palette names, common web names).

**Risks**
- Very large flat text file: startup/read-time and memory pressure if fully loaded eagerly.
- Format fragility: minor delimiter changes can break parsers.
- Duplicate names with different RGB and duplicate RGB with different names can cause ambiguous lookup behavior.
- Boundary truncation risk when chunked/streamed processing is used.

**Study Notes**
- Useful anchor fields for parser tests: `id`, `name`, `rgb`, `hex`, and first nearest-neighbor tuple.
- Validate edge-case names with punctuation and mixed casing.
- Build tests for: duplicate keys, identical colors under multiple names, and incomplete trailing/leading records.

