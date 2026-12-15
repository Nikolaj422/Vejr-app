from dataclasses import dataclass, field

import pandas as pd

from model import PARAMETERS, STATIONS
from service import fetch_air_quality, hours_until_now
from Repository import FavoriteRepository, SelectionRepository

# det er det ene sted hvor sidens oplysninger står
@dataclass

class ForecastState:
    station: str = "Copenhagen"
    parameter: str = "CO₂"
    error_message: str = ""
    hourly_data: pd.DataFrame = field(default_factory=pd.DataFrame)
    favorites: list[str] = field(default_factory=list)

# udfører handlingerne og opdatere
class ForecastViewModel:
    def __init__(self) -> None:
        self.state = ForecastState()
        self.favorites = FavoriteRepository()
        self.selection = SelectionRepository()
        # Start med det, brugeren valgte sidst
        self.state.station = self.selection.get_station(default=self.state.station)
        self.state.parameter = self.selection.get_parameter(
            default=self.state.parameter
        )
        self.state.favorites = self.favorites.get_all()

    def load_forecast(self) -> None:
        # giver besked om fejl
        self.state.error_message = ""

        try:
            latitude, longitude = STATIONS[self.state.station]
            hourly = fetch_air_quality(latitude, longitude, forecast_days=1)
            self.state.hourly_data = hours_until_now(hourly)
        except Exception as error:
            print(repr(error))
            self.state.hourly_data = pd.DataFrame()
            self.state.error_message = (
                "Luftkvalitetsdata kunne ikke hentes."
            )
# sand hvis der er mindst en værdi for den valgte parametre
    def has_data(self) -> bool:
        df = self.state.hourly_data
        column = PARAMETERS[self.state.parameter]["column"]
        return not df.empty and bool(df[column].notna().any())
# gemmer valget gennem respostoriy
    def save_selection(self) -> None:
        self.selection.save(self.state.station, self.state.parameter)

    def save_current_station(self) -> None:
        self.favorites.add(self.state.station)
        self.state.favorites = self.favorites.get_all()

    def remove_favorite(self, city: str) -> None:
        self.favorites.remove(city)
        self.state.favorites = self.favorites.get_all()