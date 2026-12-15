from nicegui import ui

from view_L import forecast_view
from view_H import history_view

# den bygger det alle sider har til fælles
def root() -> None:
    with ui.header():
        ui.label("Luftkvalitet i Europa").classes("text-xl font-bold")
    with ui.left_drawer():
        ui.link("I dag", "/")
        ui.link("Historik", "/historik")
        # her vises den side som passer til adressen histrorik
    ui.sub_pages({"/": forecast_view, "/historik": history_view}).classes("w-full")


if __name__ == "__main__":
    ui.run(root, reload=False, storage_secret="vejrapp")