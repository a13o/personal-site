from pathlib import Path
from sys import argv
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree


def main(site):
    for name in ("index.html", "about.html", "css/pixyll.css", "robots.txt"):
        path = site / name
        if not path.is_file() or not path.stat().st_size:
            raise SystemExit(f"Missing or empty generated file: {name}")

    atom = {"atom": "http://www.w3.org/2005/Atom"}
    feed = ElementTree.parse(site / "feed.xml")
    entries = feed.findall("atom:entry", atom)
    ids = [entry.findtext("atom:id", namespaces=atom) for entry in entries]
    if not feed.findtext("atom:id", namespaces=atom) or not ids:
        raise SystemExit("The Atom feed needs a feed ID and at least one entry")
    if not all(ids) or len(ids) != len(set(ids)):
        raise SystemExit("Atom entries must have unique, nonempty IDs")

    sitemap = ElementTree.parse(site / "sitemap.xml")
    locations = {node.text for node in sitemap.findall(".//{*}loc")}
    links = [entry.find("atom:link[@rel='alternate']", atom) for entry in entries]
    if any(link is None or link.get("href") not in locations for link in links):
        raise SystemExit("Every Atom entry must link to a page in the sitemap")

    for location in sorted(locations):
        url = urlsplit(location)
        path = site / unquote(url.path).lstrip("/")
        if path.is_dir():
            path /= "index.html"
        if url.hostname != "a13o.com" or not path.is_file():
            raise SystemExit(f"Sitemap URL does not resolve to a site file: {location}")

    print(f"Checked required files, {len(ids)} Atom entries, and {len(locations)} sitemap URLs")


if __name__ == "__main__":
    main(Path(argv[1]))
