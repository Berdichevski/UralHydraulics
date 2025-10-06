import tkinter as tk
from tkinter import font, simpledialog
import math

# Расширенная библиотека типовых резьб всех основных фитингов для рукавов высокого давления
THREADS = [
    # 1. Метрическая резьба по DIN 2353 (O‑ring fitting)
    {"name": "DIN 2353 M10×1.5", "outer": 10.00, "inner": 10.00 - 2*0.6134*1.5},
    {"name": "DIN 2353 M12×1.5", "outer": 12.00, "inner": 12.00 - 2*0.6134*1.5},
    {"name": "DIN 2353 M14×1.5", "outer": 14.00, "inner": 12.16},
    {"name": "DIN 2353 M16×1.5", "outer": 16.00, "inner": 14.16},
    {"name": "DIN 2353 M18×1.5", "outer": 18.00, "inner": 16.16},
    {"name": "DIN 2353 M20×1.5", "outer": 20.00, "inner": 18.16},
    {"name": "DIN 2353 M22×1.5", "outer": 22.00, "inner": 20.16},
    {"name": "DIN 2353 M24×1.5", "outer": 24.00, "inner": 22.16},
    {"name": "DIN 2353 M26×1.5", "outer": 26.00, "inner": 26.00 - 2*0.6134*1.5},
    {"name": "DIN 2353 M27×2.0", "outer": 27.00, "inner": 24.55},
    {"name": "DIN 2353 M30×2.0", "outer": 30.00, "inner": 27.55},
    {"name": "DIN 2353 M33×2.0", "outer": 33.00, "inner": 30.55},
    {"name": "DIN 2353 M36×2.0", "outer": 36.00, "inner": 33.55},
    {"name": "DIN 2353 M42×2.0", "outer": 42.00, "inner": 39.55},

    # 2. Фитинги JIC (SAE 37° flare)
    {"name": "JIC 5/16\"-24 UNF", "outer": 7.9375, "inner": 7.9375 - 1.2268*(25.4/24)},
    {"name": "JIC 3/8\"-24 UNF", "outer": 9.525, "inner": 9.525 - 1.2268*(25.4/24)},
    {"name": "JIC 9/16\"-18 UNF", "outer": 14.2875, "inner": 14.2875 - 1.2268*(25.4/18)},
    {"name": "JIC 1/2\"-20 UNF", "outer": 12.7, "inner": 12.7 - 1.2268*(25.4/20)},
    {"name": "JIC 3/4\"-16 UNF", "outer": 19.05, "inner": 19.05 - 1.2268*(25.4/16)},
    {"name": "JIC 7/8\"-14 UNF", "outer": 22.225, "inner": 22.225 - 1.2268*(25.4/14)},
    {"name": "JIC 1 1/16\"-12 UNF", "outer": 26.9875, "inner": 26.9875 - 1.2268*(25.4/12)+0.3},
    {"name": "JIC 1 3/16\"-12 UNF", "outer": 30.1625, "inner": 30.1625 - 1.2268*(25.4/12)+0.3},
    {"name": "JIC 1 3/8\"-12 UNF", "outer": 34.925, "inner": 34.925 - 1.2268*(25.4/12)+0.3},
    {"name": "JIC 1 5/16\"-12 UNF", "outer": 33.3375, "inner": 33.3375 - 1.2268*(25.4/12)+0.3},
    {"name": "JIC 1 5/8\"-12 UNF", "outer": 41.275, "inner": 41.275 - 1.2268*(25.4/12)+0.3},
    {"name": "JIC 1 7/8\"-12 UNF", "outer": 47.625, "inner": 47.625 - 1.2268*(25.4/12)+0.3},

    # 3. Фитинги ORFS (O‑Ring Face Seal)
    {"name": "ORFS 7/16\"-20 UNF", "outer": 11.112, "inner": 11.112 - 1.2268*(25.4/20)},
    {"name": "ORFS 9/16\"-18 UNF", "outer": 14.2875, "inner": 14.2875 - 1.2268*(25.4/18)},
    {"name": "ORFS 3/4\"-16 UNF",  "outer": 19.05, "inner": 19.05 - 1.2268*(25.4/16)},
    {"name": "ORFS 1/2\"-20 UNF", "outer": 12.7, "inner": 12.7 - 1.2268*(25.4/20)},
    {"name": "ORFS 1 1/16\"-12 UNF", "outer": 26.9875, "inner": 26.9875 - 1.2268*(25.4/12)+0.3},
    {"name": "ORFS 7/8\"-14 UNF", "outer": 22.225, "inner": 22.225 - 1.2268*(25.4/14)},
    {"name": "ORFS 1 3/16\"-12 UNF", "outer": 30.1625, "inner": 30.1625 - 1.2268*(25.4/12)+0.3},
    {"name": "ORFS 1 3/8\"-12 UNF", "outer": 34.925, "inner": 34.925 - 1.2268*(25.4/12)+0.3},
    {"name": "ORFS 1 5/8\"-12 UNF", "outer": 41.275, "inner": 41.275 - 1.2268*(25.4/12)+0.3},
    {"name": "ORFS 1 7/8\"-12 UNF", "outer": 47.625, "inner": 47.625 - 1.2268*(25.4/12)+0.3},

    # 4. Резьба BSPP (G), плоское уплотнение
    {"name": "BSPP G1/8",  "outer": 9.728,  "inner": 8.85 - 0.5},
    {"name": "BSPP G1/4",  "outer": 13.157, "inner": 11.89 - 0.5},
    {"name": "BSPP G3/8",  "outer": 16.662, "inner": 15.39 - 0.5},
    {"name": "BSPP G1/2",  "outer": 20.955, "inner": 19.17 - 0.5},
    {"name": "BSPP G5/8",  "outer": 22.911, "inner": 21.13 - 0.5},
    {"name": "BSPP G3/4",  "outer": 26.441, "inner": 24.66 - 0.5},
    {"name": "BSPP G7/8",  "outer": 30.201, "inner": 28.42 - 0.5},
    {"name": "BSPP G1",    "outer": 33.249, "inner": 30.93},
    {"name": "BSPP G1-1/4", "outer": 41.910, "inner": 38.95},
    {"name": "BSPP G1-1/2", "outer": 47.803, "inner": 44.85},
    {"name": "BSPP G2",     "outer": 59.614, "inner": 56.66},

    # 5. Резьба BSPT (R), коническая
    {"name": "BSPT R1/8",  "outer": 9.728,  "inner": 8.85},
    {"name": "BSPT R1/4",  "outer": 13.157, "inner": 11.89},
    {"name": "BSPT R3/8",  "outer": 16.662, "inner": 15.39},
    {"name": "BSPT R1/2",  "outer": 20.955, "inner": 19.17},
    {"name": "BSPT R5/8",  "outer": 22.911, "inner": 21.13},
    {"name": "BSPT R3/4",  "outer": 26.441, "inner": 24.66},
    {"name": "BSPT R7/8",  "outer": 30.201, "inner": 28.42},
    {"name": "BSPT R1",    "outer": 33.249, "inner": 30.93},
    {"name": "BSPT R1-1/4", "outer": 41.910, "inner": 38.95},
    {"name": "BSPT R1-1/2", "outer": 47.803, "inner": 44.85},
    {"name": "BSPT R2",     "outer": 59.614, "inner": 56.66},

    # 6. Резьба NPT (ANSI), коническая
    {"name": "NPT 1/8\"", "outer": 10.29,  "inner": 9.48},
    {"name": "NPT 1/4\"", "outer": 13.72,  "inner": 12.50},
    {"name": "NPT 3/8\"", "outer": 17.28,  "inner": 16.06},
    {"name": "NPT 1/2\"", "outer": 21.34,  "inner": 19.77},
    {"name": "NPT 3/4\"", "outer": 26.66,  "inner": 25.09},
    {"name": "NPT 1\"",   "outer": 33.40,  "inner": 31.49},

    # 7. JIS Komatsu (30° flare)
    {"name": "JIS Komatsu M10×1.5", "outer": 10.00, "inner": 10.00 - 2*0.6134*1.5},
    {"name": "JIS Komatsu M12×1.5", "outer": 12.00, "inner": 12.00 - 2*0.6134*1.5},
    {"name": "JIS Komatsu M14×1.5", "outer": 14.00, "inner": 12.16},
    {"name": "JIS Komatsu M16×1.5", "outer": 16.00, "inner": 14.16},
    {"name": "JIS Komatsu M18×1.5", "outer": 18.00, "inner": 16.16},
    {"name": "JIS Komatsu M20×1.5", "outer": 20.00, "inner": 18.16},
    {"name": "JIS Komatsu M22×1.5", "outer": 22.00, "inner": 20.16},
    {"name": "JIS Komatsu M24×1.5", "outer": 24.00, "inner": 22.16},
    {"name": "JIS Komatsu M26×1.5", "outer": 26.00, "inner": 26.00 - 2*0.6134*1.5},
    {"name": "JIS Komatsu M27×2.0", "outer": 27.00, "inner": 24.55},
    {"name": "JIS Komatsu M30×2.0", "outer": 30.00, "inner": 27.55},
    {"name": "JIS Komatsu M33×2.0", "outer": 33.00, "inner": 30.55},
    {"name": "JIS Komatsu M36×2.0", "outer": 36.00, "inner": 33.55},
    {"name": "JIS Komatsu M39×2.0", "outer": 39.00, "inner": 39.00 - 2*0.6134*2.0},
    {"name": "JIS Komatsu M42×2.0", "outer": 42.00, "inner": 39.55},
    {"name": "JIS Komatsu M45×1.5", "outer": 45.00, "inner": 45.00 - 2*0.6134*1.5},
    {"name": "JIS Komatsu M45×2.0", "outer": 45.00, "inner": 45.00 - 2*0.6134*2.0},
    {"name": "JIS Komatsu M52×1.5", "outer": 52.00, "inner": 52.00 - 2*0.6134*1.5},
    {"name": "JIS Komatsu M52×2.0", "outer": 52.00, "inner": 52.00 - 2*0.6134*2.0},

    # 9. DIN 24° Cone Light O‑Ring Series (DKOL)
    {"name": "DKOL M14×1.5", "outer": 14.00, "inner": 12.16, "tube": 8},
    {"name": "DKOL M16×1.5", "outer": 16.00, "inner": 14.16, "tube": 10},
    {"name": "DKOL M18×1.5", "outer": 18.00, "inner": 16.16, "tube": 12},
    {"name": "DKOL M20×1.5", "outer": 20.00, "inner": 18.16, "tube": 15},
    {"name": "DKOL M22×1.5", "outer": 22.00, "inner": 20.16, "tube": 18},
    {"name": "DKOL M24×1.5", "outer": 24.00, "inner": 22.16, "tube": 22},
    {"name": "DKOL M27×2.0", "outer": 27.00, "inner": 24.55, "tube": 28},
    {"name": "DKOL M30×2.0", "outer": 30.00, "inner": 27.55, "tube": 35},
    {"name": "DKOL M33×2.0", "outer": 33.00, "inner": 30.55, "tube": 42},
    {"name": "DKOL M36×2.0", "outer": 36.00, "inner": 33.55, "tube": 42},  # пример
    {"name": "DKOL M42×2.0", "outer": 42.00, "inner": 39.55, "tube": 42},

    # 10. DIN 24° Cone Heavy O‑Ring Series (DKOS)
    {"name": "DKOS M14×1.5", "outer": 14.00, "inner": 12.16, "tube": 6},
    {"name": "DKOS M16×1.5", "outer": 16.00, "inner": 14.16, "tube": 8},
    {"name": "DKOS M18×1.5", "outer": 18.00, "inner": 16.16, "tube": 10},
    {"name": "DKOS M20×1.5", "outer": 20.00, "inner": 18.16, "tube": 12},
    {"name": "DKOS M22×1.5", "outer": 22.00, "inner": 20.16, "tube": 14},
    {"name": "DKOS M24×1.5", "outer": 24.00, "inner": 22.16, "tube": 16},
    {"name": "DKOS M27×2.0", "outer": 27.00, "inner": 24.55, "tube": 20},
    {"name": "DKOS M30×2.0", "outer": 30.00, "inner": 27.55, "tube": 25},
    {"name": "DKOS M33×2.0", "outer": 33.00, "inner": 30.55, "tube": 25},
    {"name": "DKOS M36×2.0", "outer": 36.00, "inner": 33.55, "tube": 25},
    {"name": "DKOS M42×2.0", "outer": 42.00, "inner": 39.55, "tube": 30},

    # 11. Из PDF - таблички
    {"name": "7/16\"-20 UNF",     "outer": 11.112, "inner":  9.738},
    {"name": "1/2\"-20 UNF",      "outer": 12.700, "inner": 11.325},
    {"name": "9/16\"-18 UNF",     "outer": 14.287, "inner": 12.761},
    {"name": "5/8\"-18 UNF",      "outer": 15.875, "inner": 14.348},
    {"name": "11/16\"-16 UNF",    "outer": 17.463, "inner": 15.743},
    {"name": "3/4\"-16 UNF",      "outer": 19.050, "inner": 17.330},
    {"name": "13/16\"-16 UNF",    "outer": 20.638, "inner": 18.918},
    {"name": "7/8\"-14 UNF",      "outer": 22.225, "inner": 20.261},
    {"name": "1\"-14 UNF",        "outer": 25.200, "inner": 23.600},
    {"name": "1 1/16\"-12 UNF",   "outer": 26.987, "inner": 24.696},
    {"name": "1 3/16\"-12 UNF",   "outer": 30.162, "inner": 27.871},
    {"name": "1 5/16\"-12 UNF",   "outer": 33.337, "inner": 31.046},
    {"name": "1 7/16\"-12 UNF",   "outer": 36.512, "inner": 34.221},
    {"name": "1 5/8\"-12 UNF",    "outer": 41.275, "inner": 38.983},
    {"name": "1 11/16\"-12 UNF",  "outer": 42.862, "inner": 40.571},
    {"name": "1 7/8\"-12 UNF",    "outer": 47.625, "inner": 45.333},
    {"name": "G 1/16\"",          "outer":  7.723, "inner":  6.561},
    {"name": "G 1/8\"",           "outer":  9.728, "inner":  8.566},
    {"name": "G 1/4\"",           "outer": 13.157, "inner": 11.445},
    {"name": "G 3/8\"",           "outer": 16.662, "inner": 14.950},
    {"name": "G 1/2\"",           "outer": 20.955, "inner": 18.631},
    {"name": "G 5/8\"",           "outer": 22.911, "inner": 20.587},
    {"name": "G 3/4\"",           "outer": 26.441, "inner": 24.117},
    {"name": "G 7/8\"",           "outer": 30.201, "inner": 27.877},
    {"name": "G 1\"",             "outer": 33.249, "inner": 30.291},
    {"name": "G 1 1/8\"",         "outer": 37.897, "inner": 34.939},
    {"name": "G 1 1/4\"",         "outer": 41.910, "inner": 38.952},
    {"name": "G 1 3/8\"",         "outer": 44.533, "inner": 41.365},
    {"name": "G 1 1/2\"",         "outer": 47.803, "inner": 44.845},
    {"name": "G 1 3/4\"",         "outer": 53.746, "inner": 50.788},
    {"name": "G 2\"",             "outer": 59.614, "inner": 56.656},
    {"name": "G 2 1/4\"",         "outer": 65.710, "inner": 62.752},
    {"name": "G 2 1/2\"",         "outer": 75.184, "inner": 72.226}
]

