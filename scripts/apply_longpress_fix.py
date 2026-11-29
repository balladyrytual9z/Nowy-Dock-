#!/usr/bin/env python3
from pathlib import Path
p = Path("app/src/main/java/pl/dock/widget/ConnectivityPanelIos.java")
t = p.read_text()
t2 = t.replace(
    "        boolean showMode = Prefs.showModeButtons(act);\n"
    "        boolean showNs = Prefs.showNightShift(act);\n"
    "        LinearLayout controls = null;\n"
    "        LayoutParams rp = null;",
    "        boolean showMode = Prefs.showModeButtons(act);\n"
    "        boolean showNs = Prefs.showNightShift(act);\n"
    "        LayoutParams rp = null;",
)
if t2 == t:
    raise SystemExit("FIX1 failed: controls shadow not found")
t = t2
t2 = t.replace(
    "        if (controls != null && rp != null) {\n"
    "            addView(controls, rp);\n"
    "        }",
    "        if (this.controls != null && rp != null) {\n"
    "            addView(this.controls, rp);\n"
    "        }",
)
if t2 == t:
    raise SystemExit("FIX2 failed: addView controls not found")
t = t2
old = (
    "        @Override\n"
    "        public boolean onTouchEvent(MotionEvent e) {\n"
    "            int a = e.getActionMasked();\n"
    "            if (a == MotionEvent.ACTION_DOWN) {\n"
    "                getParent().requestDisallowInterceptTouchEvent(true);\n"
    "                applyFromTouch(e);   // tap = od razu ustaw poziom\n"
    "                return true;\n"
    "            }\n"
    "            if (a == MotionEvent.ACTION_MOVE || a == MotionEvent.ACTION_UP) {\n"
    "                applyFromTouch(e);\n"
    "            }\n"
    "            return true;\n"
    "        }"
)
new = (
    "        private final android.os.Handler longPressHandler =\n"
    "                new android.os.Handler(android.os.Looper.getMainLooper());\n"
    "        private Runnable longPressRunnable;\n"
    "        private boolean longPressFired;\n"
    "        private float downX, downY;\n"
    "\n"
    "        private void cancelLongPressCheck() {\n"
    "            if (longPressRunnable != null) {\n"
    "                longPressHandler.removeCallbacks(longPressRunnable);\n"
    "                longPressRunnable = null;\n"
    "            }\n"
    "        }\n"
    "\n"
    "        @Override\n"
    "        public boolean onTouchEvent(MotionEvent e) {\n"
    "            int a = e.getActionMasked();\n"
    "            if (a == MotionEvent.ACTION_DOWN) {\n"
    "                getParent().requestDisallowInterceptTouchEvent(true);\n"
    "                longPressFired = false;\n"
    "                downX = e.getX();\n"
    "                downY = e.getY();\n"
    "                cancelLongPressCheck();\n"
    "                if (isLongClickable()) {\n"
    "                    final View self = this;\n"
    "                    longPressRunnable = new Runnable() {\n"
    "                        @Override\n"
    "                        public void run() {\n"
    "                            longPressFired = true;\n"
    "                            longPressRunnable = null;\n"
    "                            self.performLongClick();\n"
    "                        }\n"
    "                    };\n"
    "                    longPressHandler.postDelayed(longPressRunnable,\n"
    "                            android.view.ViewConfiguration.getLongPressTimeout());\n"
    "                }\n"
    "                applyFromTouch(e);\n"
    "                return true;\n"
    "            }\n"
    "            if (a == MotionEvent.ACTION_MOVE) {\n"
    "                float dx = e.getX() - downX;\n"
    "                float dy = e.getY() - downY;\n"
    "                float slop = android.view.ViewConfiguration.get(getContext()).getScaledTouchSlop();\n"
    "                if (dx * dx + dy * dy > slop * slop) {\n"
    "                    cancelLongPressCheck();\n"
    "                }\n"
    "                if (!longPressFired) {\n"
    "                    applyFromTouch(e);\n"
    "                }\n"
    "                return true;\n"
    "            }\n"
    "            if (a == MotionEvent.ACTION_UP || a == MotionEvent.ACTION_CANCEL) {\n"
    "                cancelLongPressCheck();\n"
    "                if (!longPressFired && a == MotionEvent.ACTION_UP) {\n"
    "                    applyFromTouch(e);\n"
    "                }\n"
    "                return true;\n"
    "            }\n"
    "            return true;\n"
    "        }"
)
if old not in t:
    raise SystemExit("FIX3 failed: onTouchEvent block not found")
t = t.replace(old, new)
if "LinearLayout controls = null" in t:
    raise SystemExit("shadow still present after fix")
if "longPressHandler" not in t:
    raise SystemExit("long-press not applied")
p.write_text(t)
print("patched ok", len(t))
