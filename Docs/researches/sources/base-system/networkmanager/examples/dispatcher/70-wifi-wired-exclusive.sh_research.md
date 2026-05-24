# Research: sources/base-system/networkmanager/examples/dispatcher/70-wifi-wired-exclusive.sh

Source group: `group-003904-3be574b233d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `10-ifcfg-rh-routes.sh`
**Purpose**
- Dispatcher hook for `pre-up` and `down` that applies/removes policy routing rules (and adds routes on `pre-up`) from legacy `/etc/sysconfig/network-scripts/` files (`route*`, `rule*`), compatible with Fedora/RHEL ifcfg style.

**Important symbols/config**
- Action gate: only runs for `$2 in {pre-up, down}`.
- Connection/profile detection: `CONNECTION_FILENAME` matched against `^/etc/sysconfig/network-scripts/ifcfg-...`.
- Interface/profile selectors: `DEVICE_IP_IFACE`, derived `profile`.
- Parsers:
  - `handle_file()`: “new format” (`ADDRESS0`, `NETMASK0`, `GATEWAY0`...) using `ipcalc -p`.
  - `handle_ip_file()`: “old format” raw `ip route/rule` lines.
- Ignore regex: `MATCH='^[[:space:]]*(\#.*)?$'` skips blank/comment lines.

**Dependencies**
- Shell/tools: `bash`, `grep`, `cat`, `/sbin/ip`, `ipcalc`.
- Runtime env from NetworkManager dispatcher (`CONNECTION_FILENAME`, `DEVICE_IP_IFACE`, args).

**Integration role**
- Intended in both `dispatcher.d/` and `dispatcher.d/pre-up.d/` (optionally symlinked into `no-wait.d` to reduce activation delay).
- Bridges NetworkManager with legacy sysconfig route/rule configuration.

**Risks**
- Sources config files via `. $1` and uses `eval` repeatedly; malformed or malicious file content can execute code.
- No idempotency handling (`ip ... add` may fail on duplicates); errors are not explicitly managed.
- Unquoted arg usage in some calls can cause word-splitting edge cases.
- Route deletion is delegated to NM; script only deletes rules on `down`.

**Study notes**
- Verify expected env vars from NM dispatcher in your target distro/version.
- Audit whether `ipcalc` is guaranteed present.
- If hardening, replace `eval`/sourcing with strict parsers.

---

### `70-wifi-wired-exclusive.sh`
**Purpose**
- Enforces Wi‑Fi/wired mutual exclusion: if any ethernet device is connected, turn Wi‑Fi off; otherwise turn Wi‑Fi on.

**Important symbols/config**
- `LC_ALL=C` for stable command output parsing.
- Decision logic: `nmcli -t --fields type,state dev | grep -E "ethernet:connected"`.

**Dependencies**
- `bash`, `nmcli`, `grep`.

**Integration role**
- Generic dispatcher script (runs on dispatcher events) to implement simple policy behavior at host level.

**Risks**
- Global side effect: toggles all Wi‑Fi radio state, not per-connection/per-interface.
- No event filtering; may run often and flap under transient wired state changes.
- Assumes `nmcli` output format remains compatible.

**Study notes**
- Consider restricting to relevant dispatcher actions/interfaces for fewer unnecessary toggles.
- For production, add logging and debounce/race handling.

---

### `geneve`
**Purpose**
- NetworkManager **device handler** example for creating/managing GENEVE links via a generic NM connection (`generic.device-handler geneve`).

**Important symbols/config**
- Inputs:
  - Positional: `$1` = interface name, `$2` = action (`device-add` / `device-delete`).
  - NM user properties via env: `CONNECTION_USER_GENEVE__REMOTE`, `__VNI`, optional `__TTL`, `__DSTPORT`.
- Helper functions:
  - `require`: checks required command availability.
  - `get_iplink_param`: reads live link attributes using `ip -j -d link ... | jq`.
- NM contract:
  - On successful `device-add`, must print `IFINDEX=<index>` to stdout.

**Dependencies**
- `/bin/sh`, `ip`, `jq`, `/sys/class/net/...`.

**Integration role**
- Extends NM to support custom link lifecycle in dispatcher `device` handler path, while NM handles subsequent IP configuration.

**Risks**
- `jq` hard dependency; missing package causes immediate failure.
- References `${tos:+...}` in `ip link add`, but `tos` is never initialized in script (likely leftover/partial feature).
- Limited validation for numeric/range correctness of `vni`, `ttl`, `dstport`.
- Existing-interface compatibility checks are strict but only for selected fields.

**Study notes**
- Confirm exact env-var name mapping from `[user]` keys in your NM version.
- If promoting beyond example, remove/implement `tos`, add stronger input validation and structured logging.

