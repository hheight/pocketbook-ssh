import subprocess
from pathlib import Path
from subprocess import TimeoutExpired

from commands import config
from utils import command, text


def check(keys_path: Path) -> None:
    """Check SSH connection with the device."""

    cfg_obj = config.get()
    print("Connecting to the device...")

    process = command.run(
        "ssh",
        "-T",
        "-i",
        f"{keys_path}/ecdsa",
        "-p",
        str(cfg_obj["port"]),
        f"reader@{cfg_obj['ip']}",
        "exit",
        stderr=subprocess.PIPE,
        text=True,
    )

    _, errs = process.communicate()
    if process.returncode != 0:
        raise Exception(f"{text.style(errs, 'red')}")

    text.print_success("Connection successful.")
