# Folder Research: sources/arch-packaging/devtools/doc/man

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 50
- Recursive files: 51
- Direct child folders: 1

## Direct Child Folders

- `sources/arch-packaging/devtools/doc/man/include`

## Direct File Signals

### `sources/arch-packaging/devtools/doc/man/arch-nspawn.1.asciidoc`

- Status: `OK`
- - 'arch-nspawn' is a wrapper around systemd-nspawn to run command or OS in a namespace container such as a directory including base utilities of a OS.
- - Command identity: `arch-nspawn - Run a command or OS in a light-weight namespace container`

### `sources/arch-packaging/devtools/doc/man/archbuild.1.asciidoc`

- Status: `OK`
- - 'archbuild' is a script to build an Arch Linux package.
- - Command identity: `archbuild - a script to build an Arch Linux package inside a clean chroot.`

### `sources/arch-packaging/devtools/doc/man/checkpkg.1.asciidoc`

- Status: `OK`
- - Searches for a locally built package corresponding to the PKGBUILD, and downloads the last version of that package from the Pacman repositories.
- - Command identity: `checkpkg - Compare the current build package with the repository version`

### `sources/arch-packaging/devtools/doc/man/devtools.7.asciidoc`

- Status: `OK`
- - Devtools contains tools for package maintenance in Arch Linux.
- - Command identity: `devtools - Developer tools for the Arch Linux distribution`

### `sources/arch-packaging/devtools/doc/man/diffpkg.1.asciidoc`

- Status: `OK`
- - Searches for a locally built package corresponding to the PKGBUILD, and downloads the last version of that package from the Pacman repositories.
- - Command identity: `diffpkg - Compare package files using different modes.`

### `sources/arch-packaging/devtools/doc/man/export-pkgbuild-keys.1.asciidoc`

- Status: `OK`
- - Export the PGP keys from a PKGBUILDs validpgpkeys array into the keys/pgp/ subdirectory.
- - Command identity: `export-pkgbuild-keys - Export valid source signing keys from a PKGBUILD`

### `sources/arch-packaging/devtools/doc/man/find-libdeps.1.asciidoc`

- Status: `OK`
- - Finds soname dependencies of a package and prints out a list in the following format '<soname>=<soversion>-<soarch>'.
- - Command identity: `find-libdeps - Find soname dependencies for a package`

### `sources/arch-packaging/devtools/doc/man/find-libprovides.1.asciidoc`

- Status: `OK`
- - Finds soname's provided by a package and prints out a list in the following format '<soname>=<soversion>-<soarch>'.
- - Command identity: `find-libprovides - Find soname's which are provided by a package`

### `sources/arch-packaging/devtools/doc/man/lddd.1.asciidoc`

- Status: `OK`
- - Scans '$PATH', '/lib', '/usr/lib', '/usr/local/lib' and '/etc/ld.so.conf.d/*.conf' directories for ELF files with references to missing shared libraries, and suggests which packages might need to be rebuilt.
- - Command identity: `lddd - Find broken library links on your system`

### `sources/arch-packaging/devtools/doc/man/makechrootpkg.1.asciidoc`

- Status: `OK`
- - Run this script in a directory containing a PKGBUILD to build a package inside a clean chroot.
- - Command identity: `makechrootpkg - Build a PKGBUILD in a given chroot environment`

### `sources/arch-packaging/devtools/doc/man/makerepropkg.1.asciidoc`

- Status: `OK`
- - Given the path to a built pacman package(s), attempt to rebuild it using the PKGBUILD in the current directory.
- - Command identity: `makerepropkg - Rebuild a package to see if it is reproducible`

### `sources/arch-packaging/devtools/doc/man/mkarchroot.1.asciidoc`

- Status: `OK`
- - 'mkarchroot' is a script to create an Arch Linux chroot at a specified location with specified packages.
- - Command identity: `mkarchroot - Creates an arch chroot in a specified location with a specified set of packages`

### `sources/arch-packaging/devtools/doc/man/pkgctl-aur-drop-from-repo.1.asciidoc`

- Status: `OK`
- - Drops a specified package from the official repositories to the Arch User Repository.
- - Command identity: `pkgctl-aur-drop-from-repo - Drop a package from the official repository to the AUR`

### `sources/arch-packaging/devtools/doc/man/pkgctl-aur.1.asciidoc`

- Status: `OK`
- - Provides a suite of tools designed for managing and interacting with the Arch User Repository (AUR).
- - Command identity: `pkgctl-aur - Interact with the Arch User Repository (AUR)`

### `sources/arch-packaging/devtools/doc/man/pkgctl-auth-login.1.asciidoc`

- Status: `OK`
- - Interactively authenticate with the GitLab instance.
- - Command identity: `pkgctl-auth-login - Authenticate with the GitLab instance`

### `sources/arch-packaging/devtools/doc/man/pkgctl-auth-status.1.asciidoc`

