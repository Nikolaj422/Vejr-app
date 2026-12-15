from nicegui import app

from model import PARAMETERS, STATIONS


class FavoriteRepository:

    KEY = "favorites"

    def get_all(self) -> list[str]:
        favorites = app.storage.user.get(self.KEY, [])
        # En gemt by, der ikke findes i STATIONS mere, bliver ikke vist
        return [city for city in favorites if city in STATIONS]
# tilføjer byen hvis den ikke allerede er favorit
    def add(self, city: str) -> None:
        favorites = self.get_all()
        if city not in favorites:
            favorites.append(city)
            app.storage.user[self.KEY] = favorites

    def remove(self, city: str) -> None:
        favorites = self.get_all()
        if city in favorites:
            favorites.remove(city)
            app.storage.user[self.KEY] = favorites


class SelectionRepository:

# henter den gemte by
    def get_station(self, default: str) -> str:
        station = app.storage.user.get("station", default)
        return station if station in STATIONS else default

    def get_parameter(self, default: str) -> str:
        parameter = app.storage.user.get("parameter", default)
        return parameter if parameter in PARAMETERS else default
# gemmer det seneste valg af by
    def save(self, station: str, parameter: str) -> None:
        app.storage.user["station"] = station
        app.storage.user["parameter"] = parameter