import pathlib

import p7s

_ = p7s.run

from p7s import bitwarden

REPO = pathlib.Path.home() / "git" / "pdp7"


def setup_infra():
    if not REPO.exists():
        _("git", "clone", "gitolite3@git.pdp7.net:pdp7.git", "--recurse-submodules", cwd=REPO.parent)
    with bitwarden.default() as b:
        vault_password = b.get_item("63042c55-86f0-49a1-b924-d536c63364a8")["login"]["password"]
    (REPO / "sys2" / "vault_password").write_text(vault_password)
