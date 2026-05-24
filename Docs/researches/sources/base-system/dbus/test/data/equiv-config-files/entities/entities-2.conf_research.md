# Research: sources/base-system/dbus/test/data/equiv-config-files/entities/entities-2.conf

Source group: `group-001443-7964232c256c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/dbus/test/data/equiv-config-files/entities/entities-1.conf`

### Purpose
Test fixture for D-Bus config parsing, specifically that XML/character entities are decoded correctly in bus configuration content and attributes.

### Important symbols / configuration
- `<!DOCTYPE busconfig ... busconfig.dtd>`: binds file to D-Bus busconfig DTD.
- `<user>mybususer</user>`: bus user identity fixture value.
- `<listen>unix:path=/foo/&lt;bar&gt;</listen>`: escaped `<`/`>` in endpoint path; should decode to `/foo/<bar>`.
- `<listen>tcp:port=1234</listen>`: second transport entry.
- `<includedir>basic.&#100;</includedir>`: numeric entity `&#100;` => `d`, expected `basic.d`.
- `<servicedir>/usr/&amp;share/foo</servicedir>`: `&amp;` => `&`, expected `/usr/&share/foo`.
- `<include ignore_missing="ye&#115;">nonexistent.conf&#110;</include>`:
  - `ignore_missing="yes"` via numeric entity.
  - filename becomes `nonexistent.confn`.
- `<policy context="&#100;efault">`: context resolves to `default`.
- `<allow user="*"/>`: permissive policy rule in default context.

### Dependencies
- Depends on D-Bus XML grammar and external DTD declaration (`busconfig.dtd`).
- Consumed by D-Bus test harness under `test/data/equiv-config-files/...`.

### Integration role
Acts as the “entity-heavy canonical input” for equivalence tests; likely compared against another config that uses literal characters to confirm semantic equivalence after XML parsing.

### Risks / edge cases
- External DTD URL could be a parser/network concern if not handled offline in test setup.
- Entity-decoded values like `/usr/&share/foo` are syntactically unusual paths; intentionally odd but could confuse readers as real-world config.
- `ignore_missing="yes"` masks missing file errors by design; test must assert intended behavior.

### Study notes
- This file mixes text-node entities and attribute entities, covering both parse paths.
- Good fixture for checking normalization before semantic comparison in config-equivalence logic.

---

## `sources/base-system/dbus/test/data/equiv-config-files/entities/entities-2.conf`

### Purpose
Wrapper fixture that includes `entities-1.conf`, likely used to verify include handling and equivalence behavior when entity-heavy config is indirect.

### Important symbols / configuration
- Same D-Bus `DOCTYPE` declaration.
- Minimal `<busconfig><include>entities-1.conf</include></busconfig>` structure.

### Dependencies
- Hard dependency on sibling file `entities-1.conf` being resolvable relative to test data path.
- Same parser/DTD expectations as other busconfig fixtures.

### Integration role
Provides an alternate entrypoint: instead of parsing entity content directly, parser must follow include and produce equivalent effective configuration.

### Risks / edge cases
- Relative include resolution is test-critical; path handling differences across environments could break test determinism.
- If include cycles/duplication logic is part of harness, this fixture may interact with broader include-processing rules (not visible here).

### Study notes
- Useful for separating two concerns in tests:
  1. entity decoding correctness (`entities-1.conf`)
  2. include expansion correctness (`entities-2.conf`)