# Допуск на сравнение (мм)
TOLERANCE = 0.2

def find_threads(inner=None, outer=None, tube=None):
    matches = []
    for t in THREADS:
        ok = True
        if inner is not None and not math.isclose(t["inner"], inner, abs_tol=TOLERANCE):
            ok = False
        if outer is not None and not math.isclose(t["outer"], outer, abs_tol=TOLERANCE):
            ok = False
        if tube is not None:
            if "tube" not in t or not math.isclose(t["tube"], tube, abs_tol=TOLERANCE):
                ok = False
        if ok:
            matches.append(t["name"])
    return matches

root = tk.Tk()
root.title("Урал Гидравлика")

default_font = font.nametofont("TkDefaultFont")
default_font.configure(size=10)
big_font = font.Font(family="Helvetica", size=18, weight="bold")

tk.Label(root, text="Наружный диаметр, мм:", font=default_font) \
    .grid(row=0, column=0, sticky="e", padx=5, pady=5)
entry_outer = tk.Entry(root, font=default_font)
entry_outer.grid(row=0, column=1, padx=5, pady=5)

tk.Label(root, text="Внутренний диаметр, мм:", font=default_font) \
    .grid(row=1, column=0, sticky="e", padx=5, pady=5)
entry_inner = tk.Entry(root, font=default_font)
entry_inner.grid(row=1, column=1, padx=5, pady=5)

