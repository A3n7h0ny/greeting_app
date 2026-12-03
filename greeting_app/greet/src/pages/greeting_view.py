import flet as ft


def greeting_view(
    get_name,
    on_back,
) -> ft.View:
    display_name = get_name() or "Friend"

    return ft.View(
        route="/greeting",
        vertical_alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Text(f"Hello, {display_name}!", size=32, weight=ft.FontWeight.BOLD),
            ft.Button(
                content="Back",
                on_click=on_back,
            ),
        ],
    )