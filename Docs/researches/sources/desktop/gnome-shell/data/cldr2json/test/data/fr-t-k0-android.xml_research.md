# Research: sources/desktop/gnome-shell/data/cldr2json/test/data/fr-t-k0-android.xml

Source group: `group-010205-fb418894fda9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/gnome-shell/data/cldr2json/test/data/fr-t-k0-android.xml](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/data/cldr2json/test/data/fr-t-k0-android.xml)
- **Purpose:** CLDR LDML keyboard fixture describing French Android layout (`locale="fr-t-k0-android"`) for converter/testing input.
- **Important symbols/configuration:** Uses `<keyMap>` blocks for base, `shift caps`, `opt`, and `opt+shift`; each `<map>` binds `iso` key positions (for example `D01`, `C01`) to `to` output plus optional space-delimited `longPress` alternates.
- **Dependencies:** Declares `ldmlKeyboard.dtd` (`../dtd/ldmlKeyboard.dtd`), so parser behavior depends on LDML keyboard schema and XML entity decoding (`&apos;`, `&amp;`, `&lt;`, `&gt;`).
- **Integration role:** Serves as source data for `cldr2json` tests; comments indicate physical-key correspondence and help verify row/position mapping logic.
- **Risks:** Converter must correctly handle Unicode-heavy long-press sets, XML escaping, special literals like `to="\u{22}"` and `to="\"`, and modifier normalization; any tokenization bug changes output characters/order.
- **Study notes:** `A00/A01` appear only in `opt` layers, and `%` appears as a real alternative symbol in multiple long-press lists, so tests likely validate preservation rather than filtering.

### [sources/desktop/gnome-shell/data/cldr2json/test/data/fr.json](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/data/cldr2json/test/data/fr.json)
- **Purpose:** Expected JSON/golden output for the French keyboard after conversion from LDML input.
- **Important symbols/configuration:** Top-level fields are `locale`, `name`, and `levels`; each level has `level`, `mode`, and `rows`, where each key is an array with primary glyph first and long-press variants after.
- **Dependencies:** Consumed by test assertions that compare converter output structurally and in-order; relies on stable ordering of rows, keys, and alternates.
- **Integration role:** Encodes normalized runtime-ready layout data (no ISO codes/comments), mapping modifiers to modes (`""/default`, `shift/latched`, `opt/locked`, `opt+shift/locked`).
- **Risks:** Information loss from source is intentional but sensitive: physical key ids and locale extension (`-t-k0-android`) are absent; a converter change in locale canonicalization, layer naming, or row grouping can break behavior/tests.
- **Study notes:** This file is useful to infer conversion rules: XML entities become literal characters, quote/backslash handling is normalized, and only mapped keys per modifier set are emitted in each row.

