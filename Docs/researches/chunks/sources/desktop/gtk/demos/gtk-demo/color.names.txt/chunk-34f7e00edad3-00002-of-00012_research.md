## Chunk: `sources/desktop/gtk/demos/gtk-demo/color.names.txt` (bytes `262144-524288`)

- **Purpose**
  - This chunk is a large, line-oriented color reference dataset used by GTK demo assets.
  - It maps many named colors (including PMS and common names) to multiple color-space representations and near-name neighbors.

- **Observed structure (inferred from rows)**
  - Typical row pattern:  
    `index name rgb R G B hex #...... hsv ... xyz ... lab ... lch ... cmyk ... neighbor1[...]... neighborN[...] rank/tier tokens`
  - Fields visible in this chunk:
    - Numeric row/index (`797`, `1450`, etc.).
    - Canonical name (`PMS620`, `azure`, `black_bean`, etc.).
    - Color spaces: `rgb`, `hex`, `hsv`, `xyz`, `lab`, `lch`, `cmyk`.
    - Similar-color candidates with IDs and RGB plus a distance-like value in parentheses.
    - Final tokenized keywords (`foo:bar:baz`) and a small integer class/rank field.

- **Important symbols / data conventions**
  - Names use mixed styles: underscores, slashes (`blue/grey`), uppercase PMS labels, aliases, and repeated names with different RGBs.
  - Some entries are explicit aliases with same values (`azure` / `azure_mist` / `azure_mist/web`).
  - Escaped text appears (`mountain&#039;s`), suggesting HTML-escaped upstream data in places.
  - Includes extreme colors (`#000000`, `#FFFFFF`, `#00FFFF`) and many near-duplicates.

- **Dependencies and integration role**
  - No executable logic in this chunk; it is a data dependency.
  - Likely consumed by GTK demo color-name lookup/search/matching UI, where:
    - multi-space fields support conversions/display,
    - neighbor lists support “closest color” features,
    - token tails support keyword search/indexing.

- **Risks / maintenance concerns**
  - **Parsing fragility**: whitespace-delimited parsing can break because rows contain variable tail sections.
  - **Name collisions**: repeated canonical names with different RGB values can cause ambiguous lookups if keyed only by name.
  - **Alias normalization**: variants (`blue/grey`, `_`, case differences, PMS prefixes) need consistent normalization rules.
  - **Data cleanliness**: escaped entities and style variance can leak into UI/search unless sanitized.
  - **Chunked processing risk**: this is mid-file; consumers must not assume header/context exists in each chunk.

- **Study notes**
  - Build a schema-aware parser instead of naive split-by-space.
  - Decide primary key strategy early (`index` + `name` is safer than `name` alone).
  - Normalize display/search names separately from canonical storage names.
  - If using nearest-neighbor data, verify whether the trailing float is a distance metric and preserve precision.
