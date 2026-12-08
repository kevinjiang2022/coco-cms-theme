# -*- coding: utf-8 -*-
{
    "name": "玩码主题工作室 · Wanma Theme Studio",
    "version": "18.0.1.0.0",
    "license": "OPL-1",
    "category": "Theme",
    "summary": "五套商业级后端主题（青瓷/子午/皓白/领事/御金）× 明暗孪生，运行时切换、白标友好、零侵入基座",
    "description": """
Wanma Theme Studio — five commercial backend skins for Odoo 18
=================================================================
* Celadon 青瓷：纸墨青绿 + 金印，法务文书气质
* Meridian 子午：钢青 + 冷瓷灰 + 等宽数字，数据致密
* Blanc 皓白：纯白石墨 + 朱砂印，白标 / OEM 首选
* Consul 领事：藏青银灰 + 绛红，商务正统
* Sovereign 御金：暖黑鎏金 + 香槟文字，SVIP 尊享旗舰（深色优先）

每套主题含浅色 / 深色孪生模式；圆角、列表密度、品牌主色、字号缩放运行时可调；
偏好按用户持久化。编译期变量层 + 运行时令牌层双轨实现，不修改 Odoo 基座任何文件。
""",
    "author": "Wanma Product",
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
    "price": 249,
    "currency": "USD",
    "installable": True,
    "application": False,
    "auto_install": False,
}