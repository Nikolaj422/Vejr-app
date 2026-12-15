import plotly.express as px
from nicegui import ui

from model import PARAMETERS, STATIONS
from viewmodel_L import ForecastViewModel


def forecast_view() -> None:

    vm = ForecastViewModel()
# tegner siden
    def refresh_view() -> None:
        air_quality_figure.refresh()
        air_quality_table.refresh()
        if vm.has_data():
            ui.notify(f"Viser {vm.state.parameter} for {vm.state.station}")
# gemmer valget og henter den nye data og tegner siden igen
    def update_forecast() -> None:
        vm.save_selection()
        vm.load_forecast()
        refresh_view()

    def change_parameter() -> None:
        vm.save_selection()
        refresh_view()

    def save_favorite() -> None:
        vm.save_current_station()
        favorite_list.refresh()

    def remove_favorite(city: str) -> None:
        vm.remove_favorite(city)
        favorite_list.refresh()
# favoritterne her kan listen tegnes igen uden resten af siden
    @ui.refreshable
    def favorite_list() -> None:
        if not vm.state.favorites:
            ui.label("Ingen favoritter endnu.").classes("text-gray-500")
        for city in vm.state.favorites:
            # Et klik på en favorit vælger byen. Krydset fjerner den igen.
            favorite = ui.chip(
                city,
                icon="star",
                text_color="white",
                removable=True,
                on_click=lambda city=city: station_selection.set_value(city),
            )
            favorite.on_value_change(lambda city=city: remove_favorite(city))
# tekst
    ui.label("Luftkvalitet i dag").classes("text-2xl font-bold")
    ui.label().bind_text_from(
        vm.state, "station", backward=lambda s: f"Fra midnat til nu i {s}"
    ).classes("text-gray-500")

    with ui.card().classes("w-full"):
        with ui.row().classes("items-center"):
            station_selection = ui.select(
                options=list(STATIONS.keys()),
                value=vm.state.station,
                label="By",
            ).classes("w-48")
            station_selection.bind_value_to(vm.state, "station")
            station_selection.on_value_change(update_forecast)

            parameter_selection = ui.toggle(
                list(PARAMETERS.keys()),
                value=vm.state.parameter,
            )
            parameter_selection.bind_value_to(vm.state, "parameter")
            parameter_selection.on_value_change(change_parameter)

            ui.button("Opdater", icon="refresh", on_click=update_forecast)

        with ui.row().classes("items-center"):
            ui.button("Gem som favorit", icon="star", on_click=save_favorite).props(
                "flat"
            )
            favorite_list()
# her læser grafen kun fra state
    @ui.refreshable
    def air_quality_figure() -> None:
        if vm.state.error_message:
            ui.label(vm.state.error_message).classes("text-red-600")
            return

        if not vm.has_data():
            ui.label("Ingen data at vise.")
            return

        parameter = PARAMETERS[vm.state.parameter]
        fig = px.line(
            vm.state.hourly_data,
            x="date",
            y=parameter["column"],
            markers=True,
            title=f"{vm.state.parameter} i {vm.state.station}",
            labels={
                "date": "Tidspunkt",
                parameter["column"]: f"{vm.state.parameter} ({parameter['unit']})",
            },
        )
        ui.plotly(fig).classes("w-full h-96")

    @ui.refreshable
    def air_quality_table() -> None:
        if vm.state.error_message or not vm.has_data():
            return

        parameter = PARAMETERS[vm.state.parameter]

        table_df = vm.state.hourly_data.copy()
        table_df["date"] = table_df["date"].dt.strftime("%d/%m kl. %H:%M")
        table_df["value"] = table_df[parameter["column"]].astype(float).round(1)

        columns = [
            {"name": "date", "label": "Tidspunkt", "field": "date", "align": "left"},
            {
                "name": "value",
                "label": f"{vm.state.parameter} ({parameter['unit']})",
                "field": "value",
                "align": "left",
            },
        ]
        ui.table(
            columns=columns,
            rows=table_df[["date", "value"]].to_dict("records"),
            row_key="date",
            pagination=12,
        ).classes("w-full")

    vm.load_forecast()
    air_quality_figure()
    air_quality_table()