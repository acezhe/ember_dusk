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
   - 全部颜色按 WCAG 2.1 公式逐个校验：正文对比 ≥7:1（AAA），点缀色 ≥3:1。校验脚本见 `tools/check_contrast.py`。
   - 阅读与校对研究普遍显示"深字浅底"准确率更高；散光人群在"亮字暗底"下会有光晕（halo）。深色主题因此刻意压低前景/背景亮度落差：暖棕黑底 `#2b2620`（非纯黑），暖米白字 `#f0e6d2`（非纯白），正文对比 12.1:1。
2. **眩光与亮度匹配**
   - 拒绝纯白/纯黑极端值；壁纸全部选低亮度暖调自然景，与 UI 亮度接近，瞳孔不在两者间反复适应。
3. **色相与调节负担**
   - 蓝/紫波长因纵向色差聚焦在视网膜前，饱和蓝紫不宜做正文。本主题的蓝 `#7e9cc4`、青 `#7aa6b2` 压成低饱和灰蓝灰青，只做次要点缀；主力点缀色是琥珀/橙/苔绿的暖系。
   - 整体调色遵循 Solarized 的方法论：低饱和、统一暖色温、在明度关系成套的前提下设计。
4. **昼夜节律（限定用途）**
   - 暖色调整体降低短波（~480nm，melanopsin 峰值）成分，对夜间褪黑素抑制更弱。诚实说明：这改善的是睡眠节律；蓝光过滤对视疲劳本身无明显益处（Cochrane 2023 综述）。
5. **注意力恢复理论（壁纸选法）**
   - Kaplan 的 ART 与 Berman et al. 2008 的实验表明自然景物照片能恢复定向注意力。四张壁纸（暮色秋林 / 金色落叶松山谷 / 雾晨原野 / 余烬日光）均为低亮度暖调自然景。