btn = tk.Button(root, text="Определить тип резьбы", font=default_font)
btn.grid(row=2, column=0, columnspan=2, pady=10)

result_label = tk.Label(root, text="Введите данные", font=big_font, fg="black")
result_label.grid(row=3, column=0, columnspan=2, pady=20)

def on_detect():
    outer = inner = None

    o = entry_outer.get().strip()
    if o:
        try:
            outer = float(o.replace(",", "."))
        except ValueError:
            result_label.config(text="Неверный формат наружного диаметра")
            return

    i = entry_inner.get().strip()
    if i:
        try:
            inner = float(i.replace(",", "."))
        except ValueError:
            result_label.config(text="Неверный формат внутреннего диаметра")
            return

    if outer is None and inner is None:
        result_label.config(text="Введите хотя бы один диаметр")
        return

    # Предварительный поиск без tube
    prelim = find_threads(inner=inner, outer=outer)

    # Если среди них есть DKOL/DKOS — спрашиваем tube
    if any("DKOL" in name or "DKOS" in name for name in prelim):
        # запрос диаметра трубки
        tube = simpledialog.askfloat(
            "Диаметр трубки",
            "Найдены варианты DKOL/DKOS. Укажите, пожалуйста, диаметр трубки, мм:",
            minvalue=0.0
        )
        if tube is None:
            # пользователь отменил ввод
            result_label.config(text="Запрос отменен")
            return

        # Финальный поиск с tube-фильтром
        matches = find_threads(inner=inner, outer=outer, tube=tube)
    else:
        # Обычный поиск
        matches = prelim

    # Вывод результата
    if matches:
        result_label.config(text="; ".join(matches))
    else:
        result_label.config(text="Соответствий не найдено")

btn.config(command=on_detect)

root.mainloop()