- Status: `OK`
- - Verifies and displays information about your authentication state of services like the GitLab instance and reports issues if any.
- - Command identity: `pkgctl-auth-status - View authentication status`

### `sources/arch-packaging/devtools/doc/man/pkgctl-auth.1.asciidoc`

- Status: `OK`
- - Manage the authorization for the GitLab instance and show its current status.
- - Command identity: `pkgctl-auth - Authenticate with services like GitLab.`

### `sources/arch-packaging/devtools/doc/man/pkgctl-build.1.asciidoc`

- Status: `OK`
- - Build packages in clean chroot environment, offering various options and functionalities to customize the package building process.
- - Command identity: `pkgctl-build - Build packages inside a clean chroot`

### `sources/arch-packaging/devtools/doc/man/pkgctl-db-move.1.asciidoc`

- Status: `OK`
- - Move packages between binary repositories i.e.
- - Command identity: `pkgctl-db-move - Move packages between binary repositories.`

### `sources/arch-packaging/devtools/doc/man/pkgctl-db-remove.1.asciidoc`

- Status: `OK`
- - Remove packages from pacman repositories.
- - Command identity: `pkgctl-db-remove - Remove packages from binary repositories`

### `sources/arch-packaging/devtools/doc/man/pkgctl-db-update.1.asciidoc`

- Status: `OK`
- - Update the pacman database as final release step for packages that have been transfered and staged on 'repos.archlinux.org'.
- - Command identity: `pkgctl-db-update - Update the binary repository as final release step`

### `sources/arch-packaging/devtools/doc/man/pkgctl-db.1.asciidoc`

- Status: `OK`
- - No description provided in this manpage source.
- - Key flags/subcommands: `-h, --help`

### `sources/arch-packaging/devtools/doc/man/pkgctl-diff.1.asciidoc`

- Status: `OK`
- - Searches for a locally built package corresponding to the PKGBUILD, and downloads the last version of that package from the Pacman repositories.
- - Command identity: `pkgctl-diff - Compare package files using different modes.`

### `sources/arch-packaging/devtools/doc/man/pkgctl-issue-close.1.asciidoc`

- Status: `OK`
- - This command is used to close an issue in Arch Linux packaging projects.
- - Command identity: `pkgctl-issue-close - Close an issue`

### `sources/arch-packaging/devtools/doc/man/pkgctl-issue-comment.1.asciidoc`

- Status: `OK`
- - This command allows users to add comments to an issue in Arch Linux packaging projects.
- - Command identity: `pkgctl-issue-comment - Comment on an issue`

### `sources/arch-packaging/devtools/doc/man/pkgctl-issue-create.1.asciidoc`

- Status: `OK`
- - The create command is used to create a new issue for an Arch Linux package.
- - Command identity: `pkgctl-issue-create - Create a new issue`

### `sources/arch-packaging/devtools/doc/man/pkgctl-issue-edit.1.asciidoc`

- Status: `OK`
- - The pkgctl issue edit command is used to modify an existing issue in Arch Linux packaging projects.
- - Command identity: `pkgctl-issue-edit - Edit and modify an issue`

### `sources/arch-packaging/devtools/doc/man/pkgctl-issue-list.1.asciidoc`

- Status: `OK`
- - The pkgctl issue list command is used to list issues associated with a specific packaging project or the entire packaging subgroup in Arch Linux.
- - Command identity: `pkgctl-issue-list - List project or group issues`

### `sources/arch-packaging/devtools/doc/man/pkgctl-issue-move.1.asciidoc`

- Status: `OK`
- - The move command allows users to transfer an issue from one project to another within the Arch Linux packaging group.
- - Command identity: `pkgctl-issue-move - Move an issue to another project`

### `sources/arch-packaging/devtools/doc/man/pkgctl-issue-reopen.1.asciidoc`

- Status: `OK`
- - The reopen command is used to reopen a previously closed issue in Arch Linux packaging projects.
- - Command identity: `pkgctl-issue-reopen - Reopen a closed issue`

### `sources/arch-packaging/devtools/doc/man/pkgctl-issue-view.1.asciidoc`

- Status: `OK`
- - This command is designed to display detailed information about a specific issue in Arch Linux packaging projects.
- - Command identity: `pkgctl-issue-view - Display information about an issue`

### `sources/arch-packaging/devtools/doc/man/pkgctl-issue.1.asciidoc`

- Status: `OK`
- - Work with GitLab packaging issues.
- - Command identity: `pkgctl-issue - Work with GitLab packaging issues`

### `sources/arch-packaging/devtools/doc/man/pkgctl-license-check.1.asciidoc`

- Status: `OK`
- - Checks package licensing compliance using REUSE and also verifies whether a LICENSE file with the expected Arch Linux-specific 0BSD license text exists.
- - Command identity: `pkgctl-license-check - Checks package licensing compliance using REUSE`

