# Lessons learned

Facts about this plugin that cost time to find and are not obvious from the code.

## Write-guard

- **Compare resolved paths with resolved paths.** On macOS `/tmp`, `/var/tmp` and
  `/var/folders` are symlinks into `/private`. A pattern or an allowed root that is not
  resolved never matches a resolved target, while the block message still lists that root
  as allowed. This happened twice: the scratch patterns (fixed in `8b94a30`) and the
  `writeGuardAllowlist` roots (issue #10).
- **Do not use GNU-only options.** `realpath -m` fails on a stock Mac, and the fallback
  let every `..` escape pass. Run guard tests with `PATH=/usr/bin:/bin` as well, because a
  developer machine often has the GNU tools installed.
- **Root escape tests outside the scratch folders.** pytest's `tmp_path` lies inside an
  allowed scratch folder, so an escape test there reaches another allowed folder and
  proves nothing. Use the `outside_root` fixture (`/var/tmp`), and check that the new
  test fails without the fix.

## Releases

- **Every stage that changes a file must be safe to run twice.** The damage comes from the
  retry after another stage failed. `git-cliff --prepend` always inserts, so a retry once
  shipped a duplicate changelog section (fixed in `2099afa`). `-o CHANGELOG.md` has the
  opposite fault: it erased older sections (fixed in `5856fd7`).
- **A check that did not run must fail.** The CI and release gates read any exit code of 5
  or more as "only warnings", so a missing or killed validator passed (issue #12). The
  validator uses 1 to 4 only, and a warning never changes its exit code.
- **Check a release on the remote.** Each release needs two tags, `v<version>` and
  `web-scenario-tester--v<version>`. Claude Code resolves version ranges only through the
  second one. Check with `git ls-remote --tags origin`.
- **Keep home-folder paths out of committed files.** The validator reports an absolute
  path with a user name as a CRITICAL leak in any file, documentation included.
- **Changes reach `master` only through a pull request or `scripts/publish.py`.** In a
  fresh clone, run `uv run python scripts/publish.py --install-hook` first.
