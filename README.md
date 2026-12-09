# 合同宝主题工作室 · Contract Theme Studio

**Five-theme backend theme suite for Odoo 18** — a single install gives your whole
back-office five complete, accessibility-audited visual identities, each with light
and dark modes, three density levels, adjustable radius / font scale / brand accent,
and a live Theme Studio. Designed for contract, finance, supply chain, OA, CRM and
other B2B systems that need a modern, clean and minimalist interface.

> Odoo 18 后端五主题套件：一次安装即获得五套完整、经过无障碍审计的视觉身份，
> 每套含明暗双模式、三档密度、圆角 / 字号 / 品牌主色可调，并附带实时主题工作室。
> 通用适用于合同、财务、供应链、OA、CRM 等 B 端管理系统，风格现代、清新、简约。

---

## Themes · 五主题

| Theme | 中文 | Character |
|-------|------|-----------|
| **Celadon** | 青瓷 | Warm paper + celadon green, the factory default · 暖纸青瓷（出厂默认） |
| **Meridian** | 子午 | Cool slate + electric blue, dense and technical · 冷灰电蓝，致密技术感 |
| **Blanc** | 皓白 | Bright neutral minimalism · 明亮中性极简 |
| **Consul** | 领事 | Deep navy + brass, formal and authoritative · 深藏青黄铜，庄重权威 |
| **Sovereign** | 御金 | Charcoal + gold, premium dark-first · 炭金高级，暗色优先 |

## Features · 特性

- **Dual-track architecture** — compile-time SCSS baseline + runtime CSS-token layer
  (`body[data-qj-theme][data-qj-mode][data-qj-density]`); switches apply instantly, no reload.
- **Theme Studio** — systray dialog: pick a theme, light/dark, density, radius (0–16),
  font scale (90–115%), brand accent (presets + custom hex), reset, and export design tokens as JSON.
- **Per-user preferences** — stored server-side per user, synced across devices; falls back to localStorage.
- **Accessibility-audited** — 140 contrast samples, minimum 4.65:1 (zero below WCAG AA 4.5:1);
  chart palettes separable by ΔE ≥ 15 in every theme/mode combination.
- **Themed login & portal** — front-end pages inherit the active theme.
- **Zero base intrusion** — depends only on `web`; no core overrides, no remote dependencies, system font stack.
- **Reduced-motion aware** and fully responsive (1400 / 1100 / 768 / 480 breakpoints).

## Install · 安装

1. Place the `cms_theme` folder into your Odoo 18 addons path.
2. Update the apps list, then install **合同宝主题工作室 · Contract Theme Studio**.
3. Open the Theme Studio from the systray (top-right) and pick a theme.

```bash
# upgrade after updating the module
./odoo-bin -u cms_theme -d <your_database> --stop-after-init
```

Requires **Odoo 18.0**. Depends only on `web`.

## License · 许可

**Odoo Proprietary License v1.0 (OPL-1)** — see [LICENSE](./LICENSE).
Use requires a valid purchased license (typically via the Odoo App Store).
Publishing, distributing, sublicensing, or selling copies of the Software is forbidden.

This repository is the official source mirror for the Odoo App Store listing.
Purchasing through the store grants the license, official updates, and support.

## Author · 作者

合同宝产品团队 / Contract Product · © 2026. All rights reserved.