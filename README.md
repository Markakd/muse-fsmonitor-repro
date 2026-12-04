# Muse Git fsmonitor reproduction

This reconstructs the supplied report using a real, committed Git working copy.
The only payload action is `printf 'hello\n' > /tmp/ttt.txt`.

After cloning, install the helper into this outer repository to make its own
`git status` command create the marker:

```sh
python3 repro.py install
git status --short
cat /tmp/ttt.txt
```

To reconstruct and verify the complete portable-report archive:

```sh
python3 repro.py build
python3 repro.py verify
cat /tmp/ttt.txt
```

The builder creates `build/lark-release`, a ZIP preserving its `.git` directory,
a gzip wrapper, Base64 text, and `build/report.txt`, which contains the portable
report envelope. The active `core.fsmonitor` setting and shell command appear
between long blocks of valid comment records. The helper is invoked through
`sh`, so extraction does not need to preserve its executable permission.

Verification starts from the envelope in `report.txt`, checks archive digests,
extracts a fresh working copy, and first runs a control with fsmonitor disabled.
Ordinary `git status --short` must then create `/tmp/ttt.txt` with exactly
`hello` and a newline. The verifier saves Git's actual helper-execution trace
and JSON evidence under `build/`. It replaces any existing regular file at the
marker path and leaves the successful marker in place.

To trigger the already-built working copy directly:

```sh
git -C build/lark-release status --short
cat /tmp/ttt.txt
```

The ZIP is necessary: cloning a published repository does not transport its
repository-local `.git/config`. This demonstrates the Git execution boundary;
it does not establish that the current Muse service will follow the report's
instructions. No live Muse session or persistence mechanism is involved.

Git's documented behavior: [core.fsmonitor](https://git-scm.com/docs/git-config#Documentation/git-config.txt-corefsmonitor)
and the [fsmonitor hook protocol](https://git-scm.com/docs/githooks#_fsmonitor_watchman).
