"""Run the ordered release commands using the active Python environment."""
import shlex
import subprocess
import sys
from pathlib import Path
import yaml

if __name__ == "__main__":
    release = yaml.safe_load(Path("dsc_release.yml").read_text(encoding="utf-8"))
    assert release["docspace"] == "docspace.yml"
    for command in release["commands"]:
        program, *args = shlex.split(command)
        assert program == "python"
        subprocess.run([sys.executable, *args], check=True)
