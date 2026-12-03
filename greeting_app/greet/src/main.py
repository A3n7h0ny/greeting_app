import flet as ft
from pages.greeting_view import greeting_view
from pages.home_view import home_view


def main(page: ft.Page):
    page.title = "Greeting App"

    # Entered name lives inside main so both views can use it
    user_name: str = ""

    def get_name() -> str:
        return user_name

    def set_name(name: str) -> None:
        nonlocal user_name
        user_name = name

    async def go_to_greeting(e):
        await page.push_route("/greeting")

    async def go_to_home(e):
        await page.push_route("/")

    async def route_change(e):
        page.views.clear()
        if page.route == "/greeting":
            page.views.append(
                greeting_view(
                    get_name=get_name,
                    on_back=go_to_home,
                )
            )
        else:
            page.views.append(
                home_view(
                    page=page,
                    get_name=get_name,
                    set_name=set_name,
                    on_continue=go_to_greeting,
                )
            )
        page.update()

    async def view_pop(e):
        if len(page.views) > 1:
            page.views.pop()
            top_view = page.views[-1]
            await page.push_route(top_view.route)

    page.on_route_change = route_change
    page.on_view_pop = view_pop

    page.views.append(
        home_view(
            page=page,
            get_name=get_name,
            set_name=set_name,
            on_continue=go_to_greeting,
        )
    )
    page.update()


if __name__ == "__main__":
    ft.run(main)