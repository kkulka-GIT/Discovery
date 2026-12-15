"""Assemble an explicit list of public files. Never copy the whole repository."""
from pathlib import Path
from shutil import copyfile
from check import ROOT, main, require

FILES = (
    "index.html", "en.html", "assets/site.css", "assets/mark.svg",
    "assets/seeds.svg", "assets/taxi.svg", "assets/sans.woff2",
    "assets/bold.woff2", "assets/italic.woff2", "assets/OFL-DMSans.txt",
    "assets/OFL-Fraunces.txt"
)


def build():
    main()
    output = ROOT / "_site"
    require(not output.is_symlink(), "Invalid output directory")
    output.mkdir(exist_ok=True)
    require(not any(output.iterdir()), "Move or empty the previous _site build first.")
    for name in FILES:
        source = ROOT / "docs" / name
        require(source.resolve() == source and source.is_file(), f"Invalid public source: {name}")
        (output / name).parent.mkdir(exist_ok=True)
        copyfile(source, output / name)
    for name in ["LICENSE", "LICENSES/CC-BY-4.0.txt", "LICENSES/MIT.txt"]:
        source = ROOT / name
        require(source.resolve() == source and source.is_file(), f"Invalid license path: {name}")
        copyfile(source, output / ("LICENSE.txt" if name == "LICENSE" else source.name))
    print("Built", sum(p.is_file() for p in output.rglob("*")), "public files in _site/")


if __name__ == "__main__":
    build()
