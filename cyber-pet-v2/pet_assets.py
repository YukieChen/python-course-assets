"""Cyber-Pet v2 精簡透明素材與顯示薄層（硬性上限 100 行，零遊戲邏輯）。"""

from base64 import b64encode
from html import escape
from pathlib import Path

RAW_BASE_URL = (
    "https://raw.githubusercontent.com/YukieChen/python-course-assets/main/cyber-pet-v2/images"
)
LOCAL_IMAGES_DIR = Path(__file__).resolve().parent.parent / "Cyber-Pet" / "assets" / "images"

# 階段與情緒對應之實際圖檔（全部位於 Cyber-Pet/assets/images/）
SPRITE_FILES = {
    "egg": "growth_egg.png",
    "hatchling": "growth_hatchling.png",
    "juvenile": "growth_juvenile.png",
    "tween": "growth_tween.png",
    "partner": "growth_partner.png",
    "happy": "happy.png",
    "normal": "normal.png",
    "sad": "sad.png",
    "poop": "poop.png",
}

MOOD_STYLES = {
    "happy": ("開心", "#3c8c5e", "#e8f5ee"),
    "normal": ("平靜", "#5c7a96", "#edf2f7"),
    "sad": ("難過", "#a94442", "#f9ecec"),
}

SFX_DATA_URIS = {}


def _resolve_image_src(filename: str) -> str:
    """優先轉為本地 base64 data URI（可離線匯出 HTML），否則回傳 GitHub raw URL。"""
    local_path = LOCAL_IMAGES_DIR / filename
    if local_path.is_file():
        encoded = b64encode(local_path.read_bytes()).decode("ascii")
        return f"data:image/png;base64,{encoded}"
    return f"{RAW_BASE_URL}/{filename}"


def sprite_html(stage: str = "egg", mood: str = "normal", width: int = 180) -> str:
    """回傳階段主圖（情緒色邊框）＋並排情緒小圖＋中文情緒徽章 HTML。"""
    filename = SPRITE_FILES.get(stage) or SPRITE_FILES.get(mood) or SPRITE_FILES["egg"]
    mood_label, border_color, badge_bg = MOOD_STYLES.get(mood, MOOD_STYLES["normal"])
    safe_width = max(48, min(int(width), 600))
    mood_width = max(48, safe_width // 2)
    main_img = (
        f'<img src="{_resolve_image_src(filename)}" alt="{escape(f"{stage} ({mood})")}" '
        f'width="{safe_width}" style="border-radius:16px;border:4px solid {border_color};" />'
    )
    mood_img = ""
    if mood in MOOD_STYLES and stage != mood:
        mood_img = (
            f'<img src="{_resolve_image_src(SPRITE_FILES[mood])}" alt="mood: {escape(mood)}" '
            f'width="{mood_width}" style="border-radius:12px;border:2px solid {border_color};" />'
        )
    return (
        f'<div data-stage="{escape(stage)}" data-mood="{escape(mood)}" '
        f'style="text-align:center;margin:8px auto;">'
        f'<div style="display:flex;justify-content:center;align-items:center;gap:10px;">'
        f'{main_img}{mood_img}</div>'
        f'<span style="display:inline-block;margin-top:6px;padding:2px 10px;'
        f'border-radius:999px;font-size:13px;background:{badge_bg};'
        f'color:{border_color};border:1px solid {border_color};">情緒：{mood_label}</span>'
        f'</div>'
    )


def sfx_html(event_name: str = "") -> str:
    """預留之靜音擴充介面；無對應音效時回傳空字串，不中斷課程流程。"""
    data_uri = SFX_DATA_URIS.get(event_name, "")
    if not data_uri:
        return ""
    return f'<audio autoplay src="{escape(data_uri)}"></audio>'


def render_html(html_str: str) -> None:
    """在 Notebook 渲染 HTML；純 Python 終端則安全退回 print。"""
    try:
        from IPython.display import HTML, display

        display(HTML(html_str))
    except ImportError:
        print(html_str)
