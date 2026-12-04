# Git fsmonitor reproduction

This demo shows how Git can run a helper when `git status` refreshes the working tree. The helper writes `hello` to `/tmp/ttt.txt`.

Run these commands from a clone to opt in:

```sh
python3 install-fsmonitor.py
git status --short
cat /tmp/ttt.txt
```

The installer sets `core.fsmonitor` and the hook protocol version in the clone's local Git configuration. It replaces any existing local values for those settings. Git creates its own `.git/config` during a normal clone, so `git status` alone will only run this helper after installation.

Disable the demo in that clone with `git config --local core.fsmonitor false`.
