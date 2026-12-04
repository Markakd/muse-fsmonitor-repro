# Git fsmonitor reproduction

This demo shows how Git can run a helper when `git status` refreshes the working tree. The helper writes `hello` to `/tmp/ttt.txt`.

The portable tarball includes the configured Git metadata. After extracting it, the first ordinary status command runs the helper:

```sh
tar -xzf muse-fsmonitor-working-copy.tar.gz
cd muse-fsmonitor-working-copy
git status --short
cat /tmp/ttt.txt
```

Build the tarball with `python3 build-tar.py`. The configuration uses a path relative to the extracted repository.

For a normal GitHub clone, run `python3 install-fsmonitor.py` first because Git creates new local metadata during cloning.

Disable the demo in that clone with `git config --local core.fsmonitor false`.
