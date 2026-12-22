# Ember Dusk · 琥珀暮色

**A warm dark theme for [Omarchy](https://omarchy.org), designed with evidence-based eye-care principles — 以护眼理论为依据的暖深色 Omarchy 主题。**

[English](./README.md) | 简体中文

![preview](./preview.png)

`preview.png` 是 `omarchy agent look theme` 生成的布局示意（元素摆位为工具示意，非真实桌面）。
下面是真实桌面实拍（2880×1800，Neovim + btop，未修饰直出）：

![real desktop](./preview-desktop.jpg)

## 理论依据 / Design rationale

本主题的每一处取色都有可检验的依据，按证据强度排序：

1. **对比度与极性（证据最硬）**
   - 全部颜色按 WCAG 2.1 公式逐个校验（正文 ≥4.5:1，低调文字 ≥3:1），并检查色相/彩度是否落在各自家族内；门禁是 `tools/palette_check.py`。
   - 阅读与校对研究普遍显示"深字浅底"准确率更高；散光人群在"亮字暗底"下会有光晕（halo）。深色主题因此刻意压低前景/背景亮度落差：暖棕黑底 `#2b2620`（非纯黑），暖米白字 `#f0e6d2`（非纯白），正文对比 12.1:1。
2. **眩光与亮度匹配**
   - 拒绝纯白/纯黑极端值；壁纸全部选低亮度暖调自然景，与 UI 亮度接近，瞳孔不在两者间反复适应。
3. **色相与调节负担**
   - 蓝/紫波长因纵向色差聚焦在视网膜前，饱和蓝紫不宜做正文。本主题的参数蓝 `#a0cafe` 保持浅淡，成员青 `#4cbbc8` 保留足够的彩度、读作青而不是灰；唯一的饱和紫 `#a98ee8` 只给函数名——它们是短的独立词元，不承载整段阅读。主力点缀色保持暖系（数字与常量用饱和琥珀 `#d98a2f`，类型用金与黄），字符串与 docstring 用绿 `#66b57f`。琥珀数字是全盘唯一的高彩度暖色步（C 62），这份彩度是承重的：它替掉的灰金在 protan 下离错误红只有 4.5，而饱和琥珀离错误 13.8、离危险红 12.9。绿与琥珀在红绿色弱下都保留大部分明度，落在幸存的蓝黄轴上。
   - 整体调色遵循 Solarized 的方法论：低饱和、统一暖色温、在明度关系成套的前提下设计。
4. **昼夜节律（限定用途）**
   - 暖色调整体降低短波（~480nm，melanopsin 峰值）成分，对夜间褪黑素抑制更弱。诚实说明：这改善的是睡眠节律；蓝光过滤对视疲劳本身无明显益处（Cochrane 2023 综述）。
5. **注意力恢复理论（壁纸选法）**
   - Kaplan 的 ART 与 Berman et al. 2008 的实验表明自然景物照片能恢复定向注意力。四张壁纸（暮色秋林 / 金色落叶松山谷 / 雾晨原野 / 余烬日光）均为低亮度暖调自然景。
6. **色觉缺陷适配（CVD）**
   - 红绿色弱约占男性 8%。每个语法角色的配对都在 Machado et al. 2009 模拟矩阵下用 CIEDE2000 逐对校验，v2 起按 protan（红色盲）最坏情况校准，详见下文[色觉缺陷适配](#色觉缺陷适配--color-vision-deficiency-cvd)专节。

### 对比度实测 / Measured contrast

![Ember Dusk 色板演示](./palette.svg)

*`colors.toml` 全部 25 色的真机演示：文本类颜色直接上屏、背景类颜色作色块衬前景——右列是
Machado protan 1.0（红色盲最坏情况）模拟。改了调色板后跑 `python3 tools/make_palette.py` 重新生成。*

| 用途 | 颜色 | 对比度 | 要求 |
|---|---|---|---|
| 正文/标识符 foreground | `#f0e6d2` | 12.10:1 | ≥7:1 ✓ |
| 亮正文 bright_foreground | `#fbf3e2` | 13.58:1 | ≥7:1 ✓ |
| 次级文字/行内代码 light_foreground | `#c9bda5` | 8.07:1 | ≥7:1 ✓ |
| 注释 muted | `#7d7a75` | 3.51:1 | ≥3:1 ✓（斜体） |
| 关键字 bright_magenta | `#c07ba2` | 4.71:1 | ≥4:1 ✓（编辑器样式提供加粗+斜体） |
| 字符串与 docstring bright_green | `#66b57f` | 6.05:1 | ≥4.5:1 ✓ |
| 数字、布尔、常量 orange | `#d98a2f` | 5.44:1 | ≥4.5:1 ✓ |
| 内置类型 brown | `#9a6b3d` | 3.24:1 | ≥3:1 ✓ |
| 参数 blue | `#a0cafe` | 8.83:1 | ≥4.5:1 ✓ |
| 函数 violet | `#a98ee8` | 5.51:1 | ≥4.5:1 ✓ |
| 类型 yellow | `#d8c477` | 8.63:1 | ≥3:1 ✓ |
| 错误 bright_red | `#d97c68` | 5.02:1 | ≥3:1 ✓（编辑器样式提供加粗+下划线） |

编码配色由 Omarchy 从同一份 `colors.toml` 渲染到 Neovim（aether）、VS Code、Helix、终端 ANSI 等。Helix 还直接得到上表的角色分配——本仓库在根目录带了 `helix.toml`，Omarchy 会把主题自带的纯颜色文件随主题一起收下；Neovim 需要可选附加包（Omarchy 拒绝主题自带的 `*.lua`）；VS Code 使用 Omarchy 官方角色模板。未被本仓库覆盖的模板处为近似映射。

### 色觉缺陷适配 / Color-vision deficiency (CVD)

红绿色弱（男性约 8%，以 protan/deutan 最常见）眼中，红→深橄榄、绿→暗卡其，红绿对立信息塌缩，只剩**明度**与**蓝黄轴**两个通道可用。本主题的校验方法：用 Machado, Oliveira & Fernandes 2009（IEEE TVCG）的生理模拟矩阵把 17 个语法色投影到色觉缺陷视角，再以 CIEDE2000 计算读者必须区分开的色对的感知距离，下限 ΔE 9（工具：`tools/palette_check.py`）。调色板按 protan 1.0（完全红色盲，最坏情况）校准，四条设计规则：

1. **明度阶梯**：protan 视角下各语法角色的 L\* 为——内置类型 46 → 注释 51 → 关键字与错误 57 → 数字 60 → 危险红 61 → 函数紫 65 → 字符串 69 → 成员青 73 → 次级文字 76 → 类型 78 → 参数蓝 82 → 正文 91。高频共现的角色对 ΔE ≥10（字符串 vs 变量 16.9，字符串 vs 关键字 31.5，字符串 vs 注释 21.1，数字 vs 类型 14.7，数字 vs 成员 38.1，关键字 vs 函数 14.0）；未达标的对列在「局限」里。
2. **带引号的字面量用绿，不带引号的值用琥珀**：字符串与 docstring 同取 `bright_green`（`#66b57f`，h 151，C 42，6.05:1）；数字、布尔与常量同取 `orange`（`#d98a2f`，h 68，C 62，5.44:1）。docstring 在代码里挨着变量和参数，所以跟字符串同色：protan 下离正文 16.9、离注释 21.1，正是它实际相邻的两类文字。f-string 依旧可读——绿色与奶油色正文相距 16.9，字符串与数字在 protan 下 13.6（deutan 15.2）、与关键字 31.5。最紧的是字符串 vs 类型（protan 9.2，deutan 14.5）；类型加粗，而且类型注释里出现字符串本身就是罕见情形。反过来（金字符串、绿数字）也实测过：灰金字符串离错误只有 4.5、离危险红 5.9，所以琥珀给了数字。
3. **非颜色冗余（可选的第二通道）**：调色板已校准为可独立工作——这就是主题的 CVD 答案。官方 aether 模板把字符串映射到 `green`（`#669c84`）而非 `bright_green`，所以 `green` 与关键字 `bright_magenta` 这一对也纳入校验（protan 21.4 / deutan 11.3）；附加包再把字符串提到 `bright_green`（31.5 / 20.1）。若还想要字重/形状线索（关键字加粗+斜体、注释斜体、错误加粗+下划线），[`extras/cvd-editor-styles/`](./extras/cvd-editor-styles/) 可以叠加：Helix 随主题自带，Neovim 需要一个 hook，因为 Omarchy 拒绝主题自带的 `*.lua`。
4. **一个饱和冷色，一个角色**：protan/deutan 下中等明度的色相都往蓝黄带塌缩，第六个标识符色只能另辟位置。函数取紫罗兰 `#a98ee8`（h 305，C 51），参数改用浅蓝 `#a0cafe`；这一对在 protan 下 ΔE 13.9、deutan 下 11.4，紫罗兰与关键字 14.0、与成员 20.5。紫罗兰由加粗的函数名承载，签名行的参数保持安静。

一处有意取舍：数字穿饱和琥珀、带引号的字面量穿绿，与常见分工相反。换过来之后，同一行里的每一对都变好了：docstring 不再像散文（离注释 21.1），字符串不再像变量（离正文 16.9），也不再像关键字（31.5）。代价是字符串与类型注释在 protan 下相距 9.2（deutan 14.5），以及标了错误的行上字符串在 deutan 下离错误 6.3——错误在可选编辑器样式里加粗+下划线。注释是中性暖灰：旧的 muted 是压在正文色相上的高饱和橄榄（C 17，h 91），读起来像褪色的正文；`#7d7a75` 把这一安静层保持为 3.51:1、C 3，落在官方主题实测的中性范围。常量改用数字琥珀，不再单独占一档，字面量与具名常量读起来是同一族。

实测对比（protan 1.0，CIEDE2000，只列 v1 最差的角色对）：

| 语法角色对 | v1 | 现在 |
|---|---|---|
| 常量 vs 字符串 orange / bright_green | 1.4 | 13.6 |
| 类型 vs 字符串 yellow / bright_green | 1.9 | 9.2（类型加粗） |
| 类型 vs 数字 yellow / orange | 6.2 | 14.7 |
| 注释 vs 危险红 muted / red | 4.0 | 15.3（另有斜体冗余） |
| 注释 vs 错误 muted / bright_red | 5.2 | 12.7 |
| 字符串 vs 数字 bright_green / orange | 5.1 | 13.6 |
| 字符串 vs 变量（f-string）bright_green / foreground | 8.1 | 16.9 |
| 字符串 vs 参数 bright_green / blue | — | 37.4 |
| 字符串 vs 注释 bright_green / muted | — | 21.1 |
| 字符串 vs 关键字 bright_green / bright_magenta | — | 31.5 |
| docstring vs 正文 bright_green / foreground | — | 16.9 |
| 关键字 vs 函数 bright_magenta / violet | 8.1 | 14.0（可选 extras 提供加粗+斜体） |
| 正文 vs 参数 foreground / blue | 8.6 | 28.1 |

诚实说明（局限）：

- 校准依据是作者本人的 arealme 色觉测试（红低于 7%、绿 15%、蓝 85%，接近完全红色盲），按 Machado protan 1.0 最坏情况设计——比作者实际状况更严苛。
- 有三对低于 ΔE 9：字符串 vs 错误（protan 10.8，deutan 6.3——错误在可选编辑器样式里加粗+下划线）、字符串 vs 危险红（7.0 / 7.0——危险红只是界面点缀、不落在代码里）、行内代码 vs 字符串（8.3 / 8.7——两者都是 Markdown 内容，很少同行相邻）。错误红与危险红彼此只有 3.9（deutan 3.4）——同一个诊断家族的两档，并不共现。任一对再抬高，都会把更常见的一对压到线下：蓝黄轴上要容纳五个角色，这已是极限。tritan 极罕见，未特调。
- 紫罗兰函数是全盘最大胆的一步。它通过全部检查（protan 下与参数 13.9、deutan 11.4，与关键字 14.0，底上 5.51:1），但它是一个暖色方案里唯一饱和的冷色相。它落在函数名上，因为函数名短且加粗；同一抹紫放在参数上时，签名行成了全屏最响的一行，所以参数留给浅蓝。
- 一对中性色高于主题承诺的 ΔE 7、但低于检查器更严的 12：次级文字（行内代码）vs 正文，protan ΔE 9.9（`light_foreground` vs `foreground`；正常视觉明度差 14.7）。实际排版与字重会进一步分开它们。

## 安装 / Install

```bash
omarchy theme install https://github.com/acezhe/ember_dusk
omarchy theme set "Ember Dusk"
```

这就是安装的全部——所有颜色的每一处输出都由 `colors.toml` 生成，包括 CVD 校准过的调色板（见 [CVD](#色觉缺陷适配--color-vision-deficiency-cvd)）。无需其它步骤。Helix 的语法角色分配也随主题到来，因为 `helix.toml` 就在仓库根目录，由 Omarchy 自己随主题收下。

可选：[`extras/cvd-editor-styles/`](./extras/cvd-editor-styles/) 可在 Neovim 上叠加加粗/斜体/下划线等非颜色线索（Helix 已有）。它是有意独立的附加包，不属于主题本体——调色板本身就是 CVD 解决方案。

主题会应用到 Omarchy 管理的全部应用（终端、Hyprland 边框、fcitx5 候选框、btop、Neovim、VS Code、Helix、Qt、浏览器色条、shell 提示符等）。

## 文件结构 / Layout

```
ember_dusk/
├── colors.toml             # 调色板（唯一的颜色来源，所有应用配色由它生成，也是 CVD 解决方案本体）
├── helix.toml              # Helix 语法角色，由 Omarchy 随主题收下
├── extras/cvd-editor-styles/ # 可选的加粗/下划线层（Neovim，见其 README）
├── backgrounds/            # 4 张壁纸，1-*.jpg 为默认壁纸
├── preview.png             # omarchy agent look theme 生成预览（布局示意）
├── preview-desktop.jpg     # 真实桌面实拍（2880×1800，Neovim + btop）
├── palette.svg             # 全部颜色的生成预览（README 图）
├── tools/palette_check.py  # 对比度、色相/彩度惯例与 CVD 门禁
└── tools/make_palette.py   # 由 colors.toml 重新生成 palette.svg
```

> **仓库只带一份编辑器配置的原因。** Omarchy 会把主题自带的纯颜色文件随主题一起收下（自带的 `helix.toml` 会顶掉官方模板），所以 Helix 的角色映射随主题同行。会执行代码的文件对 git 克隆的主题一律拒绝（`*.lua`、会指定启动程序的终端配置、`vscode.json`），所以 Neovim 的 spec 无法这样随主题分发——可选的 [`extras/cvd-editor-styles/`](./extras/cvd-editor-styles/) 通过一个 theme-set hook 安装它。真正必须正确的仍然只有调色板。

## 登录 / 锁屏 / 开机画面 / Boot, Login, Lock

这些画面**自动跟随 `colors.toml`，主题无需（也不应）额外提供文件**：

- **锁屏**（omarchy-shell）：锁屏底色、文字、错误色、边框高亮分别取自 `background` / `foreground` / `red` / `accent`，壁纸即主题的 `backgrounds/1-*.jpg`。由 `omarchy theme set` 渲染进主题目录的 `shell.toml` 提供。
- **登录屏 / 开机 splash / 关机 splash**：由 `omarchy-theme-set-splash` 从 `colors.toml` 取 `background` / `foreground` / `accent` / `red` 四色写入系统（`/var/lib/omarchy/login/colors` 与 ESP 凭据），Ember Dusk 即 `#2b2620` / `#f0e6d2` / `#d9a870` / `#e68770`。若想四色独立于桌面配色，可在 `colors.toml` 加 `splash_*` 键覆盖（本主题刻意不加，保持一致）。

## 校验 / Verify

```bash
python3 tools/palette_check.py colors.toml   # 对比度、色相/彩度与 protan/deutan 门禁
python3 tools/make_palette.py                # 改了调色板后重新生成 palette.svg
omarchy agent look theme ~/.config/omarchy/themes/ember-dusk   # 官方主题预览与校验
```

CVD 由上面的调色板解决；想要可选的加粗/下划线层，Helix 随主题应用即可（`helix.toml` 自带），Neovim 跑一次 `extras/cvd-editor-styles/install.sh`（细节见[它的 README](./extras/cvd-editor-styles/)）。其它编辑器的等价配置：Keyword 加粗，ErrorMsg 加粗+下划线。

## 壁纸来源 / Wallpaper credits

壁纸来自 [Wallhaven](https://wallhaven.cc)（general 分类），版权归各自作者所有：

| 文件 | 来源 |
|---|---|
| `1-ember-forest.jpg` | [wallhaven.cc/w/4d22m3](https://wallhaven.cc/w/4d22m3) |
| `2-golden-valley.jpg` | [wallhaven.cc/w/j567dq](https://wallhaven.cc/w/j567dq) |
| `3-hazy-dawn.jpg` | [wallhaven.cc/w/jxj8ep](https://wallhaven.cc/w/jxj8ep)（PNG 转存 JPG） |
| `4-ember-sun.jpg` | [wallhaven.cc/w/4o32m7](https://wallhaven.cc/w/4o32m7) |

## License

- 调色板、脚本、预览图：[MIT](./LICENSE)
- 壁纸：版权归原作所有，仅供主题预览使用，请勿单独分发
