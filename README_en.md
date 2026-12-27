# MetroSong / MetroSans / Metro

[中文](README.md) | [English](README_en.md)

Hong Kong MTR signage-style fonts: MetroSong (Song, TC + SC, Medium),
MetroSans (humanist sans, TC + SC, Semibold, Myriad Pro-style Latin with
single-story g), and the all-in-one **Metro.ttf** merging MetroSong Chinese
(SC + TC-only characters) with MetroSans Latin — one file for the complete
MTR signage pairing.

![Metro sample](samples/metro-sample.png)

![Sample](samples/sample-noto.png)

## Origin

MetroSong derives from Noto Serif TC/SC (Source Han Serif) and MetroSans
from Noto Sans TC/SC (Source Han Sans), both instantiated at weight 600
and renamed. The pairing follows Hong Kong MTR signage (DF LiSong Medium +
Myriad Pro Semibold); MetroSans has a redrawn single-story g. Metro.ttf
merges MetroSong Chinese (SC base plus TC-only characters) with MetroSans
Latin into one file; shared SC/TC codepoints use the SC form.

## Download

The [v1.0.0 Release](https://github.com/hekuo5310/MetroFont/releases/tag/v1.0.0)
contains all TTFs, Metro WOFF2 in four weights, Metro.ttc (four-weight collection) and a full ZIP, or take them directly from `fonts/`.

## Usage

- **Install the four Metro weights** (Regular/Medium/Semibold/Bold, or the
  single Metro.ttc): Song Chinese plus humanist Latin, SC and TC covered,
  selected automatically by font-weight. CSS: `font-family: "Metro", serif;`
- For the web, use the Metro WOFF2 files under `fonts/woff2/`.
- Separate fonts: MetroSong TC/SC for Chinese, MetroSans TC/SC for Latin;
  do not mix SC and TC, out-of-charset characters render as tofu boxes.

Install: on Windows right-click "Install for all users", on macOS double-click
to install via Font Book, on Linux copy to `~/.local/share/fonts` and run
`fc-cache -f`.

## Windows system font substitution

Two registry files under `windows/`:

- `MetroSong-系统字体.reg`: substitutes Microsoft YaHei/SimSun with
  MetroSong SC and Microsoft JhengHei/MingLiU with MetroSong TC
  (FontSubstitutes).
- `MetroSong-恢复默认.reg`: removes the substitution.

Install the fonts for all users first, import the `.reg`, then sign out or
reboot. Apps with bundled fonts are unaffected; browsers need their own
font settings changed.

## Build

```sh
pip install fonttools skia-pathops
python3 build.py            # MetroSong TC/SC
python3 build_metrosans.py  # MetroSans TC/SC
python3 redraw_g.py         # single-story g
python3 merge_metro.py      # merge Metro.ttf (Semibold)
python3 build_weights.py    # Regular/Medium/Bold weights
```

The scripts download the Noto Serif / Noto Sans TC/SC variable fonts,
instantiate weight 600, rename, redraw the g, and merge Metro.ttf.

## License

Copyright © 2026 hekuo. Licensed under the SIL Open Font License 1.1;
see [LICENSE](LICENSE). Free for commercial use. Original Source Han
Serif/Sans copyright notices (Adobe, Google) are retained.
