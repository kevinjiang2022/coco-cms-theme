# -*- coding: utf-8 -*-
import re

from odoo import api, fields, models

from .theme_registry import THEMES, THEME_SELECTION

MODES = ["light", "dark"]
DENSITIES = ["comfortable", "compact"]
ACCENT_RE = re.compile(r"^#[0-9a-fA-F]{6}$")


class CmsThemePreference(models.Model):
    _name = "cms.theme.preference"
    _description = "用户主题偏好"
    _rec_name = "user_id"

    user_id = fields.Many2one(
        "res.users", required=True, ondelete="cascade",
        default=lambda self: self.env.user, index=True,
    )
    theme = fields.Selection(
        THEME_SELECTION, required=True, default="celadon",
    )
    mode = fields.Selection(
        [("light", "浅色"), ("dark", "深色")], required=True, default="light",
    )
    density = fields.Selection(
        [("comfortable", "舒适"), ("compact", "紧凑")],
        required=True, default="comfortable",
    )
    radius = fields.Integer(default=10, required=True)
    accent = fields.Char(default="", help="空值=主题默认主色；否则为自定义品牌主色")
    font_scale = fields.Integer(default=100, required=True)

    _sql_constraints = [
        ("user_uniq", "unique(user_id)", "每个用户仅一条主题偏好"),
    ]

    @api.model
    def get_my(self):
        pref = self.search([("user_id", "=", self.env.uid)], limit=1)
        if not pref:
            icp = self.env["ir.config_parameter"].sudo()
            theme = icp.get_param("cms_theme.default_theme", "celadon")
            mode = icp.get_param("cms_theme.default_mode", "light")
            if theme not in THEMES:
                theme = "celadon"
            if mode not in MODES:
                mode = "light"
            return {"theme": theme, "mode": mode, "density": "comfortable",
                    "radius": 10, "accent": "", "font_scale": 100}
        return {
            "theme": pref.theme, "mode": pref.mode, "density": pref.density,
            "radius": pref.radius, "accent": pref.accent or "",
            "font_scale": pref.font_scale,
        }

    @api.model
    def set_my(self, vals):
        clean = {}
        if vals.get("theme") in THEMES:
            clean["theme"] = vals["theme"]
        if vals.get("mode") in MODES:
            clean["mode"] = vals["mode"]
        if vals.get("density") in DENSITIES:
            clean["density"] = vals["density"]
        if isinstance(vals.get("radius"), int):
            clean["radius"] = max(0, min(16, vals["radius"]))
        if isinstance(vals.get("font_scale"), int):
            clean["font_scale"] = max(90, min(115, vals["font_scale"]))
        accent = vals.get("accent", "")
        if accent == "" or (isinstance(accent, str) and ACCENT_RE.match(accent)):
            clean["accent"] = accent
        pref = self.search([("user_id", "=", self.env.uid)], limit=1)
        if pref:
            pref.write(clean)
        else:
            clean["user_id"] = self.env.uid
            pref = self.create(clean)
        return pref.get_my()