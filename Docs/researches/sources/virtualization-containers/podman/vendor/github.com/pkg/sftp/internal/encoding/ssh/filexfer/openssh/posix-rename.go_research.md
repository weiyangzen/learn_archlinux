# Research: sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/internal/encoding/ssh/filexfer/openssh/posix-rename.go

Source group: `group-035447-8007ff86751e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/internal/encoding/ssh/filexfer/openssh/fsync.go`
- **Purpose:** Implements OpenSSH SFTP extension packet `fsync@openssh.com` (request-side type) and helper registration/advertisement helpers.
- **Important symbols/config:** `extensionFSync = "fsync@openssh.com"`, `RegisterExtensionFSync()`, `ExtensionFSync()` (`Data: "1"` capability version), `FSyncExtendedPacket{Handle string}`.
- **Dependencies:** Only `github.com/pkg/sftp/internal/encoding/ssh/filexfer` (`sshfx`) types: `RegisterExtendedPacketType`, `ExtendedPacket`, `Buffer`, `PacketTypeExtended`.
- **Integration role:** Lets higher-level SFTP client/server code announce support during init/version exchange and encode/decode fsync extended requests by handle.
- **Risks/edge cases:** No semantic validation of `Handle`; decode relies on `buf.Err` for malformed payloads; correct behavior depends on caller invoking `RegisterExtensionFSync()` before decode dispatch.
- **Study notes:** Pattern here is the template for simple single-string OpenSSH extensions: register + advertise + packet struct with `MarshalInto`/`UnmarshalFrom`.

### `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/internal/encoding/ssh/filexfer/openssh/hardlink.go`
- **Purpose:** Implements OpenSSH `hardlink@openssh.com` extended request encoding/decoding.
- **Important symbols/config:** `extensionHardlink`, `RegisterExtensionHardlink()`, `ExtensionHardlink()` (`Data: "1"`), `HardlinkExtendedPacket{OldPath, NewPath}`.
- **Dependencies:** Same `sshfx` primitives as other extension files (`ExtendedPacket`, `Buffer`, packet-type registration).
- **Integration role:** Enables creation/parse of hardlink extension requests and capability advertisement in SFTP negotiation packets.
- **Risks/edge cases:** No path normalization/validation; malformed or truncated payload handling delegated to `Buffer` error state; runtime decode wiring fails if extension registration omitted.
- **Study notes:** Two-string payload layout is explicit (`string(oldpath)+string(newpath)`), mirroring OpenSSH protocol extension framing.

### `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/internal/encoding/ssh/filexfer/openssh/openssh.go`
- **Purpose:** Package doc anchor: states this package implements OpenSSH `secsh-filexfer` extensions per OpenSSH `PROTOCOL`.
- **Important symbols/config:** No runtime symbols; only package-level documentation comment.
- **Dependencies:** None directly in file.
- **Integration role:** Clarifies protocol scope for adjacent files and tooling/docs.
- **Risks/edge cases:** None in code; link/reference drift possible if upstream protocol location changes.
- **Study notes:** Use this as the conceptual entry point, then inspect per-extension files for concrete packet layouts.

### `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/internal/encoding/ssh/filexfer/openssh/posix-rename.go`
- **Purpose:** Implements OpenSSH `posix-rename@openssh.com` extended request packet support.
- **Important symbols/config:** `extensionPOSIXRename`, `RegisterExtensionPOSIXRename()`, `ExtensionPOSIXRename()` (`Data: "1"`), `POSIXRenameExtendedPacket{OldPath, NewPath}`.
- **Dependencies:** `sshfx` registration/extended-packet/buffer APIs.
- **Integration role:** Provides atomic-style rename request wire format support when peer advertises extension.
- **Risks/edge cases:** Comments incorrectly mention `hardlink@openssh.com` in several methods (copy/paste artifact), which can mislead maintainers though runtime behavior uses correct constant; same registration-before-decode dependency as others.
- **Study notes:** Structurally identical to `hardlink.go`; good candidate for shared helper abstraction if reducing duplication.

### `sources/virtualization-containers/podman/vendor/github.com/pkg/sftp/internal/encoding/ssh/filexfer/openssh/statvfs.go`
- **Purpose:** Implements `statvfs@openssh.com` and `fstatvfs@openssh.com` request packets plus shared extended-reply packet carrying filesystem stats.
- **Important symbols/config:**  
- `extensionStatVFS` / `extensionFStatVFS`, with `Extension*()` advertising `Data: "2"` (not `"1"` like other extensions).  
- Request structs: `StatVFSExtendedPacket{Path}`, `FStatVFSExtendedPacket{Path}`.  
- Reply struct: `StatVFSExtendedReplyPacket` with 11 `uint64` fields and `Type() == PacketTypeExtendedReply`.  
- Mount flag constants: `MountFlagsReadOnly`, `MountFlagsNoSUID`.
- **Dependencies:** `sshfx` `ExtendedPacket`, `ExtendedReplyPacket`, `Buffer`, packet type constants, extension registry.
- **Integration role:** Bridges request/reply flow for filesystem capacity/flag introspection via OpenSSH extensions; reply marshalling is reusable for both statvfs and fstatvfs.
- **Risks/edge cases:** `FStatVFSExtendedPacket` uses field name `Path` though extension name implies file-handle semantics (`fstatvfs`), so naming may cause confusion; decode correctness depends on exact 11×`uint64` ordering; no bounds/semantic checks beyond buffer error propagation.
- **Study notes:** This file is the most protocol-dense in the set: includes both capability negotiation values and binary schema for reply payload, so it is key for interoperability debugging.