6. **色觉缺陷适配（CVD）**
   - 红绿色弱约占男性 8%。每个语法角色的配对都在 Machado et al. 2009 模拟矩阵下用 CIEDE2000 逐对校验，v2 起按 protan（红色盲）最坏情况校准，详见下文[色觉缺陷适配](#色觉缺陷适配--color-vision-deficiency-cvd)专节。

### 对比度实测 / Measured contrast

| 用途 | 颜色 | 对比度 | 要求 |
|---|---|---|---|
| 正文 foreground | `#f0e6d2` | 12.10:1 | ≥7:1 ✓ |
| 亮正文 bright_foreground | `#fbf3e2` | 13.58:1 | ≥7:1 ✓ |
| 注释/次级文字 muted | `#8d8164` | 3.34:1 | ≥3:1 ✓（v2 略压暗，为拉开 protan 明度阶梯，见下节） |
| 关键字 bright_magenta | `#b36a92` | 3.85:1 | ≥3:1 ✓（另有加粗冗余） |
| 字符串 green | `#4f9f8f` | 4.77:1 | ≥3:1 ✓ |
| 数字 orange | `#e2973f` | 6.23:1 | ≥3:1 ✓ |
| 标识符 bright_cyan | `#b9d2da` | 9.49:1 | ≥3:1 ✓ |
| 函数/语句 blue | `#7e9cc4` | 5.31:1 | ≥3:1 ✓ |
| 常量/类型 bright_yellow / yellow | `#ecd9a4` / `#dfbe72` | 10.73 / 8.39:1 | ≥3:1 ✓ |
| 错误 bright_red | `#f39b85` | 7.02:1 | ≥3:1 ✓（另有加粗+下划线冗余） |

编码配色由 Omarchy 从同一份 `colors.toml` 渲染到 Neovim（aether）、VS Code、Helix、终端 ANSI 等，语法色映射见上表。

### 色觉缺陷适配 / Color-vision deficiency (CVD)

红绿色弱（男性约 8%，以 protan/deutan 最常见）眼中，红→深橄榄、绿→暗卡其，红绿对立信息塌缩，只剩**明度**与**蓝黄轴**两个通道可用。本主题的校验方法：用 Machado, Oliveira & Fernandes 2009（IEEE TVCG）的生理模拟矩阵把 17 个语法色投影到色觉缺陷视角，再以 CIEDE2000 计算任意两色的感知距离（工具：`tools/cvd_check.py`）。v2 调色板按 protan 1.0（完全红色盲，最坏情况）校准，四条设计规则：

1. **明度阶梯**：protan 视角下各语法角色的 L\* 为——关键字 51 → 注释 54 → 危险红 61 → 字符串 62（色相另分离）→ 数字 64 → 函数蓝 65 → 错误 68 → diff 新增 75 → 类型 76 → 内置函数 81 → 参数 84 → 常量 86。高频共现的角色对（类型/数字、关键字/函数、参数/函数）明度差 ≥7。
2. **字符串与 diff 新增移出红绿混淆区**：v1 的草绿在 protan 眼里与金黄几乎重合（ΔE 1.9，类型 vs 字符串）。v2 改用蓝青系 teal——落在幸存的蓝黄轴上，protan 下靠色相+明度双重分离，正常视觉下与金色类型的区分度反而从 ΔE 16.7 提升到 33.1。
3. **非颜色冗余**：关键字加粗+斜体、注释斜体、错误加粗+下划线——写在主题自带的 `neovim.lua` / `helix.toml` 里（见[校验](#校验--verify)）。色相失效时仍有字重/下划线作为第二通道。
4. **蓝蓝灰族保持原位**：蓝黄轴对红绿色弱完全幸存，函数/参数的蓝系不需让位。

实测对比（protan 1.0，CIEDE2000，只列 v1 最差的角色对）：

| 语法角色对 | v1 | v2 |
|---|---|---|
| 常量 vs diff 新增 bright_yellow / bright_green | 1.4 | >12 |
| 类型 vs 字符串 yellow / green | 1.9 | >30 |
| 注释 vs 危险红 muted / red | 4.0 | 7.5（另有斜体冗余） |
| 注释 vs 错误 muted / bright_red | 5.2 | 11.1 |
| 字符串 vs 数字 green / orange | 5.1 | >13 |
| 类型 vs 数字 yellow / orange | 6.2 | 9.8 |
| 关键字 vs 函数 bright_magenta / blue | 8.1 | >13（另有加粗冗余） |
| 正文 vs 参数 foreground / bright_cyan | 8.6 | >13 |

诚实说明（局限）：

- 校准依据是作者本人的 arealme 色觉测试（红低于 7%、绿 15%、蓝 85%，接近完全红色盲），按 Machado protan 1.0 最坏情况设计——比作者实际状况更严苛。
- 极端 deutan 1.0（绿色盲）模拟下「字符串 vs 关键字」ΔE 4.7 仍偏弱（关键字有加粗冗余补偿）；典型 deutan 0.6 下所有高频语法对 ≥8。tritan 极罕见，未特调。
- 为兼顾正常视觉，v2 未把任意两色的正常 ΔE 拉满：青 `#7aa6b2` 与蓝 `#7e9cc4` 在正常视觉下 ΔE 9.8，但两者分别作 Special 与函数色，极少相邻出现。

## 安装 / Install

```bash
omarchy theme install https://github.com/acezhe/ember_dusk
omarchy theme set "Ember Dusk"
```

若通过 `omarchy theme install`（git 克隆）安装，请补一步让 Neovim 的 CVD 样式存活：Omarchy 出于安全会丢弃克隆主题里的 `*.lua`，主题目录中的 `neovim.lua` 本会被无视。仓库自带的 hook 在每次 theme set 后把它重新应用：

```bash
cp ~/.config/omarchy/themes/ember-dusk/hooks/theme-set.d/* ~/.config/omarchy/hooks/theme-set.d/
```

（跳过也无害：调色板照常全局生效，只是 Neovim 失去加粗/下划线冗余通道。Helix 无需 hook——`helix.toml` 不在丢弃名单里。）

主题会应用到 Omarchy 管理的全部应用（终端、Hyprland 边框、fcitx5 候选框、btop、Neovim、VS Code、Helix、Qt、浏览器色条、shell 提示符等）。

有一个默认行为值得覆盖：shell 官方模板把 Super+Space 菜单 / 程序启动器卡片的描边设成了**前景色**，而窗口边框、浮层、通知用的是主题 **accent** 边框，两者不一致。跑一次小工具对齐（写入机器级覆盖文件 `~/.config/omarchy/shell.toml`，逐键合并、保存即热加载、换主题/重装主题都不丢，重复执行无副作用）：

```bash
python3 tools/fix_menu_border.py          # 只对齐卡片描边
python3 tools/fix_menu_border.py --with-selected   # 连选中行描边一起对齐
```

## 文件结构 / Layout

```
ember_dusk/
├── colors.toml             # 调色板（唯一的颜色来源，所有应用配色由它生成）
├── neovim.lua              # Neovim 主题 spec：调色板 + CVD 样式（关键字加粗、错误加粗+下划线）
├── helix.toml              # Helix 主题：同一套调色板 + CVD modifiers
├── hooks/theme-set.d/      # git 安装兜底：theme set 后重新应用 neovim.lua
├── backgrounds/            # 4 张壁纸，1-*.jpg 为默认壁纸
├── preview.png             # omarchy agent look theme 生成预览（布局示意）
├── preview-desktop.jpg     # 真实桌面实拍（2880×1800，Neovim + btop）
├── tools/check_contrast.py # WCAG 对比度校验脚本
├── tools/cvd_check.py      # 色觉缺陷可分辨度校验（Machado 模拟 + CIEDE2000）
└── tools/fix_menu_border.py # 把菜单/启动器描边对齐到主题边框
```

> **主题自带编辑器配置的原理。** `omarchy theme set` 会用官方模板从 `colors.toml` 渲染各编辑器配置——**除非主题自带同名文件**，此时自带版本获胜、模板跳过。`neovim.lua`（aether `styles` + `on_highlights`）与 `helix.toml`（加粗关键字、加粗+下划线错误）就是这样把 CVD 非颜色冗余送进编辑器的——官方模板只搬运颜色，表达不了样式。两个注意点：(1) 自带文件里颜色是硬编码的，改了 `colors.toml` 需同步这两个文件；(2) Omarchy 对 *git 克隆* 的主题会丢弃 `*.lua`，[安装](#安装--install)一节的 hook 就是为此兜底。

## 登录 / 锁屏 / 开机画面 / Boot, Login, Lock

这些画面**自动跟随 `colors.toml`，主题无需（也不应）额外提供文件**：

- **锁屏**（omarchy-shell）：锁屏底色、文字、错误色、边框高亮分别取自 `background` / `foreground` / `red` / `accent`，壁纸即主题的 `backgrounds/1-*.jpg`。由 `omarchy theme set` 渲染进主题目录的 `shell.toml` 提供。
- **登录屏 / 开机 splash / 关机 splash**：由 `omarchy-theme-set-splash` 从 `colors.toml` 取 `background` / `foreground` / `accent` / `red` 四色写入系统（`/var/lib/omarchy/login/colors` 与 ESP 凭据），Ember Dusk 即 `#2b2620` / `#f0e6d2` / `#d9a870` / `#e68770`。若想四色独立于桌面配色，可在 `colors.toml` 加 `splash_*` 键覆盖（本主题刻意不加，保持一致）。

## 校验 / Verify

```bash
python3 tools/check_contrast.py colors.toml   # 19 项对比度检查
python3 tools/cvd_check.py colors.toml        # protan 1.0/0.85 可分辨度逐对检查（SIMS 改 ('deutan',1.0) 测绿色盲）
omarchy agent look theme ~/.config/omarchy/themes/ember-dusk   # 官方主题预览与校验
```

CVD 非颜色冗余**随主题本体交付**——`neovim.lua` 里的 aether `styles`/`on_highlights` 与 `helix.toml` 里对应的 `modifiers`，应用主题即生效（git 安装用户记得跑[安装](#安装--install)一节的 hook）。其它编辑器的等价配置：Keyword 加粗，ErrorMsg 加粗+下划线。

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
