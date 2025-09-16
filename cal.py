import flet as ft


def main(page: ft.Page):
    page.title = "Calculator"
    page.bgcolor = "#000000"
    page.window_width = 400
    page.window_height = 600
    page.padding = 20

    display = ft.TextField(
        value="0",
        text_align="right",
        read_only=True,
        border_color="transparent",
        bgcolor="#000000",
        color="white",
        text_size=48,
        height=80,
    )

    current_value = {"value": "0"}

    def button_click(e):
        btn = e.control.text
        val = current_value["value"]

        if btn == "AC":
            val = "0"
        elif btn == "=":
            try:
                val = str(eval(val))
            except Exception:
                val = "Error"
        elif btn == "+/-":
            if val.startswith("-"):
                val = val[1:]
            else:
                val = "-" + val
        elif btn == "%":
            try:
                val = str(float(val) / 100)
            except Exception:
                val = "Error"
        elif btn == "x²":
            try:
                val = str(float(val) ** 2)
            except Exception:
                val = "Error"
        elif btn == "√":
            try:
                val = str(float(val) ** 0.5)
            except Exception:
                val = "Error"
        else:
            if val == "0" and btn not in [".", "+", "-", "*", "/"]:
                val = btn
            else:
                val += btn

        current_value["value"] = val
        display.value = val
        page.update()

    # ปุ่มหลักแบบตาราง 4x5
    buttons_main = [
        [("AC", "#a5a5a5"), ("+/-", "#a5a5a5"), ("%", "#a5a5a5"), ("/", "#f1a33c")],
        [("7", "#333333"), ("8", "#333333"), ("9", "#333333"), ("*", "#f1a33c")],
        [("4", "#333333"), ("5", "#333333"), ("6", "#333333"), ("-", "#f1a33c")],
        [("1", "#333333"), ("2", "#333333"), ("3", "#333333"), ("+", "#f1a33c")],
        [("0", "#333333", 2), (".", "#333333"), ("=", "#f1a33c")],
    ]

    # ปุ่มคำนวณพิเศษคอลัมน์ขวา (แนวตั้ง)
    buttons_special = [("x²", "#f1a33c"), ("√", "#f1a33c")]

    # สร้างแถวปุ่มหลัก
    main_rows = []
    for row in buttons_main:
        row_controls = []
        for item in row:
            text = item[0]
            color = item[1]
            width_factor = item[2] if len(item) > 2 else 1

            btn = ft.ElevatedButton(
                text=text,
                bgcolor=color,
                color="white",
                width=80 * width_factor + (width_factor - 1) * 10,
                height=80,
                style=ft.ButtonStyle(
                    shape=ft.RoundedRectangleBorder(radius=40),
                    text_style=ft.TextStyle(size=28),
                ),
                on_click=button_click,
            )
            row_controls.append(btn)
        main_rows.append(ft.Row(controls=row_controls, spacing=10))

    # สร้างคอลัมน์ปุ่มหลัก
    main_column = ft.Column(controls=main_rows, spacing=10)

    # สร้างคอลัมน์ปุ่มพิเศษแนวตั้งด้านขวา
    special_buttons = []
    for text, color in buttons_special:
        btn = ft.ElevatedButton(
            text=text,
            bgcolor=color,
            color="white",
            width=80,
            height=80,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=40),
                text_style=ft.TextStyle(size=28),
            ),
            on_click=button_click,
        )
        special_buttons.append(btn)
    special_column = ft.Column(
        controls=special_buttons,
        spacing=10,
        alignment=ft.MainAxisAlignment.START,
    )

    # รวมทั้งสองคอลัมน์ใน Row ใหญ่
    content = ft.Row(
        controls=[main_column, special_column],
        spacing=20,
        alignment=ft.MainAxisAlignment.CENTER,
    )

    # เพิ่มแสดงผลและปุ่มทั้งหมด
    page.add(
        ft.Column(
            controls=[
                display,
                ft.Container(height=20),
                content,
            ],
            alignment=ft.MainAxisAlignment.END,
            spacing=15,
        )
    )


if __name__ == "__main__":
    ft.app(target=main)
