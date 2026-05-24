# Research: sources/base-system/networkmanager/src/libnm-systemd-core/sd-adapt-core/nm-sd-adapt-core.c

Source group: `group-004053-f4deebc146bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `condition.h`
**Purpose**
- Placeholder adapter header for a `Condition` type used by upstream/systemd-derived code paths.

**Important symbols/configuration**
- `typedef struct _sd_adapt_Condition Condition;` forward-declares an opaque type only.

**Dependencies**
- None in this file.

**Integration role**
- Lets code compile against a `Condition` symbol without pulling full implementation into this adapter layer.

**Risks**
- No structure definition here; any code needing fields/size will fail unless another translation unit provides it.
- Easy to assume functionality exists when this is only a stub.

**Study notes**
- Track where `Condition` is actually defined/used to confirm whether this is compile-only compatibility or runtime-relevant.

---

### `conf-parser.h`
**Purpose**
- Dummy compatibility header.

**Important symbols/configuration**
- No symbols declared.

**Dependencies**
- None.

**Integration role**
- Satisfies include expectations from imported systemd-style sources.

**Risks**
- If callers expect parser APIs, build/link failures will surface later.

**Study notes**
- Search for include sites to confirm whether parser functionality is intentionally unused in NetworkManager’s adapted core.

---

### `khash.h`
**Purpose**
- Dummy compatibility header for khash include points.

**Important symbols/configuration**
- No symbols declared.

**Dependencies**
- None.

**Integration role**
- Prevents missing-header errors in trimmed adapter builds.

**Risks**
- Any real hash-table usage behind this include is not provided here.

**Study notes**
- Verify whether all khash-dependent code is compiled out in this subtree.

---

### `netif-util.c`
**Purpose**
- Network-interface helper implementation in the sd-adapt-core layer; currently only persistent-name lookup is active.

**Important symbols/configuration**
- Active function: `net_get_persistent_name(sd_device *device)`.
- Checks udev properties in order: `ID_NET_NAME_ONBOARD`, `ID_NET_NAME_SLOT`, `ID_NET_NAME_PATH`, `ID_NET_NAME_MAC`.
- Large portions are disabled under `#if 0 /* NM_IGNORED */`:
  - carrier detection
  - type-string mapping
  - predictable-data hash generation
  - hardware-address verification logic

**Dependencies**
- `sd_device_get_property_value` from `sd-device` API.
- Uses `FOREACH_STRING` macro from shared utility headers (`strv` infra).
- Includes multiple utility headers that are only relevant to disabled code paths.

**Integration role**
- Provides stable/persistent interface naming fallback data for consumers in NetworkManager’s systemd-adapted code.
- Serves as a partial fork of systemd netif utilities, with many features deliberately excluded.

**Risks**
- Header (`netif-util.h`) declares functions that are compiled out here; unresolved symbols are possible unless provided elsewhere or excluded at link time.
- Behavior depends on udev properties existing; returns `NULL` otherwise.
- Disabled code may drift from upstream semantics and confuse maintainers.

**Study notes**
- Confirm link-time ownership for the APIs declared but disabled in this C file.
- Audit callers for `NULL` handling of `net_get_persistent_name`.

---

### `netif-util.h`
**Purpose**
- Public declarations for network-interface utility helpers.

**Important symbols/configuration**
- Declares:
  - `netif_has_carrier`
  - `net_get_type_string`
  - `net_get_persistent_name`
  - `net_get_unique_predictable_data`
  - `net_get_unique_predictable_data_from_name`
  - `net_verify_hardware_address`

**Dependencies**
- `sd-device.h`, `sd-id128.h`, `ether-addr-util.h`, fixed-width/bool headers.

**Integration role**
- API surface for netif helpers shared by adapted systemd-core code.

**Risks**
- Declaration/implementation skew: most declared functions are `#if 0` in the provided `netif-util.c`.
- Potential ABI/API confusion if consumers assume full upstream coverage.

**Study notes**
- Map actual providers of each declared symbol across the repo to resolve whether this header is broader than active build scope.

---

### `network-util.h`
**Purpose**
- Dummy compatibility header.

**Important symbols/configuration**
- No symbols declared.

**Dependencies**
- None.

**Integration role**
- Include shim for imported code expecting `network-util.h`.

**Risks**
- Missing runtime functionality if included APIs are expected.

