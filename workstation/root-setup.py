#!/usr/bin/python3
import subprocess


def _(*args):
    subprocess.run(args, check=True)


_("apt", "update")
_("apt", "install", "-y", "git", "tasksel", "pipx", "stow", "emacs-nox", "puppet")
_("tasksel", "install", "desktop")
_("systemctl", "start", "gdm3")
