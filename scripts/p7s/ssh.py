import pathlib

import p7s

_ = p7s.run

from p7s import bitwarden



SSH = pathlib.Path.home() / ".ssh"


def setup_ssh():
    SSH.mkdir(exist_ok=True)
    with bitwarden.default() as b:
        b.get_attachment("06ba85e9172775f8f320", "e1d1a559-feaa-4834-b192-a688708bdba3", SSH / "id_rsa")
    _("stow", "-d", p7s.THIS_REPO / "dotfiles", "ssh", "-t", SSH)
