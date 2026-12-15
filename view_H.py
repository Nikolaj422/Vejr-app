# det her er veiw til vores historiske dataher sker det samme som for vores live data veiw her er det bare stedet for med nogle udvalgte dage
import plotly.express as px
from nicegui import ui

from model import HISTORY_DAYS, PARAMETERS, STATIONS
from viewmodel_H import HistoryViewModel


def history_view() -> None:

    vm = HistoryViewModel()

    def update_history() -> None:
        vm.save_selection()
        vm.load_history()
        history_figure.refresh()

    def change_parameter() -> None:
        vm.save_selection()
        history_figure.refresh()

    ui.label("Historik").classes("text-2xl font-bold")
    ui.label().bind_text_from(
        vm.state, "station", backward=lambda s: f"Luftkvalitet i {s} bagud i tid"
    ).classes("text-gray-500")

    with ui.card().classes("w-full"):
        with ui.row().classes("items-center"):
            station_selection = ui.select(
                options=list(STATIONS.keys()),
                value=vm.state.station,
                label="By",
            ).classes("w-48")
            station_selection.bind_value_to(vm.state, "station")
            station_selection.on_value_change(update_history)

            parameter_selection = ui.toggle(
                list(PARAMETERS.keys()),
                value=vm.state.parameter,
            )
            parameter_selection.bind_value_to(vm.state, "parameter")
            parameter_selection.on_value_change(change_parameter)

            days_selection = ui.select(
                options=HISTORY_DAYS,
                value=vm.state.past_days,
                label="Dage tilbage",
            ).classes("w-32")
            days_selection.bind_value_to(vm.state, "past_days")
            # Et andet antal dage kræver en ny forespørgsel
            days_selection.on_value_change(update_history)

    @ui.refreshable
    def history_figure() -> None:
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
            title=(
                f"{vm.state.parameter} i {vm.state.station} "
                f"de seneste {vm.state.past_days} dage"
            ),
            labels={
                "date": "Tidspunkt",
                parameter["column"]: f"{vm.state.parameter} ({parameter['unit']})",
            },
        )
        ui.plotly(fig).classes("w-full h-96")

    vm.load_history()
    history_figure()