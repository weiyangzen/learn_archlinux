## CHUNK Notes — `sources/base-system/networkmanager/po/sr.po` (bytes `262144-524288`)

### Purpose
This chunk is Serbian (`sr`) localization data for NetworkManager setting documentation strings.  
It maps English `msgid` help text (from `src/libnmc-setting/settings-docs.h.in`) to Serbian `msgstr` for user-facing docs in tools like `nmcli`/libnmc-based UIs.

### Important symbols / configuration surfaced in this chunk
- PO structure: repeated `#: source-reference`, `msgid`, `msgstr`.
- Source coupling: almost all entries reference `src/libnmc-setting/settings-docs.h.in:<line>`.
- Major setting families covered in this slice:
  - `connection.*` (identity, UUID, stable-id, wait timeouts, LLDP/LLMNR/mDNS, MPTCP, MUD URL, metered, multi-connect)
  - `802-1x.*` (EAP methods, cert paths, phase2 auth, password/pin flags, system CA behavior)
  - `adsl.*`, `bluetooth.*`, `bond.*`, `bridge.*`, `bridge-port.*`
  - `cdma.*`, `gsm.*`, LTE initial EPS bearer options
  - `ipv4.*`, `ipv6.*` (DHCP IDs, DUID/IAID, DNS options/priority/search, routing table, may-fail, method, privacy, addr-gen)
  - tunnel settings (`ip-tunnel.*`), `ipvlan.*`, `macsec.*`, `macvlan.*`
  - `ovs-*`, `sriov.*`, `tc.*`, `team.*`, `tun.*`, PPP/PPPoE/proxy/serial settings.
- Enum/flag-heavy docs are common (`default=-1`, bitmasks like `0x1/0x2/...`, deprecated aliases).

### Dependencies
- Direct textual dependency on upstream docs template `settings-docs.h.in`.
- Runtime meaning depends on NetworkManager core behavior, DHCP plugins, DNS plugins (`systemd-resolved`, `dnsmasq`), supplicants (`wpa_supplicant`), and kernel/sysctl features referenced in text.
- Translation quality depends on consistency of technical tokens preserved verbatim (`NetworkManager.conf`, `ip-mptcp(8)`, RFC refs, property keys).

### Integration role
This file is not executable logic; it is documentation-localization infrastructure.  
Its correctness affects operator comprehension, safe configuration, and troubleshooting accuracy in Serbian locales.

### Risks observed
- High drift risk: many entries include versioned/deprecated semantics (e.g., “Deprecated 1.46/1.52”), plugin-specific caveats, and default fallbacks likely to change upstream.
- Security-sensitive wording must be exact (cert validation, MITM warnings, auth flags); mistranslation could lead to unsafe configs.
- Dense flag/value docs are error-prone in translation (negations, default inheritance, mutually exclusive properties).
- Chunk ends mid-entry (`src/libnmc-setting/settings-docs.h.in:391`), so this is incomplete context by design.

### Study notes
- For review passes, prioritize:
  1. Entries with security implications (`802-1x`, cert checks, password flags, DHCP identity options).
  2. Entries with `default`/fallback resolution logic and plugin-conditional behavior.
  3. Deprecated/alias properties where wording must clearly redirect to replacement keys.
- Maintain strict preservation of property names and literals in English while localizing explanatory prose.
