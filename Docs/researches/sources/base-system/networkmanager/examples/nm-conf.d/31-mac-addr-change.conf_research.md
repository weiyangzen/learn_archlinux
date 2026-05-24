# Research: sources/base-system/networkmanager/examples/nm-conf.d/31-mac-addr-change.conf

Source group: `group-003907-f91940ba01fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/examples/nm-conf.d/30-anon.conf`

**Purpose**
- Example `NetworkManager` drop-in that shifts default connection behavior toward privacy/anonymity.
- Intended to be copied to `/etc/NetworkManager/conf.d/30-anon.conf`.

**Important symbols/config**
- `[device-30-anon]`
  - `wifi.scan-rand-mac-address=yes`: randomizes MAC during Wi‑Fi scanning.
- `[connection-30-anon]` (default profile values)
  - `connection.stable-id=${RANDOM}`: per-activation randomized identity seed.
  - `ethernet.cloned-mac-address=stable`, `wifi.cloned-mac-address=stable`: derive stable spoofed MAC from `stable-id`.
  - `ipv6.ip6-privacy=2`: enable IPv6 privacy addresses.
  - `ipv4.dhcp-client-id=stable`, `ipv6.dhcp-duid=stable-uuid`: stable DHCP identifiers derived from `stable-id`.

**Dependencies / references**
- `NetworkManager.conf(5)` default layering behavior.
- `nm-settings(5)` property semantics.
- `nmcli` for inspection/overrides (`connection show/modify` examples included).
- RFC 7844 guidance (DHCP anonymity profiles), with explicit note that this sample chooses a stable-id-derived default model instead of strict RFC 7844 combinations.

**Integration role**
- Provides global defaults only; per-connection settings still override.
- Works as a policy baseline for unmanaged/legacy profiles where explicit privacy settings are absent.

**Risks**
- Can break workflows that depend on fixed MAC/DHCP identity (DHCP reservations, MAC allowlists, network access controls).
- `${RANDOM}` for `connection.stable-id` increases unlinkability but also reduces identity continuity across activations.
- Behavior differs from strict RFC 7844 examples; operators may assume stronger/different anonymity semantics than actually configured.

**Study notes**
- Validate effective inheritance with `nmcli -f ... connection show "$CON_NAME"` as shown in comments.
- Compare outcomes for `connection.stable-id` variants (`${CONNECTION}`, `${CONNECTION}/${BOOT}`, literal groups) to control linkability scope.


### `sources/base-system/networkmanager/examples/nm-conf.d/31-mac-addr-change.conf`

**Purpose**
- Example mitigation for drivers known to mishandle MAC address changes.
- Disables scan randomization and preserves hardware MAC on affected devices.

**Important symbols/config**
- `[device-31-mac-addr-change]`
  - `match-device=driver:eagle_sdio,driver:wl`
  - `wifi.scan-rand-mac-address=no`
- `[connection-31-mac-addr-change]`
  - Same `match-device=...`
  - `wifi.cloned-mac-address=preserve` (documented as likely same as existing default; mostly explicitness).

**Dependencies / references**
- `NetworkManager.conf` matching/default semantics.
- Driver-name matching support in NetworkManager device matching.
- Linked GNOME bug (`777523`) as historical rationale.

**Integration role**
- Targeted compatibility override layer for a narrow hardware/driver subset.
- Acts as a counter-policy to privacy defaults on unsupported hardware.

**Risks**
- Reduces privacy on matched devices (real MAC exposed during scan/association).
- Driver-name matching can miss variants or become stale as driver naming changes.
- If copied broadly without review, may disable privacy features more than intended.

**Study notes**
- Confirm driver names on host before relying on match rules.
- Check precedence with other `conf.d` files (including privacy snippets like `30-anon.conf`) and verify final profile/device behavior with `nmcli`.

