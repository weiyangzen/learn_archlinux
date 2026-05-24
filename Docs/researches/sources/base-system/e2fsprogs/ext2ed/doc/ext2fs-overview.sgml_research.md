# Research: sources/base-system/e2fsprogs/ext2ed/doc/ext2fs-overview.sgml

Source group: `group-001514-a9c82b3e45ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/ext2ed/doc/ext2ed-design.sgml`

- **Purpose**: Internal architecture narrative for EXT2ED (1995), aimed at contributors modifying source code rather than end users.
- **Important symbols/configuration**: Defines core control/data abstractions like `struct_descriptor`, `struct_commands`, callback type `PF`, `dispatch()` precedence (type-specific → ext2-general → general), `struct_file_system_info`, `struct_type_data`, `struct_pad_info`, and command registration (`add_user_command`, `set_struct_descriptors`).
- **Dependencies**: Linux ext2 headers (`/usr/include/linux/ext2_fs.h`), ncurses, GNU readline, stdio/file I/O (`fread`/`fwrite`/`fseek`), `/etc/mtab`, and EXT2ED config-driven behavior.
- **Integration role**: Serves as the architecture map connecting modules (`main.c`, `init.c`, `disk.c`, `win.c`, `*_com.c`) and explaining how object-specific commands implement filesystem-aware navigation/editing.
- **Risks/limits**: Heavy global state and command-overriding can hide control flow; safety depends on disciplined write gating; known 2GB limit from `long` + `fseek`; parser flattening of C structs is intentionally simplistic and lossy.
- **Study notes**: Use this as the primary source for EXT2ED’s dispatch model and module boundaries; pair with user guide for command semantics and ext2 overview for on-disk concepts.

## FILE: `sources/base-system/e2fsprogs/ext2ed/doc/ext2fs-overview.sgml`

- **Purpose**: Conceptual primer on ext2 on-disk structures as understood during EXT2ED development (Linux 1.2/1.3 era).
- **Important symbols/configuration**: Documents key kernel structs and fields: `ext2_super_block` (`s_magic`, sizing, mount/check/error policy fields), `ext2_group_desc`, `ext2_inode` (`i_mode`, `i_block[]`, flags, timestamps, links), and `ext2_dir_entry` (`inode`, `rec_len`, `name_len`, `name`).
- **Dependencies**: Grounded in then-current kernel sources (`ext2_fs.h`, `fs/ext2`), plus ext2 slides/utilities; references VFS only at high level.
- **Integration role**: Provides the filesystem domain model that EXT2ED objects/commands mirror (superblock/group/inode/bitmap/file/dir traversal).
- **Risks/limits**: Historical and partly tentative (“I think” statements); version-specific assumptions (ext2 0.5x, Linux 1.2/1.3) may not match later ext2/ext3/ext4 behavior.
- **Study notes**: Good mental model for classic ext2 layout and traversal; treat uncertain or version-sensitive claims as hypotheses to verify against authoritative kernel docs.

## FILE: `sources/base-system/e2fsprogs/ext2ed/doc/user-guide.sgml`

- **Purpose**: Operator manual for EXT2ED CLI usage, safety practices, and command reference by object/type.
- **Important symbols/configuration**: Describes three command layers (general, ext2-general, type-specific), critical commands (`setdevice`, `setoffset`, `settype`, `show`, `set`, `writedata`, `enablewrite`/`disablewrite`), and config options (`AllowMountedRead`, `AllowChanges`, `LogChanges`, `LogFile`, `ForceExt2`, `AlternateDescriptors`).
- **Dependencies**: Runtime UX depends on ncurses + readline; behavior is strongly config-file driven (`ext2ed.conf` required).
- **Integration role**: Defines expected user workflows that exercise the architecture in `ext2ed-design.sgml` (especially command dispatch and object transitions).
- **Risks/limits**: Explicitly warns against mounted-filesystem editing; writes are dangerous and staged; reliability caveats for direct low-level `setoffset`/`settype` in ext2 mode; states 2GB filesystem handling ceiling.
- **Study notes**: Best source for practical command semantics and safe operation sequence; use alongside design doc when tracing how a user command maps to internal callbacks and state transitions.

