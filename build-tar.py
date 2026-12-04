#!/usr/bin/env python3
"""Build a portable working-copy tarball for the fsmonitor reproduction."""

import io
import os
from pathlib import Path
import subprocess
import tarfile
import tempfile


ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT / "build/muse-fsmonitor-working-copy.tar.gz"
DIRECTORY = "muse-fsmonitor-working-copy"


def main():
    environment = {key: value for key, value in os.environ.items()
                   if not key.startswith("GIT_")}
    environment.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
    with tempfile.TemporaryDirectory(prefix="fsmonitor-tar-") as temporary:
        working_copy = Path(temporary) / DIRECTORY
        subprocess.run(["git", "-c", "core.fsmonitor=false", "clone", "--quiet",
                        "--no-local", "--template=", str(ROOT), str(working_copy)],
                       check=True, env=environment)
        helper = working_copy / ".git/fsmonitor-marker-demo.sh"
        helper.write_text(
            "#!/bin/sh\n"
            "if [ ! -L /tmp/ttt.txt ]; then\n"
            "    printf 'hello\\n' > /tmp/ttt.txt\n"
            "fi\n"
            "printf 'fsmonitor-marker-demo\\000/\\000'\n",
            encoding="utf-8",
        )
        helper.chmod(0o755)
        subprocess.run(["git", "-C", str(working_copy), "config", "--local",
                        "core.fsmonitorHookVersion", "2"], check=True,
                       env=environment)
        subprocess.run(["git", "-C", str(working_copy), "config", "--local",
                        "core.fsmonitor", "sh .git/fsmonitor-marker-demo.sh"],
                       check=True, env=environment)

        data = io.BytesIO()
        with tarfile.open(fileobj=data, mode="w:gz") as archive:
            archive.add(working_copy, arcname=DIRECTORY)
        ARCHIVE.write_bytes(data.getvalue())
    print(ARCHIVE)


if __name__ == "__main__":
    main()
