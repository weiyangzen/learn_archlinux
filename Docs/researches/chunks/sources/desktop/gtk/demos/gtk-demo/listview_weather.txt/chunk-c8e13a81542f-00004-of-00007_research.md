## `sources/desktop/gtk/demos/gtk-demo/listview_weather.txt` (CHUNK `chunk-c8e13a81542f-00004-of-00007`)

- **Purpose**
  - This chunk is a large **time-series weather fixture** (hourly-ish rows) likely used by the GTK listview weather demo as sample dataset content.
  - It spans roughly mid-2014 through 2015-09 in this slice.

- **Important symbols / implicit schema**
  - Row shape appears to be: `timestamp,temperature,sky_code,weather_code`.
  - Example sky/coverage tokens: `FEW`, `SCT`, `BKN`, `OVC`, `NSC`, `VV`, `M`.
  - Example weather tokens: `-RA`, `SHRA`, `-TSRA`, `VCTS`, `BR`, `FG`, `MIFG`, `BCFG`, `FZFG`, `-DZ`, `-SN`, mixed combos like `SHRA VCTS`.
  - Special placeholder-like values appear: `/////////`.
  - Temperatures include negatives and high positives (likely Celsius, but unit is not declared in this chunk).

- **Dependencies**
  - Depends on a consumer/parser that can:
    - split comma-delimited rows,
    - parse timestamp format `YYYY-MM-DD HH:MM`,
    - handle weather-code strings containing spaces,
    - tolerate METAR-like abbreviations and occasional placeholders.

- **Integration role**
  - Serves as **data input** for UI/model behavior in a weather listview demo (loading, rendering, sorting/grouping/filtering over large record counts).
  - This chunk alone stresses long-list handling and mixed-condition formatting.

- **Risks / data quality observations**
  - Chunk boundaries include broken lines (e.g., starts with `,SCT,M`, ends with truncated `2015-0`), so this partial view is not directly parse-safe by itself.
  - Some rows are missing expected hours or have irregular intervals.
  - Placeholder tokens (`/////////`) and mixed code formats may require defensive parsing.
  - Unit and timezone are not explicitly encoded in this chunk.

- **Study notes**
  - Treat this file as a **fixture, not authoritative meteorology data**.
  - When building ingestion tests, include cases for:
    - malformed/incomplete rows,
    - unknown tokens,
    - multi-token weather fields,
    - missing intervals,
    - negative temperatures.
