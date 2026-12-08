# -*- coding: utf-8 -*-
"""主题注册表：唯一 Python 事实源（v5.3 REQ-04）。

新增主题只需两处：本注册表 + tokens.scss 的 body[data-qj-theme=...] 令牌块。
Selection、设置页选项、前端 THEME_META（经 session_info 注入）均由此派生。
"""

THEME_REGISTRY = {
    "celadon": {
        "label": "Celadon 青瓷", "tag": "CELADON", "chip": "#5fbfa6",
        "sub": "纸墨青绿 · 法务气质 · 浅色优先",
        "swatches": ["#f5f3ec", "#2e7d6b", "#a9853c", "#20332c"],
        "presets": ["#2e7d6b", "#3e6e8e", "#7a6a3f", "#8a5a44"],
        "shape": {"radius": 10, "density": "comfortable", "mode": "light"},
    },
    "meridian": {
        "label": "Meridian 子午", "tag": "MERIDIAN", "chip": "#7ba7d7",
        "sub": "钢青冷瓷 · 数据致密 · 浅色优先",
        "swatches": ["#f2f4f7", "#1f5a96", "#b45309", "#16222e"],
        "presets": ["#1f5a96", "#3d5a80", "#22626e", "#8a5a2b"],
        "shape": {"radius": 6, "density": "compact", "mode": "light"},
    },
    "blanc": {
        "label": "Blanc 皓白", "tag": "BLANC", "chip": "#a8a29e",
        "sub": "净白石墨 · 朱砂印 · 白标首选",
        "swatches": ["#ffffff", "#1c1917", "#c2410c", "#f5f5f4"],
        "presets": ["#1c1917", "#c2410c", "#1d4ed8", "#15803d"],
        "shape": {"radius": 2, "density": "comfortable", "mode": "light"},
    },
    "consul": {
        "label": "Consul 领事", "tag": "CONSUL", "chip": "#5b7fa6",
        "sub": "藏青银灰 · 商务正统 · 浅色优先",
        "swatches": ["#f5f7fa", "#1f3a5f", "#8c2f39", "#12233a"],
        "presets": ["#1f3a5f", "#12233a", "#8c2f39", "#33628f"],
        "shape": {"radius": 4, "density": "comfortable", "mode": "light"},
    },
    "sovereign": {
        "label": "Sovereign 御金", "tag": "SOVEREIGN", "chip": "#d4af37", "vip": True,
        "sub": "黑金夜宴 · 鎏金衬线 · 深色优先 · 尊享旗舰",
        "swatches": ["#0d0b08", "#d4af37", "#e8c86a", "#f2e9d8"],
        "presets": ["#d4af37", "#e8c86a", "#8a6d1f", "#b3a179"],
        "shape": {"radius": 8, "density": "comfortable", "mode": "dark"},
    },
}

THEMES = list(THEME_REGISTRY)
THEME_SELECTION = [(key, meta["label"]) for key, meta in THEME_REGISTRY.items()]