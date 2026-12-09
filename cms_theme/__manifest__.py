# -*- coding: utf-8 -*-
{
    "name": "合同宝主题工作室 · Contract Theme Studio",
    "version": "18.0.1.0.0",
    "license": "OPL-1",
    "category": "Theme",
    "summary": "通用 B 端现代清新简约主题 × 明暗孪生 / Modern minimalist B2B themes with light-dark modes",
    "description": """
合同宝主题工作室 · Contract Theme Studio
====================================
Five commercial backend themes for Odoo 18, each with light/dark twin modes.
A modern, clean and minimalist visual system for contract, finance, supply chain,
OA, CRM and other B2B applications. Runtime switching, per-user persistence,
white-label friendly and zero core intrusion.

五套商业级 Odoo 18 后端主题，每套均含浅色 / 深色孪生模式。
通用适用于合同、财务、供应链、OA、CRM 等 B 端管理系统，
风格现代、清新、简约，支持运行时切换、按用户持久化、白标定制，并零侵入 Odoo 基座。

Themes / 主题：
* Celadon 青瓷 — warm paper + celadon green / 纸墨青绿 + 金印
* Meridian 子午 — cool slate + electric blue / 钢青 + 冷瓷灰
* Blanc 皓白 — pure white + graphite / 纯白石墨 + 朱砂印
* Consul 领事 — deep navy + burgundy / 藏青银灰 + 绛红
* Sovereign 御金 — warm black + gilded gold / 暖黑鎏金 + 香槟文字

Theme Studio controls / 主题工作室：
Light/dark mode, comfortable/compact density, radius 0–16px,
font scale 90–115%, brand accent presets/custom color, reset and JSON token export.
明暗模式、舒适 / 紧凑密度、圆角、字号、品牌主色、重置与 JSON 令牌导出均可运行时调整。

Compatibility / 兼容性：
Odoo 18.0 Community / Enterprise; depends only on web; system fonts only.
Requires a valid OPL-1 license.
""",
    "author": "合同宝产品团队 / Contract Product",
    "depends": ["web"],
    "data": [
        "security/cms_theme_security.xml",
        "security/ir.model.access.csv",
        "views/res_config_settings_views.xml",
        "views/login_templates.xml",
    ],
    "assets": {
        "web._assets_primary_variables": [
            "cms_theme/static/src/scss/primary_overrides.scss",
        ],
        "web.assets_frontend": [
            "cms_theme/static/src/scss/tokens.scss",
            "cms_theme/static/src/scss/login.scss",
        ],
        "web.assets_backend": [
            "cms_theme/static/src/scss/tokens.scss",
            "cms_theme/static/src/scss/odoo_overrides.scss",
            "cms_theme/static/src/scss/studio.scss",
            "cms_theme/static/src/js/theme_service.js",
            "cms_theme/static/src/js/theme_studio.js",
            "cms_theme/static/src/js/systray.js",
            "cms_theme/static/src/xml/theme_studio.xml",
        ],
    },
    "images": ["static/description/banner.png"],
    "price": 68.8,
    "currency": "EUR",
    "installable": True,
    "application": False,
    "auto_install": False,
}