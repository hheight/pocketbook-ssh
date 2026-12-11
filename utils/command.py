import subprocess


def run(command: str, *args, **kwargs) -> subprocess.Popen:
    """Run subprocess"""
    return subprocess.Popen(
        [command, *args],
        **kwargs,
    )
