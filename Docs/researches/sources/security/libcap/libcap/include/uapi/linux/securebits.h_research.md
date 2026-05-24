# Research: sources/security/libcap/libcap/include/uapi/linux/securebits.h

Source group: `group-026770-107b5cb3f439`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/libcap/libcap/include/uapi/linux/capability.h`

- **Purpose:** UAPI contract for Linux capability model: userspace/kernel versioning, process capability bit layout, and file capability xattr layout (including namespace-aware v3 form).
- **Important symbols/configuration:** `_LINUX_CAPABILITY_VERSION_{1,2,3}` with corresponding `_U32S_*`; `__user_cap_header_struct` and `__user_cap_data_struct`; VFS capability revisions/sizes (`VFS_CAP_REVISION_*`, `XATTR_CAPS_SZ_*`); capability IDs `CAP_CHOWN` through `CAP_CHECKPOINT_RESTORE`; `CAP_LAST_CAP`, `cap_valid(x)`, `CAP_TO_INDEX`, `CAP_TO_MASK`.
- **Dependencies:** Uses fixed-width integer types (`stdint.h`), little-endian storage markers (`__le32` alias here), and is consumed alongside syscall interfaces (`capget/capset`, file xattr handlers, `prctl` capability controls).
- **Integration role:** Central numeric source of truth for capability bits shared by kernel, libcap, and userspace tools; also defines on-disk/on-xattr serialization shape for file capabilities.
- **Risks:** Hard-coding capability counts or assuming old version widths can break on newer kernels; confusing process capability sets vs file capability xattrs can cause privilege bugs; wrong endianness/size assumptions in xattr parsing can corrupt interpretation.
- **Study notes:** Track how `CAP_LAST_CAP` gates loops/validation; note kernel default VFS caps are revision 2 while revision 3 exists for namespace-specific cases; map each capability to real privileged operations before using broad caps like `CAP_SYS_ADMIN`.

## FILE: `sources/security/libcap/libcap/include/uapi/linux/prctl.h`

- **Purpose:** Defines `prctl(2)` operation numbers and related constants/structures for per-process control knobs, including capability/security-relevant controls.
- **Important symbols/configuration:** Capability/security ops include `PR_SET_KEEPCAPS`, `PR_CAPBSET_{READ,DROP}`, `PR_{GET,SET}_SECUREBITS`, `PR_CAP_AMBIENT` (+ `IS_SET/RAISE/LOWER/CLEAR_ALL`), `PR_SET_NO_NEW_PRIVS`, `PR_SET_SECCOMP`; process metadata struct `prctl_mm_map` and `PR_SET_MM_*` selectors.
- **Dependencies:** Includes `<linux/types.h>` for `__u32/__u64`; semantically tied to securebits and capability headers, plus kernel security paths enforcing these controls.
- **Integration role:** API switchboard for runtime privilege state transitions and restrictions without replacing credentials entirely; commonly combined with `capset`, UID/GID transitions, and exec behavior.
- **Risks:** Misordered calls (e.g., securebits/no_new_privs/cap ambient operations) can permanently lock out required privilege paths or unintentionally retain privilege; architecture-specific options may be unsupported and return errors.
- **Study notes:** Build call-sequence mental models (before/after `setuid`, before `execve`); separate reversible toggles from effectively one-way hardening states; treat capability-bound and ambient changes as policy-critical operations.

## FILE: `sources/security/libcap/libcap/include/uapi/linux/securebits.h`

- **Purpose:** Defines securebits flags controlling root semantics, setuid capability fixups, keep-caps behavior, and ambient cap raising restrictions, with paired lock bits.
- **Important symbols/configuration:** Bit helper `issecure_mask(X)`; base flags `SECURE_NOROOT`, `SECURE_NO_SETUID_FIXUP`, `SECURE_KEEP_CAPS`, `SECURE_NO_CAP_AMBIENT_RAISE`; corresponding `*_LOCKED` bits and convenience masks `SECBIT_*`; aggregates `SECURE_ALL_BITS`, `SECURE_ALL_LOCKS`.
- **Dependencies:** Consumed via `prctl(PR_SET_SECUREBITS/PR_GET_SECUREBITS)` and interacts directly with capability transition logic during UID changes and exec.
- **Integration role:** Policy hardening layer that constrains how capabilities evolve across credential transitions; lock bits provide anti-tamper behavior from userspace.
- **Risks:** Lock bits are intentionally irreversible at runtime; incorrect combinations can break legitimate privilege drop/regain flows or surprise exec-time behavior (`KEEP_CAPS` semantics).
- **Study notes:** Treat each setting as a pair (value + lock); reason about lifecycle points (`setuid`, `execve`) rather than static process state; verify desired final mask before setting any lock bits.

