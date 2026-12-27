# MetroFont

[中文](README.md) | [English](README_en.md)

港铁站牌风格字体：宋体 MetroSong（繁 TC + 简 SC，中字重）、人文无衬线
MetroSans（繁 TC + 简 SC，Semibold，英文复刻 Myriad Pro 风格，g 为单层），
以及三合一的 **Metro.ttf**——中文宋体（简繁合一）+ 英文 MetroSans，
一个文件装好就是港铁站牌的完整搭配。

![Metro 样张](samples/metro-sample.png)

![样张](samples/sample-noto.png)

## 来源

MetroSong 基于思源宋体（Noto Serif TC / Noto Serif SC）、MetroSans 基于
思源黑体（Noto Sans TC / Noto Sans SC），均实例化 wght=600 并改名，是其
衍生字体。设计搭配参考港铁现行指示系统：中文华康俪中宋（俪中宋）+
英文 Myriad Pro Semibold 的风格组合。MetroSans 的 g 重画为单层，
贴近 Myriad。Metro.ttf 把 MetroSong 中文（简体为底 + 繁体独有字）与
MetroSans 英文/数字/标点整合为一个文件；简繁共用码位的字用简体字形。

## 下载

[Release](https://github.com/hekuo5310/MetroFont/releases/)
含全部 TTF、Metro 四字重 WOFF2、Metro.ttc（四字重合集）与全套 ZIP，或直接取 `fonts/` 下文件。

## 使用

- **推荐装 Metro 四个字重**（Regular/Medium/Semibold/Bold，或 Metro.ttc
  一个文件）：中文宋体 + 英文无衬线自动搭配，简繁都能打，系统按
  font-weight 自动选字重。CSS：`font-family: "Metro", serif;`
- 网页用 `fonts/woff2/` 下 Metro 四字重 WOFF2。
- 分开用：繁体 **MetroSong TC** / 简体 **MetroSong SC**，英文
  **MetroSans TC/SC**；简繁不要混用，字集外会出现方框（tofu）。

安装：Windows 右键「为所有用户安装」，macOS 双击用字体册安装，
Linux 放入 `~/.local/share/fonts` 后 `fc-cache -f`。

## Windows 系统字体替换

`windows/` 下两个注册表文件：

- `MetroSong-系统字体.reg`：把微软雅黑/宋体替换为 MetroSong SC，
  微软正黑体/细明体替换为 MetroSong TC（FontSubstitutes）。
- `MetroSong-恢复默认.reg`：删除上述替换，恢复默认。

步骤：先为所有用户安装字体 → 双击导入 .reg → 注销或重启。
自带字体的软件不受影响；浏览器需另行在设置中改字体。

## 构建

```sh
pip install fonttools skia-pathops
python3 build.py            # MetroSong TC/SC
python3 build_metrosans.py  # MetroSans TC/SC
python3 redraw_g.py         # 单层 g
python3 merge_metro.py      # 整合 Metro.ttf（Semibold）
python3 build_weights.py    # Regular/Medium/Bold 全字重
```

脚本从 google/fonts 下载 Noto Serif / Noto Sans TC/SC 可变字体，
实例化 wght=600、改名、重画 g、整合三合一，输出到 `fonts/`。

## 许可证

Copyright © 2026 hekuo。SIL Open Font License 1.1，见 [LICENSE](LICENSE)，
可免费商用。保留思源宋体/思源黑体的原始版权声明（Adobe、Google）。
