import { registry } from "@web/core/registry";
import { reactive } from "@odoo/owl";
import { session } from "@web/session";

const CACHE_KEY = "qj_theme_pref_v1";

// 单一事实源：服务端 theme_registry.py 经 session_info 注入（v5.3 REQ-04）。
// 缺失时降级为空 META：sanitize 回落 celadon，CSS 令牌仍独立生效。
export const THEME_META = session.qj_theme_meta || {};

const DEFAULT_STATE = {
    theme: "celadon", mode: "light", density: "comfortable",
    radius: 10, accent: "", font_scale: 100,
};

function luminance(hex) {
    const n = parseInt(hex.slice(1), 16);
    const chan = [(n >> 16) & 255, (n >> 8) & 255, n & 255].map((v) => {
        const c = v / 255;
        return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4);
    });
    return 0.2126 * chan[0] + 0.7152 * chan[1] + 0.0722 * chan[2];
}

const INK_L = luminance("#171310");

function contrast(l1, l2) {
    const [hi, lo] = l1 > l2 ? [l1, l2] : [l2, l1];
    return (hi + 0.05) / (lo + 0.05);
}

// 任意自定义主色下按钮文字必须 ≥4.5:1：白/暖黑都不达标时回退纯黑
function onPrimaryFor(hex) {
    const l = luminance(hex);
    if (contrast(1, l) >= 4.5) return "#ffffff";
    if (contrast(l, INK_L) >= 4.5) return "#171310";
    return "#000000";
}

function sanitize(raw) {
    const s = { ...DEFAULT_STATE };
    if (!raw || typeof raw !== "object") return s;
    if (THEME_META[raw.theme]) s.theme = raw.theme;
    if (raw.mode === "light" || raw.mode === "dark") s.mode = raw.mode;
    if (raw.density === "comfortable" || raw.density === "compact") s.density = raw.density;
    if (Number.isInteger(raw.radius)) s.radius = Math.max(0, Math.min(16, raw.radius));
    if (Number.isInteger(raw.font_scale)) s.font_scale = Math.max(90, Math.min(115, raw.font_scale));
    if (typeof raw.accent === "string" && /^#[0-9a-fA-F]{6}$/.test(raw.accent)) s.accent = raw.accent;
    return s;
}

function apply(state) {
    const b = document.body;
    b.dataset.qjTheme = state.theme;
    b.dataset.qjMode = state.mode;
    b.dataset.qjDensity = state.density;
    b.style.setProperty("--qj-radius", state.radius + "px");
    b.style.setProperty("--qj-font-scale", String(state.font_scale / 100));
    if (state.accent) {
        b.style.setProperty("--qj-primary", state.accent);
        b.style.setProperty("--qj-on-primary", onPrimaryFor(state.accent));
        b.style.setProperty("--qj-primary-soft", `color-mix(in srgb, ${state.accent} 12%, var(--qj-surface))`);
    } else {
        b.style.removeProperty("--qj-primary");
        b.style.removeProperty("--qj-on-primary");
        b.style.removeProperty("--qj-primary-soft");
    }
}

export const themeService = {
    dependencies: ["orm", "notification"],
    start(env, { orm, notification }) {
        let cached = null;
        try {
            cached = JSON.parse(localStorage.getItem(CACHE_KEY) || "null");
        } catch {
            cached = null;
        }
        const state = reactive(sanitize(cached));
        apply(state);
        const subs = new Set();
        const notify = () => subs.forEach((cb) => cb({ ...state }));
        let timer = null;
        const persist = () => {
            clearTimeout(timer);
            timer = setTimeout(() => {
                orm.call("cms.theme.preference", "set_my", [{ ...state }]).catch(() => {
                    notification.add("主题偏好已本地生效，服务器同步失败（稍后重试）", { type: "warning" });
                });
            }, 400);
        };
        orm.call("cms.theme.preference", "get_my", []).then((server) => {
            if (server && (!cached || JSON.stringify(server) !== JSON.stringify({ ...state }))) {
                Object.assign(state, sanitize(server));
                apply(state);
                notify();
            }
        }).catch(() => {});
        return {
            state,
            subscribe(cb) {
                subs.add(cb);
                return () => subs.delete(cb);
            },
            set(patch) {
                Object.assign(state, sanitize({ ...state, ...patch }));
                apply(state);
                notify();
                try {
                    localStorage.setItem(CACHE_KEY, JSON.stringify({ ...state }));
                } catch { /* 隐私模式等场景降级为仅会话内生效 */ }
                persist();
            },
            pickTheme(id) {
                const shape = (THEME_META[id] || {}).shape || {};
                this.set({
                    theme: id,
                    mode: shape.mode || DEFAULT_STATE.mode,
                    radius: Number.isInteger(shape.radius) ? shape.radius : DEFAULT_STATE.radius,
                    density: shape.density || DEFAULT_STATE.density,
                    accent: "",
                });
            },
            reset() {
                this.pickTheme(state.theme);
            },
        };
    },
};

registry.category("services").add("qj_theme", themeService);