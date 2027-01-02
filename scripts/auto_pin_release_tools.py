"""Move the kit's pin of hoi4-imagegen, HOI4 Live Tools, HOI4 Blender Tools and HOI4 Script Extender to their latest published release.

    python scripts/auto_pin_release_tools.py [--imagegen latest|X.Y.Z|keep] [--live-tools latest|X.Y.Z|keep]
        [--blender-tools latest|X.Y.Z|keep]
        [--script-extender latest|X.Y.Z|keep] [--github-output FILE]

The tools are plain release files, so the pin is a version, a link, a size and a SHA-256 per file. Every file is downloaded and
has to match the SHA-256 that GitHub states for it. A draft, a prerelease or an older version is never taken. Used by
`.github/workflows/pin-release-tools.yml`, which installs and starts the new versions before main moves.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
OWNER = "hoopsmc"
PROVIDERS = "scripts/image_generation_provider_data.py"
LIVE = ".tools/mcp/bootstrap_hoi4_live_tools.py"
MANIFEST = "hoi4-mod-setup.manifest.json"
IMAGEGEN_DOCS = ("docs/image-generation-providers.md",)
LIVE_DOCS = (".claude/skills/hoi4-live-playtest/references/hoi4-live-tools.md", "docs/known-limits.md", "docs/macos.md")
BLENDER = ".tools/3d_pipeline/config/dependencies.lock.json"
BLENDER_DOCS = (".tools/3d_pipeline/README.md",)
VERSION = re.compile(r"^\d+\.\d+\.\d+$")


def number(version: str) -> tuple[int, ...]:
    return tuple(int(part) for part in version.split("."))


def fetch(url: str) -> bytes:
    headers = {"User-Agent": "hoi4-kit-pin"}
    if url.startswith("https://api.github.com/") and os.environ.get("GH_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GH_TOKEN']}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=300) as answer:
        return bytes(answer.read())


def release(repository: str, wanted: str, current: str) -> dict | None:
    """The published release to take, or None when the kit has it already."""
    where = "latest" if wanted == "latest" else f"tags/v{wanted}"
    data = json.loads(fetch(f"https://api.github.com/repos/{OWNER}/{repository}/releases/{where}"))
    version = str(data["tag_name"]).removeprefix("v")
    if data["draft"] or data["prerelease"] or not VERSION.match(version):
        raise SystemExit(f"{repository} {version} is not a finished release")
    if number(version) <= number(current):
        print(f"{repository}: the kit has {current}, the release is {version}, nothing to do")
        return None
    return {"version": version, "assets": {asset["name"]: asset for asset in data["assets"]}}


def checked(found: dict, name: str) -> tuple[int, str]:
    """Size and SHA-256 of one release file, measured on the download and compared with what GitHub states."""
    if name not in found["assets"]:
        raise SystemExit(f"the release has no file {name}")
    asset = found["assets"][name]
    data = fetch(asset["browser_download_url"])
    digest = hashlib.sha256(data).hexdigest()
    if len(data) != asset["size"] or asset.get("digest") != f"sha256:{digest}":
        raise SystemExit(f"{name} does not match the size and SHA-256 GitHub states")
    return len(data), digest


def edit(root: Path, name: str, pairs: list[tuple[str, str]]) -> None:
    path = root / name
    text = path.read_text(encoding="utf-8")
    for pattern, new in pairs:
        text, count = re.subn(pattern, lambda _match, new=new: new, text, flags=re.MULTILINE)
        if not count:
            raise SystemExit(f"{name} has no place for {pattern}")
    path.write_text(text, encoding="utf-8", newline="\n")


def value(root: Path, name: str, key: str) -> str:
    found = re.search(rf'^{key} = "([^"]+)"$', (root / name).read_text(encoding="utf-8"), re.MULTILINE)
    if not found:
        raise SystemExit(f"{name} has no {key}")
    return found[1]


def rename(root: Path, names: tuple[str, ...], old: str, new: str) -> None:
    """The guides name the pinned version. Only the exact number changes."""
    for name in names:
        edit(root, name, [(rf"(?<![\d.]){re.escape(old)}(?![\d]|\.\d)", new)])


def note(root: Path, line: str) -> None:
    path = root / "CHANGELOG.md"
    text = path.read_text(encoding="utf-8")
    if "## Unreleased" not in text:
        first = text.index("\n## ")
        text = text[:first] + "\n## Unreleased\n" + text[first:]
    head, rest = text.split("## Unreleased\n", 1)
    path.write_text(f"{head}## Unreleased\n\n- {line}\n{rest.removeprefix(chr(10))}", encoding="utf-8", newline="\n")


def pin_imagegen(root: Path, wanted: str) -> str | None:
    old = value(root, PROVIDERS, "IMAGEGEN_VERSION")
    found = release("hoi4-imagegen-mcp", wanted, old)
    if found is None:
        return None
    new = found["version"]
    text = (root / PROVIDERS).read_text(encoding="utf-8")
    pairs = [(rf'^IMAGEGEN_VERSION = "{re.escape(old)}"$', f'IMAGEGEN_VERSION = "{new}"'), (rf"^# Published v{re.escape(old)} release", f"# Published v{new} release")]
    targets = re.findall(r'^    "([a-z0-9_-]+)": \("(zip|tar\.gz)", \d+, "[0-9a-f]{64}"\),$', text, re.MULTILINE)
    if not targets:
        raise SystemExit(f"{PROVIDERS} lists no release files")
    for triple, archive in targets:
        size, digest = checked(found, f"hoi4-imagegen-v{new}-{triple}.{archive}")
        pairs.append((rf'^    "{triple}": \("{re.escape(archive)}", \d+, "[0-9a-f]{{64}}"\),$', f'    "{triple}": ("{archive}", {size}, "{digest}"),'))
    edit(root, PROVIDERS, pairs)
    rename(root, IMAGEGEN_DOCS, old, new)
    note(root, f"Pin `hoi4-imagegen` v{new} (was v{old}).")
    return new


def pin_live_tools(root: Path, wanted: str) -> str | None:
    old = value(root, LIVE, "RELEASE_VERSION")
    found = release("HOI4-Live-Tools", wanted, old)
    if found is None:
        return None
    new = found["version"]
    name = f"hoi4-live-tools-{new}.zip"
    size, digest = checked(found, name)
    url = f"https://github.com/{OWNER}/HOI4-Live-Tools/releases/download/v{new}/{name}"
    native = []
    for system, target in re.findall(r'^    "(\w+)": \("([a-z0-9_-]+)", "[0-9a-f]{64}", \d+\),$', (root / LIVE).read_text(encoding="utf-8"), re.MULTILINE):
        bytes_, sha256 = checked(found, f"hoi4-live-native-{new}-{target}.tar.gz")
        native.append((rf'^    "{system}": \("{target}", "[0-9a-f]{{64}}", \d+\),$', f'    "{system}": ("{target}", "{sha256}", {bytes_}),'))
    if not native:
        raise SystemExit(f"{LIVE} names no native runtime")
    edit(root, LIVE, [(r'^RELEASE_VERSION = ".*"$', f'RELEASE_VERSION = "{new}"'), (r'^RELEASE_URL = ".*"$', f'RELEASE_URL = "{url}"'),
        (r'^RELEASE_SHA256 = ".*"$', f'RELEASE_SHA256 = "{digest}"'), (r"^RELEASE_SIZE = \d+$", f"RELEASE_SIZE = {size}"), *native])
    old_url = f"https://github.com/{OWNER}/HOI4-Live-Tools/releases/download/v{old}/hoi4-live-tools-{old}.zip"
    text = (root / MANIFEST).read_text(encoding="utf-8")
    block = re.search(rf'"release_version": "{re.escape(old)}",\s*"release_url": "{re.escape(old_url)}",\s*"release_sha256": "[0-9a-f]{{64}}",\s*"release_size": \d+', text)
    if not block:
        raise SystemExit(f"{MANIFEST} has no Live Tools release block")
    fresh = re.sub(r'(?<="release_version": ")[^"]+', new, block[0])
    fresh = re.sub(r'(?<="release_url": ")[^"]+', url, fresh)
    fresh = re.sub(r'(?<="release_sha256": ")[^"]+', digest, fresh)
    fresh = re.sub(r'(?<="release_size": )\d+', str(size), fresh)
    (root / MANIFEST).write_text(text.replace(block[0], fresh, 1), encoding="utf-8", newline="\n")
    rename(root, LIVE_DOCS, old, new)
    note(root, f"Pin HOI4 Live Tools {new} (was {old}).")
    return new


def pin_blender_tools(root: Path, wanted: str) -> str | None:
    text = (root / BLENDER).read_text(encoding="utf-8")
    old = str(json.loads(text)["compatibility"]["hoi4_blender_tools"]["version"])
    found = release("hoi4-blender-tools", wanted, old)
    if found is None:
        return None
    new = found["version"]
    name = f"hoi4_blender_tools-{new}.zip"
    size, digest = checked(found, name)
    edit(root, BLENDER, [
        (r'^    "hoi4_blender_tools": "https://[^"]+"', f'    "hoi4_blender_tools": "https://github.com/{OWNER}/hoi4-blender-tools/releases/download/v{new}/{name}"'),
        (r'^    "hoi4_blender_tools": \{\n      "version": "[^"]+",\n      "sha256": "[0-9a-f]{64}",\n      "size": \d+',
            f'    "hoi4_blender_tools": {{\n      "version": "{new}",\n      "sha256": "{digest}",\n      "size": {size}')])
    rename(root, BLENDER_DOCS, old, new)
    note(root, f"Pin HOI4 Blender Tools {new} (was {old}).")
    return new


def pin_script_extender(root: Path, wanted: str) -> str | None:
    """The kit installs no extender. HOI4 Agentic Setup reads the newest release from the rule `extender.release` of the manifest."""
    text = (root / MANIFEST).read_text(encoding="utf-8")
    block = re.search(r'"id": "extender\.release",.*?\n        \}', text, re.DOTALL)
    if not block:
        raise SystemExit(f"{MANIFEST} has no rule extender.release")
    old = re.search(r'"release_version": "([^"]+)"', block[0])[1]
    found = release("hoi4-script-extender", wanted, old)
    if found is None:
        return None
    new = found["version"]
    name = f"hoi4-script-extender-{new}-windows-x64.zip"
    size, digest = checked(found, name)
    fresh = re.sub(r'(?<="release_version": ")[^"]+', new, block[0])
    fresh = re.sub(r'(?<="release_url": ")[^"]+', f"https://github.com/{OWNER}/hoi4-script-extender/releases/download/v{new}/{name}", fresh)
    fresh = re.sub(r'(?<="release_sha256": ")[^"]+', digest, fresh)
    fresh = re.sub(r'(?<="release_size": )\d+', str(size), fresh)
    (root / MANIFEST).write_text(text.replace(block[0], fresh, 1), encoding="utf-8", newline="\n")
    note(root, f"Name HOI4 Script Extender {new} as the version to install (was {old}).")
    return new


def main(argv: list[str] | None = None, root: Path = ROOT) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    parser.add_argument("--imagegen", default="latest", help="latest, X.Y.Z or keep")
    parser.add_argument("--live-tools", default="latest", help="latest, X.Y.Z or keep")
    parser.add_argument("--blender-tools", default="latest", help="latest, X.Y.Z or keep")
    parser.add_argument("--script-extender", default="latest", help="latest, X.Y.Z or keep")
    parser.add_argument("--github-output", type=Path)
    arguments = parser.parse_args(argv)
    done = []
    for label, wanted, pin in (("hoi4-imagegen", arguments.imagegen, pin_imagegen), ("HOI4 Live Tools", arguments.live_tools, pin_live_tools),
            ("HOI4 Blender Tools", arguments.blender_tools, pin_blender_tools),
            ("HOI4 Script Extender", arguments.script_extender, pin_script_extender)):
        version = None if wanted == "keep" else pin(root, wanted)
        if version:
            done.append(f"{label} {version}")
    if arguments.github_output:
        with arguments.github_output.open("a", encoding="utf-8") as handle:
            handle.write(f"changed={'true' if done else 'false'}\nwhat={' and '.join(done)}\nblender={'true' if any('Blender' in item for item in done) else 'false'}\n")
    print("pinned: " + (" and ".join(done) or "nothing new"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
