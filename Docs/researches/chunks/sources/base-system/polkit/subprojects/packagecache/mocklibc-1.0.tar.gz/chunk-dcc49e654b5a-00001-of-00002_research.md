## Chunk Notes — `chunk-dcc49e654b5a-00001-of-00002`

Source is a compressed archive payload: [mocklibc-1.0.tar.gz](/home/sansha/Github/learn_archlinux/sources/base-system/polkit/subprojects/packagecache/mocklibc-1.0.tar.gz).  
This chunk (bytes `0-262144`) is mostly gzip binary data, so direct symbol reading from raw bytes is not feasible; notes below come from archive metadata and extracted members.

- **Purpose**
  - Vendored `mocklibc` project (Autotools C library) that overrides libc NSS-style lookups for test determinism.
  - Focuses on user/group/netgroup behavior (`pwd.h`, `grp.h`, `netdb.h`) via file-backed mock data.

- **Important symbols/configuration**
  - Env vars: `MOCK_PASSWD`, `MOCK_GROUP`, `MOCK_NETGROUP`.
  - Wrapper script `bin/mocklibc` uses `LD_PRELOAD=libmocklibc.so` to inject overrides.
  - Key overridden funcs:
    - `pwd.c`: `setpwent`, `getpwent`, `endpwent`, `getpwnam`, `getpwuid`.
    - `grp.c`: `setgrent`, `getgrent`, `endgrent`, `getgrnam`, `getgrgid`, `getgrouplist`.
    - `netdb.c`: `setnetgrent`, `getnetgrent`, `endnetgrent`, `innetgr`.
  - Netgroup parser/iterator in `netgroup.c/.h` with `NETGROUP_MAX_DEPTH` recursion stack.

- **Dependencies/build**
  - Autotools/libtool project (`configure.ac`, `Makefile.am`), builds `libmocklibc.la`.
  - Uses libc/NSS helpers (`fgetpwent`, `fgetgrent`, `getline`, `regex.h`, etc.).
  - Test script depends on external commands `id` and `innetgr`.

- **Integration role in this repo**
  - Located under `polkit/subprojects/packagecache`, so it is likely a cached upstream test dependency used by polkit-related test/build workflows needing predictable NSS/netgroup data.
  - `example/{passwd,group,netgroup}` provides fixture data consumed by tests.

- **Risks / caveats**
  - Old snapshot (gzip mtime 2011; library version 1.0), so maintenance/security posture is dated.
  - Global static state (`FILE *global_stream`, global netgroup cache/iter) is not thread-safe.
  - No reentrant `*_r` APIs implemented; README explicitly notes this.
  - Potential iterator bounds bug: `netgroup_iter_next()` checks `depth > NETGROUP_MAX_DEPTH` after increment, but stack size suggests `>=` is safer (possible OOB access at depth 32).
  - README TODO flags substantial memory leakage concerns in netgroup path.

- **Study notes**
  - For behavior tracing, start with `bin/mocklibc` -> overridden NSS functions in `src/*.c`.
  - Netgroup semantics are custom: parser uses regex for `(host,user,domain)` and supports child-group expansion with bounded recursion.
