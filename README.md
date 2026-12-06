# The World in One Day — Saturday 6 December 2026

A one-page illustrated newspaper front page summing up the world's news
of 6 December 2026, built for the make.fun `news-image-20261206`
competition.

Eighteen dated, sourced stories in one 1024×1024 image:

- **Features:** the resumed MH370 deep-sea search in the Indian Ocean;
  the US F-16 crash and burning tankers near the Strait of Hormuz; the
  Fujian highway tunnel fire that killed 26.
- **Pictured cards:** the Reko Diq mine hostage attack, the MI6 chief's
  "potentially catastrophic" AI warning, the Fort Hood firing-squad
  execution, the Odisha spurious-liquor tragedy, 110,000 Hong Kong
  accountants' records sold for $300, the Beirut Hezbollah rally, the
  delayed Nvidia filing and weak US jobs report, and two men who died
  attempting a Channel crossing.
- **Also on 6 December:** seven further stories in the ruled list,
  a six-number stats strip, a region strip, and a world map pinned to
  stories 01–11. Every story is dated 6 December 2026 (UTC) in its
  source.

## Running

```
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3.13, standard library only, no network) copies the
shipped `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default
`/output/entry.png`), byte for byte, deterministically.
