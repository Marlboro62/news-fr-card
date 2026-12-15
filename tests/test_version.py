"""Numéro de version : le même partout (intégration, carte, manifest)."""
import json
from pathlib import Path
import re

from custom_components.news_fr.const import VERSION

ROOT = Path(__file__).parent.parent / "custom_components" / "news_fr"


def test_version_identique_partout():
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))["version"]
    card = re.search(r'CARD_VERSION = "([^"]+)"', (ROOT / "frontend" / "news-fr-card.js").read_text(encoding="utf-8"))
    assert VERSION == manifest == card.group(1)
