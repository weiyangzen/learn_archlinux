# Research: sources/virtualization-containers/moby/integration/networking/testdata/TestEtcHostsDisconnect1.golden

Source group: `group-032743-574f66b6cf1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/integration/networking/testdata/TestEtcHostsDisconnect1.golden`
- **Purpose:** Baseline expected `/etc/hosts` state for the disconnect test sequence before/at initial multi-network attachment stage.
- **Important symbols/configuration:**  
  - Standard localhost IPv4/IPv6 entries.  
  - Static host mapping: `192.0.2.3` and `2001:db8::1234` for `otherhost.invalid` (documentation/test ranges).  
  - Container self-name mappings for `c1.invalid c1` on two networks:  
    - `192.168.123.2` + `fde6:be58:aedf::2`  
    - `192.168.124.2` + `fdd2:c4e3:c4d5::2`
- **Dependencies:** Golden-file assertion logic in Moby integration tests; Docker/libnetwork hostfile generation.
- **Integration role:** Confirms multi-network dual-stack entries are both present and name aliases are duplicated per attached network.
- **Risks:** Test is order-sensitive; any change in host-entry sorting or dedupe policy may fail this snapshot.
- **Study notes:** Compare with `Disconnect2/4/5` to understand removal behavior; compare with `Disconnect3` for re-add ordering.

### `sources/virtualization-containers/moby/integration/networking/testdata/TestEtcHostsDisconnect2.golden`
- **Purpose:** Expected `/etc/hosts` after one network/address set is removed.
- **Important symbols/configuration:** Only `192.168.124.2` and `fdd2:c4e3:c4d5::2` remain for `c1.invalid c1`; the `192.168.123.2`/`fde6:...` pair is gone.
- **Dependencies:** Correct network disconnect event propagation into container hosts-file rewrite.
- **Integration role:** Verifies selective deletion of aliases/IPs tied to one detached network while preserving unrelated entries.
- **Risks:** If implementation matches by hostname only (not network-scoped IP), it could over-delete both sets.
- **Study notes:** This is the key “partial disconnect” expected state.

### `sources/virtualization-containers/moby/integration/networking/testdata/TestEtcHostsDisconnect3.golden`
- **Purpose:** Expected state after previously removed network mapping is reintroduced.
- **Important symbols/configuration:** Both `c1` network address pairs exist again, but `192.168.124.2`/`fdd2:...` appear before re-added `192.168.123.2`/`fde6:...`.
- **Dependencies:** Connect/reconnect path and deterministic append/update behavior in host-entry writer.
- **Integration role:** Validates re-attach recovers missing aliases without disturbing persistent entries.
- **Risks:** Ordering drift may indicate unstable merge logic and create flaky tests.
- **Study notes:** Re-add appears appended, not restored to original position.

### `sources/virtualization-containers/moby/integration/networking/testdata/TestEtcHostsDisconnect4.golden`
- **Purpose:** Another post-disconnect expected snapshot matching the single-network-attached state.
- **Important symbols/configuration:** Same effective content as `Disconnect2.golden`.
- **Dependencies:** Idempotent disconnect handling and repeatable rewrite.
- **Integration role:** Likely checks repeated/discrete disconnect transitions produce stable output.
- **Risks:** Duplicate files with identical content can hide scenario intent unless test names are reviewed.
- **Study notes:** Treat as state-equivalence assertion for a different step/path than file 2.

### `sources/virtualization-containers/moby/integration/networking/testdata/TestEtcHostsDisconnect5.golden`
- **Purpose:** Final expected state after full cleanup/disconnect from test networks.
- **Important symbols/configuration:** All `c1.invalid c1` network IP lines are removed; only localhost defaults plus `otherhost.invalid` remain.
- **Dependencies:** Full detach logic and retention of non-network static host mappings.
- **Integration role:** Verifies disconnect cleanup does not remove user/static host entries (`otherhost.invalid`).
- **Risks:** Over-aggressive cleanup could delete static `--add-host` style entries; under-cleanup could leave stale container IPs.
- **Study notes:** Represents terminal “no network-derived self-aliases” condition.

