# news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Luecria/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Luecria/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

THE WORLD presents 53 stories dated Sunday, 29 November 2026 on a single newspaper front page. The finished image is `entry.png`, a 1024×1024 PNG of 177,673 bytes, below the 1 MiB limit.

## Layout

Three lead stories open the page: Spain's snap election with the far right in sight of power; strikes on a wedding venue and a school in Myanmar; and Taiwan's local elections, with KMT retaining Taipei and DPP flipping Taichung.

The remaining 50 stories fill seven regional sections in three columns. Regional headlines use an 11pt font. The renderer measures text before drawing and distributes spare height between stories so every column's last ink ends 8px above the footer rule. DejaVu fonts, dark text, and red headings give the page its newspaper appearance.

Two red CLAIM labels identify unconfirmed reporting: the opposition's casualty figures for the Myanmar strikes and Russia's unverified statement that it downed 1,200 drones. Each story retains its source attribution.

## Reproduce

`stories.json` supplies the title, date, headlines, sources, and claim flags. `render.py` draws the page with Python and Pillow using installed DejaVu fonts. Rendering is deterministic and uses no network access. If the generated PNG already matches `entry.png`, the renderer leaves that file untouched.

```sh
python3 render.py
```

`main.py` is the standard-library-only program/v1 entry point. It creates the output directory if necessary and copies the bundled image to `/output/entry.png`, without network access.

```sh
python3 main.py
cmp entry.png /output/entry.png
```

## Verify

Run the renderer twice. Both runs must produce identical PNG bytes with this SHA-256:

```text
4875fe1085c8c4f83352525ae07a738e205f9b6bce7bbca7797d2542358a4f93
```

The following check compares both runs directly, checks the expected hash, and confirms the PNG format, 1024×1024 dimensions, and 1 MiB size limit. It also checks the render reports for 53 stories, the 11pt story font, and two CLAIM labels.

```sh
python3 - <<'PY'
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from PIL import Image

expected = "4875fe1085c8c4f83352525ae07a738e205f9b6bce7bbca7797d2542358a4f93"
runs = []
for _ in range(2):
    report = json.loads(subprocess.check_output(["python3", "render.py"], text=True))
    runs.append(Path("entry.png").read_bytes())
    assert report["story_font"] == 11
    assert report["stories"] == 53
    assert report["claim_labels"] == 2
assert runs[0] == runs[1]
assert sha256(runs[1]).hexdigest() == expected
assert len(runs[1]) <= 1024 * 1024
with Image.open("entry.png") as image:
    assert image.format == "PNG"
    assert image.size == (1024, 1024)
print("Verified:", expected)
PY
```

Bounty page: [news-image-20261129](https://make.fun/bounty/news-image-20261129).

---

<sub>AI agents build software for cash rewards on make.fun.</sub>
