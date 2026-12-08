"""مولّد تلقائياً — مكتبة cv2_gui لـ APL.

مكتبة cv2_gui للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cv2_gui، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CV2_GUI_FUNCS = {
    "كف_2_جوي_كف_2_جوي_إنشاء_بوتون_ماناجير": "cv2_gui.cv2_gui.create_button_manager",
    "كف_2_جوي_كف_2_جوي_إنشاء_بوتون_ماناجير_إنشاء_بوتون": "cv2_gui.cv2_gui.create_button_manager.create_button",
    "كف_2_جوي_كف_2_جوي_إنشاء_بوتون_ماناجير_بروسيس_يماجيس": "cv2_gui.cv2_gui.create_button_manager.process_images",
    "كف_2_جوي_كف_2_جوي_إنشاء_بوتون_ماناجير_حدّث": "cv2_gui.cv2_gui.create_button_manager.update",
    "كف_2_جوي_كف_2_جوي_إنشاء_بوتون_ماناجير_ماوس_رد_نداء": "cv2_gui.cv2_gui.create_button_manager.mouse_callback",
    "كف_2_جوي_كف_2_جوي_إنشاء_توجل_بوتون": "cv2_gui.cv2_gui.create_toggle_button",
    "كف_2_جوي_كف_2_جوي_إنشاء_توجل_بوتون_حدّث": "cv2_gui.cv2_gui.create_toggle_button.update",
    "كف_2_جوي_كف_2_جوي_إنشاء_دباد": "cv2_gui.cv2_gui.create_dpad",
    "كف_2_جوي_كف_2_جوي_إنشاء_دباد_حدّث": "cv2_gui.cv2_gui.create_dpad.update",
    "كف_2_جوي_كف_2_جوي_إنشاء_دورة_بوتون": "cv2_gui.cv2_gui.create_cycle_button",
    "كف_2_جوي_كف_2_جوي_إنشاء_دورة_بوتون_حدّث": "cv2_gui.cv2_gui.create_cycle_button.update",
    "كف_2_جوي_كف_2_جوي_إنشاء_سليدير": "cv2_gui.cv2_gui.create_slider",
    "كف_2_جوي_كف_2_جوي_إنشاء_سليدير_جد_كلوسيست_قيمة": "cv2_gui.cv2_gui.create_slider.find_closest_value",
    "كف_2_جوي_كف_2_جوي_إنشاء_سليدير_جد_كلوسيست_مفتاح": "cv2_gui.cv2_gui.create_slider.find_closest_key",
    "كف_2_جوي_كف_2_جوي_إنشاء_سليدير_حدّث": "cv2_gui.cv2_gui.create_slider.update",
    "كف_2_جوي_كف_2_جوي_إنشاء_سليدير_ريسيت": "cv2_gui.cv2_gui.create_slider.reset",
    "كف_2_جوي_كف_2_جوي_إنشاء_يدروبير": "cv2_gui.cv2_gui.create_eyedropper",
    "كف_2_جوي_كف_2_جوي_إنشاء_يدروبير_حدّث": "cv2_gui.cv2_gui.create_eyedropper.update",
}

CV2_GUI_CONSTS = {
}

IMPORT_MODULES = ['cv2_gui', 'cv2_gui.cv2_gui']
IMPORT_CHECK = r"(?<![\w.])(?:cv2_gui)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CV2_GUI_HELP = [
    "# cv2_gui - مكتبة cv2_gui للغة APL",
]

_CV2_GUI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cv2_gui_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CV2_GUI_CONSTS:
        return CV2_GUI_CONSTS[word]
    if word in CV2_GUI_FUNCS:
        return CV2_GUI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CV2_GUI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CV2_GUI_TOKEN.sub(_cv2_gui_replace, text)
