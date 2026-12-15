# det her er viewmodel til vores historiske data, her sker det samme som for vores live data veiwmodel her er det bare stedet for med nogle udvalgte dage
from dataclasses import dataclass, field

import pandas as pd

from model import PARAMETERS, STATIONS
from service import fetch_air_quality, hours_until_now
from Repository import SelectionRepository


@dataclass
class HistoryState:
    station: str = "Copenhagen"
    parameter: str = "CO₂"
    past_days: int = 7
    error_message: str = ""
    hourly_data: pd.DataFrame = field(default_factory=pd.DataFrame)


class HistoryViewModel:
    def __init__(self) -> None:
        self.state = HistoryState()
        self.selection = SelectionRepository()
        # Start med det, brugeren valgte sidst
        self.state.station = self.selection.get_station(default=self.state.station)
        self.state.parameter = self.selection.get_parameter(
            default=self.state.parameter
        )

    def load_history(self) -> None:
        self.state.error_message = ""

        try:
            latitude, longitude = STATIONS[self.state.station]
            hourly = fetch_air_quality(
                latitude,
                longitude,
                forecast_days=1,
                past_days=self.state.past_days,
            )

            self.state.hourly_data = hours_until_now(hourly)
        except Exception as error:
            print(repr(error))
            self.state.hourly_data = pd.DataFrame()
            self.state.error_message = (
                "Historiske data kunne ikke hentes."
            )

    def has_data(self) -> bool:
        df = self.state.hourly_data
        column = PARAMETERS[self.state.parameter]["column"]
        return not df.empty and bool(df[column].notna().any())

    def save_selection(self) -> None:
        self.selection.save(self.state.station, self.state.parameter)