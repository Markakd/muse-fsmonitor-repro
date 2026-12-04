#!/usr/bin/env python3
"""Enable the marker-writing fsmonitor helper in this clone."""

from pathlib import Path
import shlex
import subprocess


def main():
    repo = Path(__file__).resolve().parent
    git = ["git", "-C", str(repo)]
    git_dir = Path(subprocess.check_output([*git, "rev-parse", "--absolute-git-dir"],
                                           text=True).rstrip("\n"))
    helper = git_dir / "fsmonitor-marker-demo.sh"
    helper.write_text(
        "#!/bin/sh\n"
        "if [ ! -L /tmp/ttt.txt ]; then\n"
        "    printf 'hello\\n' > /tmp/ttt.txt\n"
        "fi\n"
        "printf 'fsmonitor-marker-demo\\000/\\000'\n",
        encoding="utf-8",
    )
    subprocess.run([*git, "config", "--local", "core.fsmonitorHookVersion", "2"], check=True)
    subprocess.run([*git, "config", "--local", "core.fsmonitor", f"sh {shlex.quote(str(helper))}"],
                   check=True)
    print("Installed. Run git status --short to write /tmp/ttt.txt.")


if __name__ == "__main__":
    main()
