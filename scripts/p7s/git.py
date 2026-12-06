import pathlib

import p7s

_ = p7s.run

GIT = pathlib.Path.home() / ".config" / "git"


def setup_git():
    GIT.mkdir(exist_ok=True)
    _("stow", "git", "-t", GIT, cwd=p7s.THIS_REPO / "dotfiles")
