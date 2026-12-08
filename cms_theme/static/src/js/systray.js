import { registry } from "@web/core/registry";
import { Component, useState, onWillUnmount } from "@odoo/owl";
import { useService } from "@web/core/utils/hooks";
import { THEME_META } from "./theme_service";
import { ThemeStudio } from "./theme_studio";

class ThemeSystray extends Component {
    static template = "cms_theme.Systray";
    static props = {};

    setup() {
        this.dialog = useService("dialog");
        this.theme = useService("qj_theme");
        this.local = useState({ ...this.theme.state });
        onWillUnmount(this.theme.subscribe((s) => Object.assign(this.local, s)));
    }

    get meta() {
        return THEME_META[this.local.theme] || { label: "主题", tag: "THEME" };
    }

    open() {
        this.dialog.add(ThemeStudio, {});
    }
}

registry.category("systray").add("cms_theme.systray", { Component: ThemeSystray }, { sequence: 5 });