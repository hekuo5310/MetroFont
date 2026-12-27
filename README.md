# MetroSong / MetroSans / Metro

港铁站牌风格字体：宋体 MetroSong（繁 TC + 简 SC，中字重）、人文无衬线
MetroSans（繁 TC + 简 SC，Semibold，英文复刻 Myriad Pro 风格，g 为单层），
以及三合一的 **Metro.ttf**——中文宋体（简繁合一）+ 英文 MetroSans，
一个文件装好就是港铁站牌的完整搭配。

Hong Kong MTR signage-style fonts: MetroSong (Song, TC + SC, Medium),
MetroSans (humanist sans, TC + SC, Semibold, Myriad Pro-style Latin with
single-story g), and the all-in-one **Metro.ttf** merging MetroSong Chinese
(SC + TC-only characters) with MetroSans Latin.

![Metro 样张 Sample](samples/metro-sample.png)

![样张 Sample](samples/sample-noto.png)

## 来源 / Origin

MetroSong 基于思源宋体（Noto Serif TC / Noto Serif SC）、MetroSans 基于
思源黑体（Noto Sans TC / Noto Sans SC），均实例化 wght=600 并改名，是其
衍生字体。设计搭配参考港铁现行指示系统：中文华康俪中宋（俪中宋）+
英文 Myriad Pro Semibold 的风格组合。MetroSans 的 g 重画为单层，
贴近 Myriad。Metro.ttf 把 MetroSong 中文（简体为底 + 繁体独有字）与
MetroSans 英文/数字/标点整合为一个文件；简繁共用码位的字用简体字形。

MetroSong derives from Noto Serif TC/SC (Source Han Serif) and MetroSans
from Noto Sans TC/SC (Source Han Sans), both instantiated at weight 600
and renamed. The pairing follows Hong Kong MTR signage (DF LiSong Medium +
Myriad Pro Semibold); MetroSans has a redrawn single-story g. Metro.ttf
merges MetroSong Chinese (SC base plus TC-only characters) with MetroSans
Latin into one file; shared SC/TC codepoints use the SC form.

## 下载 / Download

[v1.0.0 Release](https://github.com/hekuo5310/MetroSong/releases/tag/v1.0.0)
含全部五个 TTF，或直接取 `fonts/` 下文件。

## 使用 / Usage

- **推荐装 Metro.ttf 一个就够**：中文宋体 + 英文无衬线自动搭配，
  简繁都能打。CSS：`font-family: "Metro", serif;`
- 分开用：繁体 **MetroSong TC** / 简体 **MetroSong SC**，英文
  **MetroSans TC/SC**；简繁不要混用，字集外会出现方框（tofu）。
- **Metro.ttf is the recommended all-in-one**: Song Chinese plus humanist
  Latin, SC and TC both covered. CSS: `font-family: "Metro", serif;`
- Separate fonts: MetroSong TC/SC for Chinese, MetroSans TC/SC for Latin;
  do not mix SC and TC, out-of-charset characters render as tofu.

安装：Windows 右键「为所有用户安装」，macOS 双击用字体册安装，
Linux 放入 `~/.local/share/fonts` 后 `fc-cache -f`。

## Windows 系统字体替换 / Windows system font substitution

`windows/` 下两个注册表文件：

- `MetroSong-系统字体.reg`：把微软雅黑/宋体替换为 MetroSong SC，
  微软正黑体/细明体替换为 MetroSong TC（FontSubstitutes）。
- `MetroSong-恢复默认.reg`：删除上述替换，恢复默认。

步骤：先为所有用户安装两个字体 → 双击导入 .reg → 注销或重启。
自带字体的软件不受影响；浏览器需另行在设置中改字体。

The `.reg` files under `windows/` substitute Microsoft YaHei/SimSun with
MetroSong SC and Microsoft JhengHei/MingLiU with MetroSong TC via
FontSubstitutes; the second file removes the substitution. Install both
fonts for all users first, import the `.reg`, then sign out or reboot.

## 构建 / Build

```sh
pip install fonttools skia-pathops
python3 build.py            # MetroSong TC/SC
python3 build_metrosans.py  # MetroSans TC/SC
python3 redraw_g.py         # 单层 g
python3 merge_metro.py      # 整合 Metro.ttf
```

脚本从 google/fonts 下载 Noto Serif / Noto Sans TC/SC 可变字体，
实例化 wght=600、改名、重画 g、整合三合一，输出到 `fonts/`。

The scripts download the Noto Serif / Noto Sans TC/SC variable fonts,
instantiate weight 600, rename, redraw the g, and merge Metro.ttf.

## 许可证 / License

Copyright © 2026 hekuo。SIL Open Font License 1.1，见 [LICENSE](LICENSE)，
可免费商用。保留思源宋体/思源黑体的原始版权声明（Adobe、Google）。

Copyright © 2026 hekuo. Licensed under the SIL Open Font License 1.1;
see [LICENSE](LICENSE). Free for commercial use. Original Source Han
Serif/Sans copyright notices (Adobe, Google) are retained.
