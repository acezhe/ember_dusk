# Ember Dusk · 琥珀暮色

**A warm dark theme for [Omarchy](https://omarchy.org), designed with evidence-based eye-care principles — 以护眼理论为依据的暖深色 Omarchy 主题。**

![preview](./preview.png)

`preview.png` 是 `omarchy agent look theme` 生成的布局示意（元素摆位为工具示意，非真实桌面）。
下面是真实桌面实拍 / Real desktop screenshot（2880×1800，Neovim + btop，未修饰直出）：

![real desktop](./preview-desktop.jpg)

## 理论依据 / Design rationale

本主题的每一处取色都有可检验的依据，按证据强度排序：

1. **对比度与极性（证据最硬）**
   - 全部颜色按 WCAG 2.1 公式逐个校验：正文对比 ≥7:1（AAA），点缀色 ≥3:1。校验脚本见 `tools/check_contrast.py`。
   - 阅读与校对研究普遍显示"深字浅底"准确率更高；散光人群在"亮字暗底"下会有光晕（halo）。深色主题因此刻意压低前景/背景亮度落差：暖棕黑底 `#2b2620`（非纯黑），暖米白字 `#f0e6d2`（非纯白），正文对比 12.1:1。
2. **眩光与亮度匹配**
   - 拒绝纯白/纯黑极端值；壁纸全部选低亮度暖调自然景，壁纸与 UI 亮度接近，瞳孔不在两者间反复适应。
3. **色相与调节负担**
   - 蓝/紫波长因纵向色差聚焦在视网膜前，饱和蓝紫不宜做正文。本主题的蓝 `#7e9cc4`、青 `#8fb6a8` 压成低饱和灰蓝灰青，只做次要点缀；主力点缀色是琥珀/橙/苔绿的暖系。
   - 整体调色遵循 Solarized 的方法论：低饱和、统一暖色温、在明度关系成套的前提下设计。
4. **昼夜节律（限定用途）**
   - 暖色调整体降低短波（~480nm，melanopsin 峰值）成分，对夜间褪黑素抑制更弱。诚实说明：这改善的是睡眠节律；蓝光过滤对视疲劳本身无明显益处（Cochrane 2023 综述）。
5. **注意力恢复理论（壁纸选法）**
   - Kaplan 的 ART 与 Berman et al. 2008 的实验表明自然景物照片能恢复定向注意力。四张壁纸（暮色秋林 / 金色落叶松山谷 / 雾晨原野 / 余烬日光）均为低亮度暖调自然景。

### 对比度实测 / Measured contrast

| 用途 | 颜色 | 对比度 | 要求 |
|---|---|---|---|
| 正文 foreground | `#f0e6d2` | 12.10:1 | ≥7:1 ✓ |
| 亮正文 bright_foreground | `#fbf3e2` | 13.58:1 | ≥7:1 ✓ |
| 注释/次级文字 muted | `#94886f` | 4.29:1 | ≥3:1 ✓（注释是代码中篇幅最大的文字，刻意高于 3:1 下限） |
| 关键字 bright_magenta | `#dba0bd` | 6.98:1 | ≥3:1 ✓ |
| 字符串 green | `#a3b46a` | 6.63:1 | ≥3:1 ✓ |
| 数字 orange | `#e29a4c` | 6.40:1 | ≥3:1 ✓ |
| 标识符 bright_cyan | `#a8ccc0` | 8.61:1 | ≥3:1 ✓ |
| 函数/语句 blue | `#7e9cc4` | 5.31:1 | ≥3:1 ✓ |
| 常量/类型 bright_yellow / yellow | `#e6c88c` / `#d9b36c` | 9.28 / 7.58:1 | ≥3:1 ✓ |
| 错误 bright_red | `#e5897a` | 5.85:1 | ≥3:1 ✓ |

编码配色由 Omarchy 从同一份 `colors.toml` 渲染到 Neovim（aether）、VS Code、Helix、终端 ANSI 等，语法色映射见上表。

## 安装 / Install

```bash
omarchy theme install https://github.com/<你的用户名>/ember-dusk
omarchy theme set "Ember Dusk"
```

主题会应用到 Omarchy 管理的全部应用（终端、Hyprland 边框、fcitx5 候选框、btop、Neovim、VS Code、Helix、Qt、浏览器色条、shell 提示符等）。

## 文件结构 / Layout

```
ember-dusk/
├── colors.toml        # 调色板（唯一的颜色来源，所有应用配色由它生成）
├── backgrounds/       # 4 张壁纸，1-*.jpg 为默认壁纸
├── preview.png        # omarchy agent look theme 生成预览（布局示意）
├── preview-desktop.jpg # 真实桌面实拍（2880×1800，Neovim + btop）
└── tools/check_contrast.py   # WCAG 对比度校验脚本
```

> 本仓库刻意不包含 `neovim.lua`、`vscode.json`、终端配置等文件——Omarchy 从克隆的主题中会丢弃这些并从 `colors.toml` 重新生成。

## 校验 / Verify

```bash
python3 tools/check_contrast.py colors.toml   # 19 项对比度检查
omarchy agent look theme ~/.config/omarchy/themes/ember-dusk   # 官方主题预览与校验
```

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
