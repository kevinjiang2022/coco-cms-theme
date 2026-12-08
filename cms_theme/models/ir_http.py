# -*- coding: utf-8 -*-
from odoo import models

from .theme_registry import THEME_REGISTRY


class IrHttp(models.AbstractModel):
    _inherit = "ir.http"

    def session_info(self):
        info = super().session_info()
        # 前端 THEME_META 单一事实源注入（v5.3 REQ-04）
        info["qj_theme_meta"] = THEME_REGISTRY
        return info