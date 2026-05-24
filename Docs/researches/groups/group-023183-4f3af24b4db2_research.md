### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/sc8280xp/sc8280xp.conf`

**Purpose**
- Top-level UCM selector for `sc8280xp` that gates support to a specific hardware identity (Lenovo ThinkPad X13s) and routes to the matching machine profile.

**Important symbols / configuration**
- `Syntax 4`: uses UCM syntax version 4.
- `If.LENOVOX13s`: conditional block for model detection.
- `Condition.Type RegexMatch`: match against a constructed DMI string.
- `Condition.String`:  
  `${sys:devices/virtual/dmi/id/board_vendor}-${sys:devices/virtual/dmi/id/product_family}`
- `Condition.Regex`: `LENOVO.*ThinkPad X13s.*`
- `True.Include.x13s.File`: includes `/Qualcomm/sc8280xp/LENOVO-X13s.conf` when matched.
- `False.Error`: hard-fails with unsupported-model message including detected vendor/family.

**Dependencies**
- Runtime access to DMI sysfs nodes:
  - `/sys/devices/virtual/dmi/id/board_vendor`
  - `/sys/devices/virtual/dmi/id/product_family`
- Presence of included UCM profile:
  - `/Qualcomm/sc8280xp/LENOVO-X13s.conf`
- ALSA UCM parser supporting Syntax 4 and `RegexMatch`.

**Integration role**
- Acts as the board-dispatch entrypoint under `ucm2/conf.d/sc8280xp/`.
- Ensures only validated `sc8280xp` machine configuration is loaded, preventing generic/incorrect routing on other devices.

**Risks**
- Regex is narrow and string-format dependent; small OEM naming differences can cause false negatives.
- Uses `False.Error` (strict failure), so unsupported/new variants won’t fall back gracefully.
- Relies on DMI fields being present and stable across firmware revisions.

**Study notes**
- Confirm this file is referenced by the corresponding card-level UCM entry for `sc8280xp`.
- Review `LENOVO-X13s.conf` for actual device graph, verbs, and mixer controls.
- If adding support for more `sc8280xp` devices, extend with additional `If.*` blocks rather than loosening this regex too broadly.
