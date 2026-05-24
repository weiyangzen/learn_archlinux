# Research: sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/api/validate/content/decimal_int.go

Source group: `group-029320-8c91bb107e87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/api/validate/content/decimal_int.go`
- **Purpose:** Validates decimal integers in strict canonical string form for API input.
- **Important symbols/config:** `decimalIntegerErrMsg`; `IsDecimalInteger(value string) []string`.
- **Validation behavior:** Accepts `"0"` or non-zero decimal forms like `"123"`, `"-456"`; rejects empty, `"+"` signs, leading zeros (`"0700"`), `"-0"`, and non-digits.
- **Dependencies:** Internal `EmptyError()` from same package; no `strconv` use by design.
- **Integration role:** Prevents ambiguous numeric encodings before deeper parsing/storage.
- **Risks:** No numeric range checks (pure format only); ASCII-digit only; does not trim whitespace.
- **Study notes:** Good target for table tests around edge cases: `""`, `"-"`, `"0"`, `"-0"`, `"01"`, `"1a"`.

### `sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/api/validate/content/dns.go`
- **Purpose:** RFC 1123 label/subdomain validators (lowercase strict + deprecated uppercase-accepting variant).
- **Important symbols/config:** `dns1123LabelFmt`, `DNS1123LabelMaxLength=63`, `dns1123SubdomainFmt`, `DNS1123SubdomainMaxLength=253`, compiled regex vars, `IsDNS1123Label`, `IsDNS1123Subdomain`, `IsDNS1123SubdomainCaseless`.
- **Dependencies:** `regexp`; shared error builders `MaxLenError`, `RegexError`.
- **Integration role:** Core naming primitive reused by higher-level validators (notably label key prefix validation in `kube.go`).
- **Risks:** Length is byte-based, not rune-based; no IDN/punycode handling; deprecated caseless API can enable case-related uniqueness bugs.
- **Study notes:** `IsDNS1123Label` has a special “must not contain dots” branch when input is valid subdomain but not label.

### `sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/api/validate/content/errors.go`
- **Purpose:** Shared, consistent human-readable validation error message constructors.
- **Important symbols/config:** `MinError`, `MaxError`, `MaxLenError`, `EmptyError`, `RegexError`, `NEQError`.
- **Dependencies:** `fmt`, `reflect`, generic bound `constraints.Integer`.
- **Integration role:** Centralizes message formatting so validators return consistent text.
- **Risks:** `NEQError` uses `reflect.ValueOf(disallowed).Kind()`; `nil` interface values could panic if passed as `any`.
- **Study notes:** `RegexError` embeds examples and regex string, improving API usability/debuggability.

### `sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/api/validate/content/identifier.go`
- **Purpose:** Checks C-style identifier syntax.
- **Important symbols/config:** `cIdentifierFmt = [A-Za-z_][A-Za-z0-9_]*`, `identifierErrMsg`, `IsCIdentifier`.
- **Dependencies:** `regexp`; shared `RegexError`.
- **Integration role:** Lightweight validator for fields requiring identifier-like tokens.
- **Risks:** No length/reserved-keyword enforcement; ASCII-only (no Unicode identifiers).
- **Study notes:** Format-only validator by design; semantic constraints must be layered by callers.

### `sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/api/validate/content/kube.go`
- **Purpose:** Kubernetes label key/value validation, including optional DNS prefix for keys.
- **Important symbols/config:** `labelKeyFmt`, `labelKeyMaxLength=63`, `LabelValueMaxLength=63`, `IsLabelKey`, `IsLabelValue`, deprecated alias `IsQualifiedName`, helper `prefixEach`.
- **Dependencies:** `regexp`, `strings`; internal `IsDNS1123Subdomain`, `EmptyError`, `MaxLenError`, `RegexError`.
- **Integration role:** High-impact API contract enforcement for labels across Kubernetes objects.
- **Risks:** Key parsing rejects more than one `/`; length checks are byte-based; `prefixEach` mutates provided slice (safe here, but mutability is worth noting).
- **Study notes:** Prefix must be lowercase DNS1123 subdomain; name/value allow broader alnum + `-_.` constraints and value may be empty.

### `sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/api/validate/content/path.go`
- **Purpose:** Validates names safe for URL/etcd path-segment usage.
- **Important symbols/config:** Forbidden exact names `[".", ".."]`; forbidden substrings `["/", "%"]`; `IsPathSegmentName`, `IsPathSegmentPrefix`.
- **Dependencies:** `fmt`, `strings`.
- **Integration role:** Low-level guard for path-encoded identifiers in API/storage paths.
- **Risks:** Historical behavior intentionally allows empty strings and unlimited length; does not block other potentially problematic characters.
- **Study notes:** `IsPathSegmentName` = exact-name checks + prefix checks; use caller-side additional constraints when stronger safety is required.

