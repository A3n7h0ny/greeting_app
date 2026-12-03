import flet as ft


def home_view(
    page: ft.Page,
    get_name,
    set_name,
    on_continue,
) -> ft.View:
    name_input = ft.TextField(
        label="Your Name",
        hint_text="Enter your name",
        value=get_name(),
        width=300,
    )

    def close_dialog(e):
        page.pop_dialog()

    empty_name_dialog = ft.AlertDialog(
        modal=True,
        title=ft.Text("Name Required"),
        content=ft.Text("Please enter your name before continuing."),
        actions=[
            ft.TextButton("OK", on_click=close_dialog),
        ],
    )

    async def handle_continue(e):
        entered = (name_input.value or "").strip()
        if not entered:
            page.show_dialog(empty_name_dialog)
            return
        set_name(entered)
        await on_continue(e)

    return ft.View(
        route="/",
        vertical_alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Text("Welcome", size=32, weight=ft.FontWeight.BOLD),
            name_input,
            ft.Button(
                content="Continue",
                on_click=handle_continue,
            ),
        ],
    )