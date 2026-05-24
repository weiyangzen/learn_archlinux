# Research: sources/multimedia/sof/tools/topology/topology2/include/controls/common.conf

Source group: `group-026217-1c14117d2827`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/topology/topology2/include/controls/bytes.conf`
- **Purpose:** Defines `Class.Control."bytes"` for ALSA topology byte-array controls (custom DSP payload controls like EQ blobs), with defaults and handler binding.
- **Important symbols/config:**
  - Attributes: `name`, `index`, `instance`, `max`, `base`, `num_regs`, `mask`, `access`.
  - `DefineArgument."index"` typed as integer; constructor uses `index` + `instance`; `index` is mandatory; `instance` must be unique in-node.
  - `access` constrained to a fixed allowed set (`read_write`, `tlv_read`, `tlv_callback`, etc.).
  - Embedded defaults:
    - `Object.Base.ops.1`: `name "ctl"`, `info "bytes"`.
    - `Object.Base.extops.1`: `name "extctl"`, `get 258`, `put 258` (explicit byte get/put binding).
    - Default `max 1024`; default access list includes `tlv_write`, `tlv_read`, `tlv_callback`.
- **Dependencies:** Includes `controls/common.conf`; relies on base classes `ops` and `extops` defined there.
- **Integration role:** Provides a reusable control template used by topology objects that need byte/TLV transfer semantics to driver callbacks.
- **Risks:**
  - Comment typo (`Object.Contorl`) could confuse readers.
  - `base/num_regs/mask` are defined without local type/constraints, so misuse may only fail later.
  - Hardcoded op IDs (`258`) couple config to driver ABI expectations.
- **Study notes:** Compare with mixer/enum access policy to see shared control surface; trace where handler IDs `257/258/259` are decoded in the topology/compiler and kernel side.

### `sources/multimedia/sof/tools/topology/topology2/include/controls/common.conf`
- **Purpose:** Shared foundational control classes used by specific control types.
- **Important symbols/config:**
  - `Class.Base."channel"`: `name`, `reg`, `shift`; defaults `reg 1`, `shift 1`; unique `instance`.
  - `Class.Base."ops"`: `name`, `info`, optional `get/put`; `info` mandatory.
  - `Class.Base."extops"`: `name`, `get`, `put`; `get/put` mandatory.
  - `Class.Base."scale"`: `min`, `step`, `mute`; defaults `-6400`, `200`, `1` (documented as `-64dB`, `2dB` steps).
  - `Class.Base."tlv"` and `Class.Base."text"`: lightweight named containers with unique `instance`.
- **Dependencies:** No include shown; acts as dependency target for other control class files.
- **Integration role:** Canonical vocabulary for control composition (channels, ops/extops, scale/TLV/text) across mixer/enum/bytes declarations.
- **Risks:**
  - Mostly untyped numeric fields increase reliance on downstream validation.
  - Defaults (`channel.reg/shift = 1`) may be surprising if omitted accidentally.
- **Study notes:** This file is the schema backbone; understanding constructor/mandatory/unique semantics here clarifies most control object behavior elsewhere.

### `sources/multimedia/sof/tools/topology/topology2/include/controls/enum.conf`
- **Purpose:** Defines `Class.Control."enum"` for enumerated kcontrols.
- **Important symbols/config:**
  - Attributes: `index`, `instance`, `name`, `access`.
  - `name` is typed string and documented as required for inclusion in built topology.
  - Constructor uses `index` + `instance`; `instance` uniqueness enforced.
  - `access` uses the same allowed-value set as other control classes.
- **Dependencies:** Includes `controls/common.conf`; expected to be composed with `Object.Base.text`, `channel`, and `ops` objects per usage comments.
- **Integration role:** Schema shell for enum controls; actual options/behavior come from linked text/channel/ops child objects.
- **Risks:**
  - No explicit `mandatory` list in class block; practical requirements are partly documentary (risk of under-specified objects).
  - Access is `compound`; malformed lists could pass local structure checks but fail in toolchain stages.
- **Study notes:** Follow example pattern closely (text values + ops IDs). Validate how enum values are serialized by `alsatplg` when `name` or linked text objects are missing.

### `sources/multimedia/sof/tools/topology/topology2/include/controls/mixer.conf`
- **Purpose:** Defines `Class.Control."mixer"` for volume/mixer kcontrols with optional LED-related attributes.
- **Important symbols/config:**
  - Attributes: `index`, `instance`, `name`, `max` (mandatory), `invert`, `mute_led_use`, `mute_led_direction`, `access`.
  - `invert` constrained to `"true"`/`"false"` string values; default `"false"`.
  - `mute_led_*` use `token_ref "mute_led.word"` and default to `0`.
  - Constructor uses `index` + `instance`; uniqueness on `instance`.
  - `access` constrained to standard shared access flags.
- **Dependencies:** Includes `controls/common.conf`; intended composition with base `channel`, `ops`, and `tlv`.
- **Integration role:** Primary reusable class for playback/capture gain controls in topology descriptions, with policy hooks for mute LED behavior.
- **Risks:**
  - `invert` as string (not boolean) can cause subtle misconfiguration if values are not exact.
  - Token references (`mute_led.word`) depend on external token definitions not visible here.
  - `max` mandatory but untyped; invalid numeric formats may fail late.
- **Study notes:** Check token definition sources for `mute_led.word`; compare runtime behavior between `ops` IDs used here and in bytes/enum controls to map handler conventions.

