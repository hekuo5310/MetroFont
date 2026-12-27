# MetroSong

港铁站牌风格宋体：繁体 MetroSong TC + 简体 MetroSong SC，中字重（Medium）。

A Hong Kong MTR signage-style Song typeface pair: MetroSong TC (Traditional
Chinese) and MetroSong SC (Simplified Chinese), Medium weight.

![样张 Sample](samples/sample-noto.png)

## 来源 / Origin

MetroSong 基于思源宋体（Noto Serif TC / Noto Serif SC）实例化 wght=600
并改名，是其衍生字体。设计搭配参考港铁现行指示系统：中文华康俪中宋
（俪中宋）+ 英文 Myriad Pro Semibold 的风格组合；英文搭配推荐开源的
Source Sans 3 SemiBold。

MetroSong is a derivative of Noto Serif TC / Noto Serif SC (Source Han
Serif), instantiated at weight 600 and renamed. The pairing follows the
style of Hong Kong MTR signage (DF LiSong Medium + Myriad Pro Semibold);
Source Sans 3 SemiBold is the recommended open-source Latin companion.

## 使用 / Usage

- 繁体文本用 **MetroSong TC**，简体文本用 **MetroSong SC**，不要混用：
  简体字不在繁体字集内时会出现方框（tofu），反之亦然。
- Use **MetroSong TC** for Traditional Chinese text and **MetroSong SC**
  for Simplified Chinese text. Do not mix them: characters outside a
  font's charset render as tofu boxes.
- CSS: `font-family: "MetroSong TC", "MetroSong SC", serif;`

安装：下载 `fonts/` 下两个 TTF，Windows 右键「为所有用户安装」，
macOS 双击用字体册安装，Linux 放入 `~/.local/share/fonts` 后 `fc-cache -f`。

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
pip install fonttools
python3 build.py
```

`build.py` 从 google/fonts 仓库下载 Noto Serif TC/SC 可变字体，
实例化 wght=600 并改名为 MetroSong TC/SC，输出到 `fonts/`。

`build.py` downloads the Noto Serif TC/SC variable fonts from the
google/fonts repository, instantiates weight 600, renames them to
MetroSong TC/SC, and writes the results to `fonts/`.

## 许可证 / License

SIL Open Font License 1.1，见 [LICENSE](LICENSE)。保留 Noto Serif /
思源宋体的原始版权声明（Adobe、Google）。

Licensed under the SIL Open Font License 1.1; see [LICENSE](LICENSE).
Original Noto Serif / Source Han Serif copyright notices (Adobe, Google)
are retained.
