#!/usr/bin/python3
import pathlib
import subprocess


def _(*args):
    subprocess.run(args, check=True)

HOME = pathlib.Path.home()
BIN = HOME / ".local" / "bin"
GIT = HOME / "git"
ALEXPDP7_REPO = GIT / "alexpdp7"

if not ALEXPDP7_REPO.exists():
    _("git", "clone", "https://github.com/alexpdp7/alexpdp7.git", ALEXPDP7_REPO)

_("pipx", "install", "-e", ALEXPDP7_REPO / "scripts", "--force")
_(BIN / "setup-ubpkg")
# Latest Bitwarden CLI not compatible with EPEL Vaultwarden https://github.com/dani-garcia/vaultwarden/issues/7820
_(BIN / "install-bitwarden-cli", "2026.8.0")
_(BIN / "setup-ssh")
_(BIN / "setup-git")
_(BIN / "setup-bash")
_(BIN / "setup-emacs")
_(BIN / "setup-infra")
