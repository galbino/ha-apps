import re
import sys
from pathlib import Path

def version(tag):
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", tag):
        raise ValueError("Invalid release")
    return tuple(map(int, tag.split(".")))

root = Path("vaultwarden")
config, docker, log = (root / n for n in ("config.yaml", "Dockerfile", "CHANGELOG.md"))
tag = sys.argv[1]
current, = re.findall(r"^version: (\S+)$", config.read_text(), re.M)
image = f'FROM "vaultwarden/server:{current}" AS vaultwarden'
if docker.read_text().count(image) != 1:
    raise ValueError("Unexpected image or version")
if version(tag) > version(current):
    config.write_text(config.read_text().replace(f"version: {current}\n", f"version: {tag}\n"))
    docker.write_text(docker.read_text().replace(image, image.replace(current, tag)))
    log.write_text(f"## {tag}\n\n[Vaultwarden release notes](https://github.com/dani-garcia/vaultwarden/releases/tag/{tag})\n\n" + log.read_text())
