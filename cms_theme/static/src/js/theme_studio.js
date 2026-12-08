import { Component, useState, onWillUnmount } from "@odoo/owl";
import { Dialog } from "@web/core/dialog/dialog";
import { useService } from "@web/core/utils/hooks";
import { THEME_META } from "./theme_service";

const TOKEN_NAMES = [
    "--qj-bg", "--qj-surface", "--qj-surface2", "--qj-fg", "--qj-muted", "--qj-border",
    "--qj-primary", "--qj-on-primary", "--qj-primary-soft", "--qj-accent",
    "--qj-success", "--qj-warning", "--qj-danger", "--qj-info",
    "--qj-navbar", "--qj-nav-fg", "--qj-nav-muted",
    "--qj-chart-1", "--qj-chart-2", "--qj-chart-3", "--qj-chart-4", "--qj-chart-5", "--qj-chart-6",
    "--qj-radius", "--qj-row-pad", "--qj-font-scale",
    "--qj-space-scale", "--qj-border-strong",
];

export class ThemeStudio extends Component {
    static template = "cms_theme.ThemeStudio";
    static components = { Dialog };
    static props = { close: Function };

    setup() {
        this.theme = useService("qj_theme");
        this.themes = Object.entries(THEME_META).map(([id, m]) => ({ id, ...m }));
        this.state = useState({ ...this.theme.state });
        onWillUnmount(this.theme.subscribe((s) => Object.assign(this.state, s)));
    }

    get meta() {
        return THEME_META[this.state.theme] || { presets: [], shape: {} };
    }

    get presets() {
        return this.meta.presets || [];
    }

    get hasThemes() {
        return this.themes.length > 0;
    }

    pick(id) {
        this.theme.pickTheme(id);
    }

    setMode(mode) {
        this.theme.set({ mode });
    }

    setDensity(density) {
        this.theme.set({ density });
    }

    onRadius(ev) {
        this.theme.set({ radius: parseInt(ev.target.value, 10) });
    }

    onFont(ev) {
        this.theme.set({ font_scale: parseInt(ev.target.value, 10) });
    }

    setAccent(accent) {
        this.theme.set({ accent });
    }

    onColor(ev) {
        this.theme.set({ accent: ev.target.value });
    }

    clearAccent() {
        this.theme.set({ accent: "" });
    }

    reset() {
        this.theme.reset();
    }

    exportTokens() {
        const cs = getComputedStyle(document.body);
        const tokens = {};
        for (const name of TOKEN_NAMES) {
            tokens[name] = cs.getPropertyValue(name).trim();
        }
        const payload = {
            theme: this.state.theme,
            mode: this.state.mode,
            preference: { ...this.state },
            tokens,
        };
        const blob = new Blob([JSON.stringify(payload, null, 2)], { type: "application/json" });
        const a = document.createElement("a");
        a.href = URL.createObjectURL(blob);
        a.download = `qj-theme-${this.state.theme}-${this.state.mode}.json`;
        a.click();
        setTimeout(() => URL.revokeObjectURL(a.href), 1000);
    }
}