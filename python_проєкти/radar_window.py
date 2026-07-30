import tkinter as tk
import random

обєкти = ["дрон", "літак", "ракета", "автомобіль"]

мови = {
    "Українська": {
        "title": "📡 Навчальний радар",
        "button": "СКАНУВАТИ",
        "wait": "Очікування сканування...",
        "object": "Об'єкт",
        "distance": "Відстань",
        "status": "Статус"
    },
    "English": {
        "title": "📡 Training Radar",
        "button": "SCAN",
        "wait": "Waiting for scan...",
        "object": "Object",
        "distance": "Distance",
        "status": "Status"
    }
}

поточна_мова = "Українська"

def змінити_мову(нова_мова):
    global поточна_мова

    поточна_мова = нова_мова

    назва.config(text=мови[нова_мова]["title"])
    кнопка.config(text=мови[нова_мова]["button"])
    результат_текст.config(text=мови[нова_мова]["wait"])


def сканувати():
    обєкт = random.choice(обєкти)
    відстань = random.randint(1, 100)

    if відстань < 20:
        стан = "🔴 Висока увага!"
    elif відстань < 50:
        стан = "🟡 Середня увага!"
    else:
        стан = "🟢 Далеко"

    результат = (
        f"{мови[поточна_мова]['object']}: {обєкт}\n"
        f"{мови[поточна_мова]['distance']}: {відстань} м\n"
        f"{мови[поточна_мова]['status']}: {стан}"
    )

    результат_текст.config(text=результат)


вікно = tk.Tk()
вікно.title("Radar Simulator")
вікно.geometry("500x400")

обрана_мова = tk.StringVar(value="Українська")

меню = tk.OptionMenu(
    вікно,
    обрана_мова,
    *мови.keys(),
    command=змінити_мову
)
меню.pack(pady=10)

назва = tk.Label(
    вікно,
    text="📡 Навчальний радар",
    font=("Arial", 20)
)
назва.pack(pady=20)

кнопка = tk.Button(
    вікно,
    text="СКАНУВАТИ",
    font=("Arial", 15),
    command=сканувати
)
кнопка.pack()

результат_текст = tk.Label(
    вікно,
    text="Очікування сканування...",
    font=("Arial", 14)
)
результат_текст.pack(pady=40)

вікно.mainloop()