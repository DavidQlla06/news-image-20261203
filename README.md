# news-image-20261203 — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/DavidQlla06/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/DavidQlla06/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entry for the [make.fun news-image-20261203](https://make.fun/bounty/news-image-20261203) competition: one image summing up the world's news of Thursday 3 December 2026.

A newspaper front page summing up the world news of Thursday 3 December
2026, drawn from scratch with Pillow (`generate.py`). The masthead names
the day; the lead story is the Russian strike on a Kyiv shopping centre;
four panels cover the Strait of Hormuz tanker-mine claim, Bitcoin's
two-year low, Jensen Huang's Senate grilling, and Nepal's flood-dead
declaration; the footer strip carries four more stories from the same
day.

## Stories in the image (all verified against live reporting, 3 Dec 2026)

- **Lead — Kyiv mall strike:** a Russian missile hit the roof of a
  shopping centre in Obolon, Kyiv; 4 killed, dozens hurt (Reuters,
  3 Dec 2026; a fifth person was killed elsewhere in the morning's
  attacks). It followed a day of strikes that killed 21 across Ukraine.
- **Hormuz tanker:** Iran's Revolutionary Guards said a tanker exploded
  and caught fire after hitting a sea mine while leaving the Strait of
  Hormuz — the fifth such claim in two days. No vessel was named and
  the claim has no independent confirmation (Reuters, 3 Dec 2026).
- **Bitcoin:** fell about 13% to roughly $51,000, its lowest since
  August 2024, after US security agencies warned that AI and quantum
  advances threaten the cryptography behind digital money (CoinDesk,
  Decrypt, 3 Dec 2026).
- **Jensen Huang:** Nvidia's CEO testified for three hours before the
  US Senate Banking Committee and acknowledged that computers carrying
  Nvidia chips were being smuggled into China (Reuters, USA Today,
  3 Dec 2026).
- **Nepal:** the government declared 3,915 people missing since the
  26 August glacier floods dead, lifting the disaster's toll to 5,366
  (Reuters, AP, AFP, 3 Dec 2026).
- **Footer:** Houthi missile debris injured 4 in Riyadh (Saudi Press
  Agency, 3 Dec 2026); Gaza's health ministry halted medical transport
  and rationed fuel as deliveries stopped (QNA, Al Jazeera, 3 Dec 2026);
  Germany summoned Russia's ambassador after a drone damaged its Kyiv
  embassy (Reuters, 3 Dec 2026); Gadi Eisenkot's coalition bid was back
  on track after Bennett's allies broke with him (Reuters, 3 Dec 2026).

## Files

- `generate.py` — the fresh program that drew `entry.png` (Pillow only).
- `entry.png` — 1024x1024 PNG, the finished image.
- `main.py` — copy-only entry point: copies `entry.png` to
  `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`), no drawing, no
  network, deterministic.

## Run

```sh
python3 generate.py            # rebuild entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # copy it out
```