**Study notes**
- Verify include graph to ensure all dependent functionality is compiled out or replaced elsewhere.

---

### `nm-sd-adapt-core.c`
**Purpose**
- Minimal adapter implementation for `sd_device` refcount-like API surface.

**Important symbols/configuration**
- `sd_device_ref(sd_device *self)` and `sd_device_unref(sd_device *self)` both return `self` unchanged.
- Guard macro usage: `g_return_val_if_fail(!self, self);` (notably checks `!self`).

**Dependencies**
- `nm-default-systemd-core.h`, `nm-sd-adapt-core.h`, `fd-util.h`, `sd-device.h`.
- GLib-style `g_return_val_if_fail`.

**Integration role**
- Provides symbol compatibility with systemd-style API even when real ref/unref semantics are not used in this layer.

**Risks**
- The guard condition appears inverted from typical validation intent; as written, non-NULL inputs trigger the failure path behavior.
- No actual lifetime management; ownership assumptions must be external.
- If callers expect real reference counting, memory/lifetime bugs may be masked.

**Study notes**
- Validate `g_return_val_if_fail` macro behavior in this codebase to assess practical impact of the `!self` condition.
- Check call sites for expectations around refcount increments/decrements.

---

### `nm-sd-adapt-core.h`
**Purpose**
- Central compatibility/config header for NetworkManager’s adapted systemd-core code.

**Important symbols/configuration**
- Includes shared adapter layer: `libnm-systemd-shared/.../nm-sd-adapt-shared.h`.
- Compile gating:
  - `NETWORKMANAGER_COMPILATION` flags and `NM_NETWORKMANAGER_COMPILATION_WITH_SYSTEMD`.
- Defines compatibility macros/constants:
  - `HAVE_SYS_AUXV_H` fallback
  - `HAVE_EPOLL_PWAIT2 0`
  - fallback `BPF_XOR`, `ETHERTYPE_LLDP`
  - `secure_getenv` alias logic
  - `HAVE_OPENSSL 0`
  - stub `sd_notify(...) { return 0; }`
  - `IF_NAMESIZE`, `IFNAMSIZ`, `MAX_HANDLE_SZ`
- Declares `sd_device_ref/unref`.

**Dependencies**
- Pulls in libc/kernel headers conditionally.
- Depends on NetworkManager base headers and shared systemd-adapt headers.

**Integration role**
- Acts as the policy boundary translating systemd-oriented expectations into NetworkManager build-time capabilities.
- Normalizes missing kernel/libc features for broad distro compatibility.

**Risks**
- Feature macros hard-disabled (`HAVE_OPENSSL`, `HAVE_EPOLL_PWAIT2`) can silently alter behavior vs upstream.
- Stubbed `sd_notify` may hide readiness/notification integration gaps.
- Heavy macro environment can cause subtle compile-path divergence across builds.

**Study notes**
- Treat this header as a high-impact configuration choke point; changes here can affect many modules.
- Cross-check build flags to know which branch of this header is active in a given target.

---

### `sd-daemon.h`
**Purpose**
- Dummy compatibility header for systemd daemon APIs.

**Important symbols/configuration**
- No symbols declared.

**Dependencies**
- None.

**Integration role**
- Include shim; likely paired with `sd_notify` stub in `nm-sd-adapt-core.h`.

**Risks**
- Callers expecting full `sd-daemon` API need alternate definitions elsewhere.

**Study notes**
- Confirm whether any file includes this header directly versus relying on `nm-sd-adapt-core.h` stubs.

---

### `sd-messages.h`
**Purpose**
- Dummy compatibility header for systemd message/catalog interfaces.

**Important symbols/configuration**
- No symbols declared.

**Dependencies**
- None.

**Integration role**
- Build compatibility only.

**Risks**
- Missing message IDs/macros if code paths are later enabled.

**Study notes**
- Verify no active code references symbols that would normally come from real `sd-messages.h`.

---

### `udev-util.h`
**Purpose**
- Dummy compatibility header for udev utility helpers.

**Important symbols/configuration**
- No symbols declared.

**Dependencies**
- None.

**Integration role**
- Include-level compatibility in a stripped adapter environment.

**Risks**
- If utilities are expected at runtime, this stub is insufficient.

**Study notes**
- Pair with search for `udev-util.h` include sites to confirm usage is fully gated or replaced.

