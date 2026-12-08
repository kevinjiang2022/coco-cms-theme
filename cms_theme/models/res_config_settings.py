# -*- coding: utf-8 -*-
from odoo import fields, models

from .theme_registry import THEME_SELECTION


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    cms_theme_default_theme = fields.Selection(
        THEME_SELECTION,
        string="出厂默认主题", config_parameter="cms_theme.default_theme",
        default="celadon",
    )
    cms_theme_default_mode = fields.Selection(
        [("light", "浅色"), ("dark", "深色")],
        string="出厂默认模式", config_parameter="cms_theme.default_mode",
        default="light",
    )