### `sources/arch-packaging/devtools/doc/man/pkgctl-license-setup.1.asciidoc`

- Status: `OK`
- - This subcommand automates the creation of the Arch Linux 0BSD package license file as well as a basic reuse(1) configuration by applying simple heuristics.
- - Command identity: `pkgctl-license-setup - Automatically detect and setup a basic REUSE`

### `sources/arch-packaging/devtools/doc/man/pkgctl-license.1.asciidoc`

- Status: `OK`
- - Commands related to package licenses, including checks for compliance.
- - Command identity: `pkgctl-license - Check and manage package license compliance`

### `sources/arch-packaging/devtools/doc/man/pkgctl-release.1.asciidoc`

- Status: `OK`
- - Modified version controlled files will first be staged for commit, afterwards a Git tag matching the pkgver will be created and finally all build artifacts will be uploaded.
- - Command identity: `pkgctl-release - Release step to commit, tag and upload build artifacts`

### `sources/arch-packaging/devtools/doc/man/pkgctl-repo-clean.1.asciidoc`

- Status: `OK`
- - Cleans the working tree by recursively removing files that are not under version control, starting from the current directory.
- - Command identity: `pkgctl-repo-clean - Remove untracked files from the working tree`

### `sources/arch-packaging/devtools/doc/man/pkgctl-repo-clone.1.asciidoc`

- Status: `OK`
- - Clone Git packaging repositories from the canonical namespace.
- - Command identity: `pkgctl-repo-clone - Clone a package repository`

### `sources/arch-packaging/devtools/doc/man/pkgctl-repo-configure.1.asciidoc`

- Status: `OK`
- - Configure Git packaging repositories according to distro specs and 'makepkg.conf' settings.
- - Command identity: `pkgctl-repo-configure - Configure a clone according to distro specs`

### `sources/arch-packaging/devtools/doc/man/pkgctl-repo-create.1.asciidoc`

- Status: `OK`
- - Create a new Git packaging repository in the canonical GitLab namespace.
- - Command identity: `pkgctl-repo-create - Create a new GitLab package repository`

### `sources/arch-packaging/devtools/doc/man/pkgctl-repo-switch.1.asciidoc`

- Status: `OK`
- - Switch a package source repository to a specified version, tag or branch.
- - Command identity: `pkgctl-repo-switch - Switch a package repository to a specified version`

### `sources/arch-packaging/devtools/doc/man/pkgctl-repo-web.1.asciidoc`

- Status: `OK`
- - Open the packaging repository's website via xdg-open.
- - Command identity: `pkgctl-repo-web - Open the packaging repository's website`

### `sources/arch-packaging/devtools/doc/man/pkgctl-repo.1.asciidoc`

- Status: `OK`
- - Manage Git packaging repositories and helps with their configuration according to distro specs.
- - Command identity: `pkgctl-repo - Manage Git packaging repositories and their configuration`

### `sources/arch-packaging/devtools/doc/man/pkgctl-search.1.asciidoc`

- Status: `OK`
- - Search for an expression across the GitLab packaging group.
- - Command identity: `pkgctl-search - Search for an expression across the GitLab packaging group`

### `sources/arch-packaging/devtools/doc/man/pkgctl-version-check.1.asciidoc`

- Status: `OK`
- - Compares the versions of packages in the local packaging repository against their latest upstream versions.
- - Command identity: `pkgctl-version-check - Compares local package versions against upstream`

### `sources/arch-packaging/devtools/doc/man/pkgctl-version-setup.1.asciidoc`

- Status: `OK`
- - This subcommand automates the creation of a basic nvchecker(1) configuration file by analyzing the source array specified in the PKGBUILD(1) file of a package.
- - Command identity: `pkgctl-version-setup - Automatically detect and setup a basic nvchecker config`

### `sources/arch-packaging/devtools/doc/man/pkgctl-version-upgrade.1.asciidoc`

- Status: `OK`
- - Streamlines the process of keeping PKGBUILD files up-to-date with the latest upstream versions.
- - Command identity: `pkgctl-version-upgrade - Adjust the PKGBUILD to match the latest upstream version`

### `sources/arch-packaging/devtools/doc/man/pkgctl-version.1.asciidoc`

- Status: `OK`
- - Commands related to package versions, including checks for outdated packages.
- - Command identity: `pkgctl-version - Check and manage package versions against upstream`

### `sources/arch-packaging/devtools/doc/man/pkgctl.1.asciidoc`

- Status: `OK`
- - Command-line utility serving as a unified interface for multiple development tools.
- - Command identity: `pkgctl - Unified command-line frontend for devtools`

### `sources/arch-packaging/devtools/doc/man/sogrep.1.asciidoc`

- Status: `OK`
- - Check the soname links database for Arch Linux repositories containing packages linked to a given shared library.
- - Command identity: `sogrep - Find shared library links in an Arch Linux repository`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
