from p7s import bitwarden


def setup_ssh():
    with bitwarden.default() as b:
        pass

