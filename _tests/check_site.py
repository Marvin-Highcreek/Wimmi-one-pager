from pathlib import Path


checks = {
    "_site/de/index.html": (
        "/Wimmi-one-pager/en/",
        "/Wimmi-one-pager/de/datenschutz/",
        "/Wimmi-one-pager/de/impressum/",
    ),
    "_site/en/index.html": (
        "/Wimmi-one-pager/de/",
        "/Wimmi-one-pager/en/datenschutz/",
        "/Wimmi-one-pager/en/impressum/",
    ),
    "_site/de/impressum/index.html": ("/Wimmi-one-pager/en/impressum/",),
    "_site/en/impressum/index.html": ("/Wimmi-one-pager/de/impressum/",),
}

for filename, links in checks.items():
    html = Path(filename).read_text()
    assert all(f'href="{link}"' in html for link in links), filename

assert "url=/Wimmi-one-pager/de/" in Path("_site/index.html").read_text()
home = Path("_site/de/index.html").read_text()
assert "hello@wimmi.eu" in home
assert 'name="consent"' in home
assert "googleapis.com" not in home
assert not Path("_site/assets/example/index.html").exists()
assert not Path("_site/plan.md").exists()
