# Research: sources/base-system/networkmanager/src/libnm-systemd-shared/src/shared/dns-domain.h

Source group: `group-004070-b96cf05b7839`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `dns-domain.c`
**Purpose**
- Core DNS label/name parsing and encoding helpers used by shared NetworkManager/systemd code, with many upstream features intentionally compiled out (`#if 0 /* NM_IGNORED */`).

**Important symbols/config**
- Active: `dns_label_unescape`, `dns_label_escape`, `dns_name_concat`, `dns_name_is_root`, `dns_name_is_single_label`, `dns_name_to_wire_format`, `dns_name_from_wire_format`.
- Key flags: `DNS_LABEL_LDH`, `DNS_LABEL_NO_ESCAPES`, `DNS_LABEL_LEAVE_TRAILING_DOT`.
- Enforces DNS size limits (`DNS_LABEL_MAX`, `DNS_HOSTNAME_MAX`) and returns negative `errno` style errors.

**Dependencies**
- String/ASCII helpers (`string-util.h`, `strv.h`, `utf8.h`), allocation helpers (`GREEDY_REALLOC`), and DNS constants/types from local shared headers.
- Wire-format conversion relies on RFC 1035 label rules and internal escape/unescape round-tripping.

**Integration role**
- Acts as normalization and validation foundation: higher-level code can validate names by attempting parse/concat, and serialize/deserialize names for protocol payloads (notably DHCP/DNS-related option handling).

**Risks**
- Behavior is strict: malformed escapes, control chars, repeated trailing dots, and overlong names fail hard with `-EINVAL`/`-ENOBUFS`.
- Large blocks are disabled in this NM import; upstream API surface in headers may drift from compiled implementation.
- `dns_name_from_wire_format` accepts partial names (explicit compatibility choice), which may differ from strict RFC expectations.

**Study notes**
- `dns_name_concat(..., ret=NULL)` is used as a pure validation path.
- Unescaped-length accounting (not escaped output length) is used for hostname max-length enforcement.

---

### `dns-domain.h`
**Purpose**
- Public interface for DNS/domain utilities in this shared layer.

**Important symbols/config**
- Declares `DNSLabelFlags` and all label/name helpers, including many APIs that are disabled in this NM source variant.
- Inline helpers:
- `dns_name_parent()` delegates to `dns_label_unescape(..., NULL, DNS_LABEL_MAX, 0)`.
- `dns_name_is_valid()` / `dns_name_is_valid_ldh()` validate indirectly through `dns_name_concat`.

**Dependencies**
- `dns-def.h` (limits/constants), `hashmap.h` (hash ops declarations), `in-addr-util.h` (address types).

**Integration role**
- Central contract consumed by callers needing name parsing, normalization, comparison, and wire conversion.

**Risks**
- Header exposes functions not compiled in `dns-domain.c` due to `NM_IGNORED` blocks; requires either alternate definitions or careful non-use.
- Validation semantics inherit `dns_name_concat` behavior; any change there cascades to “is valid” checks.

**Study notes**
- Good entry points for call-graph tracing: `dns_name_is_valid`, `dns_name_to_wire_format`, `dns_name_from_wire_format`.

---

### `log-link.h`
**Purpose**
- Logging convenience macros that attach interface context (`INTERFACE=`) to log records, optionally via a `Link` object.

**Important symbols/config**
- Base macros: `log_interface_full_errno_zerook`, `log_interface_full_errno`.
- Link wrappers: `log_link_*` families (`debug/info/notice/warning/error` and `_errno` variants).
- Requires a `Link` struct with `char *ifname` (documented in header comment).

**Dependencies**
- `log.h` backends (`log_object_internal`, `log_internal`) and log levels.
- `ASSERT_NON_ZERO` for non-zero error enforcement in `_errno` variants.

**Integration role**
- Standardizes contextual logging for link/interface operations without repeating metadata plumbing.

**Risks**
- Macro-based API: type assumptions are unchecked at compile time beyond member access; misuse can cause confusing errors.
- `_errno` variants assert non-zero errors; passing 0 is a logic bug.

**Study notes**
- `LOG_LINK_MESSAGE` and `LOG_LINK_INTERFACE` are formatting helpers for structured logging fields.

---

### `web-util.c`
**Purpose**
- URL validation helpers; in this NM variant, only HTTP(S) validation is active.

**Important symbols/config**
- Active: `http_url_is_valid`.
- Disabled (`NM_IGNORED`): `http_etag_is_valid`, `file_url_is_valid`, `documentation_url_is_valid`.
- Contains explicit NM guard comment: behavior of `http_url_is_valid()` must remain stable across re-imports.

**Dependencies**
- `string-util.h` macros/helpers (`isempty`, `STARTSWITH_SET`), ASCII validation helper (`ascii_is_valid`).

**Integration role**
- Lightweight input gate for URLs used by NetworkManager-owned code paths.

**Risks**
- Validation is intentionally minimal: only scheme prefix (`http://` or `https://`), non-empty tail, ASCII-only tail.
- No host/path semantic validation (DNS/IP format, RFC URL grammar, percent-encoding correctness, etc.).

**Study notes**
- The “must not change behavior” comment is a maintenance hotspot; treat as compatibility contract.

---

### `web-util.h`
**Purpose**
- Declarations for web/url helper functions.

**Important symbols/config**
- Declares `http_url_is_valid`, `file_url_is_valid`, `documentation_url_is_valid`, `http_etag_is_valid`.
- Uses `_pure_` attribute on URL validators.

**Dependencies**
- `macro.h` for attributes/macros.

**Integration role**
- Shared include surface for modules performing URL/documentation-link checks.

**Risks**
- Declares functions currently disabled in `web-util.c` for this import; can lead to unresolved references unless avoided or defined elsewhere.
- Contract mismatch risk between header and implementation during upstream sync.

**Study notes**
- For this tree, assume only `http_url_is_valid` is reliably implemented unless linkage confirms otherwise.

