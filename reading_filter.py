from __future__ import annotations

import ctypes
import tkinter as tk
from tkinter import ttk


COLORS = {
    "黄色": "#ffd84d",
    "蓝色": "#6bb7ff",
    "绿色": "#7ee081",
    "粉色": "#ff9fd2",
}

BAR_HEIGHT = 24
BORDER_SIZE = 3
RESIZE_BORDER = 10
MIN_WIDTH = 180
MIN_HEIGHT = 80


class ReadingFilterApp:
    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.title("阅读滤镜")
        self.root.geometry("520x260+200+160")
        self.root.minsize(MIN_WIDTH, MIN_HEIGHT)
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)

        self.color_name = "黄色"
        self.opacity = 35
        self.pending_color = tk.StringVar(value=self.color_name)
        self.pending_opacity = tk.IntVar(value=self.opacity)
        self.settings_window = None
        self.drag_start = None
        self.resize_start = None

        self._build_filter_window()
        self._apply_filter()
        self._prefer_rounded_corners()
        self.root.after(50, self.root.lift)
        self.root.after(1000, self._keep_topmost)

    def _build_filter_window(self) -> None:
        self.root.configure(bg="#2f3437")

        self.outer = tk.Frame(self.root, bg="#2f3437", padx=BORDER_SIZE, pady=BORDER_SIZE)
        self.outer.pack(expand=True, fill="both")

        self.top_bar = tk.Frame(
            self.outer,
            height=BAR_HEIGHT,
            bg="#2f3437",
            cursor="fleur",
        )
        self.top_bar.pack(side="top", fill="x")
        self.top_bar.pack_propagate(False)

        self.settings_button = tk.Button(
            self.top_bar,
            text="调",
            width=3,
            bd=0,
            bg="#3f474b",
            fg="#ffffff",
            activebackground="#566166",
            activeforeground="#ffffff",
            command=self._open_settings,
        )
        self.settings_button.pack(side="left", fill="y")

        self.close_button = tk.Button(
            self.top_bar,
            text="×",
            width=3,
            bd=0,
            bg="#3f474b",
            fg="#ffffff",
            activebackground="#a33a3a",
            activeforeground="#ffffff",
            command=self.root.destroy,
        )
        self.close_button.pack(side="right", fill="y")

        self.body = tk.Frame(self.outer, bg=COLORS[self.color_name])
        self.body.pack(expand=True, fill="both")

        self.drag_area = tk.Frame(self.top_bar, bg="#2f3437", cursor="fleur")
        self.drag_area.pack(side="left", expand=True, fill="both")
        self.drag_area.bind("<ButtonPress-1>", self._start_drag)
        self.drag_area.bind("<B1-Motion>", self._drag_window)

        for widget in (self.root, self.outer, self.top_bar, self.body):
            widget.bind("<Motion>", self._update_resize_cursor)
            widget.bind("<ButtonPress-1>", self._start_resize)
            widget.bind("<B1-Motion>", self._resize_window)

    def _open_settings(self) -> None:
        if self.settings_window and self.settings_window.winfo_exists():
            self.settings_window.lift()
            self.settings_window.attributes("-topmost", True)
            return

        self.pending_color.set(self.color_name)
        self.pending_opacity.set(self.opacity)

        settings = tk.Toplevel(self.root)
        settings.title("调整滤镜")
        settings.resizable(False, False)
        settings.attributes("-topmost", True)
        settings.transient(self.root)
        settings.configure(padx=16, pady=14)
        self.settings_window = settings

        tk.Label(settings, text="颜色").grid(row=0, column=0, sticky="w")
        color_frame = tk.Frame(settings)
        color_frame.grid(row=1, column=0, columnspan=2, sticky="w", pady=(6, 12))

        for index, name in enumerate(COLORS):
            tk.Radiobutton(
                color_frame,
                text=name,
                value=name,
                variable=self.pending_color,
                indicatoron=False,
                width=7,
                padx=6,
                pady=4,
            ).grid(row=0, column=index, padx=(0, 6))

        tk.Label(settings, text="透明度").grid(row=2, column=0, sticky="w")
        opacity_value = tk.Label(settings, width=5)
        opacity_value.grid(row=2, column=1, sticky="e")

        def refresh_opacity_text(_value=None) -> None:
            opacity_value.configure(text=f"{int(float(self.pending_opacity.get()))}%")

        opacity_scale = ttk.Scale(
            settings,
            from_=0,
            to=100,
            orient="horizontal",
            variable=self.pending_opacity,
            command=refresh_opacity_text,
            length=260,
        )
        opacity_scale.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(6, 16))
        refresh_opacity_text()

        button_frame = tk.Frame(settings)
        button_frame.grid(row=4, column=0, columnspan=2, sticky="e")

        tk.Button(button_frame, text="取消", width=8, command=settings.destroy).pack(
            side="right", padx=(8, 0)
        )
        tk.Button(button_frame, text="确认", width=8, command=self._confirm_settings).pack(
            side="right"
        )

    def _confirm_settings(self) -> None:
        self.color_name = self.pending_color.get()
        self.opacity = int(float(self.pending_opacity.get()))
        self._apply_filter()
        if self.settings_window and self.settings_window.winfo_exists():
            self.settings_window.destroy()

    def _apply_filter(self) -> None:
        color = COLORS[self.color_name]
        self.body.configure(bg=color)
        self.root.attributes("-alpha", self.opacity / 100)
        self.root.attributes("-topmost", True)

    def _start_drag(self, event) -> None:
        self.drag_start = (event.x_root, event.y_root, self.root.winfo_x(), self.root.winfo_y())

    def _drag_window(self, event) -> None:
        if not self.drag_start:
            return

        start_x, start_y, window_x, window_y = self.drag_start
        new_x = window_x + event.x_root - start_x
        new_y = window_y + event.y_root - start_y
        self.root.geometry(f"+{new_x}+{new_y}")

    def _get_resize_edges(self, event) -> set[str]:
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        pointer_x = event.x_root - self.root.winfo_rootx()
        pointer_y = event.y_root - self.root.winfo_rooty()
        edges = set()

        if pointer_x <= RESIZE_BORDER:
            edges.add("left")
        elif pointer_x >= width - RESIZE_BORDER:
            edges.add("right")

        if pointer_y <= RESIZE_BORDER:
            edges.add("top")
        elif pointer_y >= height - RESIZE_BORDER:
            edges.add("bottom")

        return edges

    def _update_resize_cursor(self, event) -> None:
        edges = self._get_resize_edges(event)
        cursor = ""

        if edges == {"left", "top"} or edges == {"right", "bottom"}:
            cursor = "size_nw_se"
        elif edges == {"right", "top"} or edges == {"left", "bottom"}:
            cursor = "size_ne_sw"
        elif "left" in edges or "right" in edges:
            cursor = "size_we"
        elif "top" in edges or "bottom" in edges:
            cursor = "size_ns"

        self.root.configure(cursor=cursor)

    def _start_resize(self, event) -> None:
        edges = self._get_resize_edges(event)
        if not edges:
            self.resize_start = None
            return

        self.resize_start = {
            "edges": edges,
            "x_root": event.x_root,
            "y_root": event.y_root,
            "x": self.root.winfo_x(),
            "y": self.root.winfo_y(),
            "width": self.root.winfo_width(),
            "height": self.root.winfo_height(),
        }

    def _resize_window(self, event) -> None:
        if not self.resize_start:
            return

        start = self.resize_start
        dx = event.x_root - start["x_root"]
        dy = event.y_root - start["y_root"]
        x = start["x"]
        y = start["y"]
        width = start["width"]
        height = start["height"]

        if "right" in start["edges"]:
            width = max(MIN_WIDTH, start["width"] + dx)
        if "bottom" in start["edges"]:
            height = max(MIN_HEIGHT, start["height"] + dy)
        if "left" in start["edges"]:
            width = max(MIN_WIDTH, start["width"] - dx)
            if width > MIN_WIDTH:
                x = start["x"] + dx
        if "top" in start["edges"]:
            height = max(MIN_HEIGHT, start["height"] - dy)
            if height > MIN_HEIGHT:
                y = start["y"] + dy

        self.root.geometry(f"{width}x{height}+{x}+{y}")

    def _keep_topmost(self) -> None:
        if not self.root.winfo_exists():
            return

        self.root.attributes("-topmost", True)
        self.root.after(1000, self._keep_topmost)

    def _prefer_rounded_corners(self) -> None:
        try:
            hwnd = self.root.winfo_id()
            corner_preference = ctypes.c_int(2)
            ctypes.windll.dwmapi.DwmSetWindowAttribute(
                hwnd,
                33,
                ctypes.byref(corner_preference),
                ctypes.sizeof(corner_preference),
            )
        except Exception:
            pass

    def run(self) -> None:
        self.root.mainloop()


if __name__ == "__main__":
    ReadingFilterApp().run()
