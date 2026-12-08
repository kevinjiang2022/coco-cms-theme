# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged

from ..models.theme_registry import THEME_REGISTRY, THEME_SELECTION


@tagged("post_install", "-at_install")
class TestThemePreference(TransactionCase):
    def test_get_my_default(self):
        vals = self.env["cms.theme.preference"].get_my()
        self.assertEqual(vals["theme"], "celadon")
        self.assertEqual(vals["mode"], "light")
        self.assertEqual(vals["radius"], 10)

    def test_set_my_roundtrip(self):
        Pref = self.env["cms.theme.preference"]
        out = Pref.set_my({
            "theme": "sovereign", "mode": "dark", "density": "compact",
            "radius": 8, "accent": "#d4af37", "font_scale": 105,
        })
        self.assertEqual(out["theme"], "sovereign")
        self.assertEqual(out["mode"], "dark")
        self.assertEqual(out["accent"], "#d4af37")
        self.assertEqual(Pref.search_count([("user_id", "=", self.env.uid)]), 1)
        again = Pref.set_my({"radius": 99, "accent": "javascript:alert(1)", "theme": "nope"})
        self.assertEqual(again["radius"], 16)
        self.assertEqual(again["accent"], "#d4af37")
        self.assertEqual(again["theme"], "sovereign")
        self.assertEqual(Pref.search_count([("user_id", "=", self.env.uid)]), 1)

    def test_factory_default_param(self):
        self.env["ir.config_parameter"].sudo().set_param("cms_theme.default_theme", "blanc")
        self.env["cms.theme.preference"].search([("user_id", "=", self.env.uid)]).unlink()
        vals = self.env["cms.theme.preference"].get_my()
        self.assertEqual(vals["theme"], "blanc")

    def test_other_user_isolated(self):
        Pref = self.env["cms.theme.preference"]
        Pref.set_my({"theme": "consul"})
        other = self.env["res.users"].create({"name": "Theme Other", "login": "theme_other"})
        vals = Pref.with_user(other).get_my()
        self.assertEqual(vals["theme"], "celadon")
        self.assertEqual(Pref.with_user(other).search_count([]), 0)

    def test_registry_single_source(self):
        # REQ-04：选择字段与设置页均由注册表派生，禁止第二份主题清单
        pref_sel = self.env["cms.theme.preference"]._fields["theme"].selection
        self.assertEqual(pref_sel, THEME_SELECTION)
        settings_sel = self.env["res.config.settings"]._fields["cms_theme_default_theme"].selection
        self.assertEqual(settings_sel, THEME_SELECTION)
        self.assertEqual([k for k, _ in THEME_SELECTION], list(THEME_REGISTRY))
        for key, meta in THEME_REGISTRY.items():
            for field in ("label", "tag", "chip", "sub", "swatches", "presets", "shape"):
                self.assertIn(field, meta, f"{key} 缺元数据 {field}")
            self.assertEqual(len(meta["swatches"]), 4)
            self.assertEqual(len(meta["presets"]), 4)