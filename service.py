import pandas as pd
import requests

# vi indsætter API-adressen og henter live data
AIR_QUALITY_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"
HOURLY = ["carbon_dioxide", "european_aqi", "nitrogen_dioxide", "pm10", "pm2_5"]

# slår koordinaterne op ud fra et by navn
def fetch_coordinates(address: str) -> tuple[float, float]:
    url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {
        "name": address,
        "count": 1,
        "language": "en",
        "format": "json",
        "countryCode": "DK",
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=(5, 10),
        )
        response.raise_for_status()

    except requests.Timeout as error:
        raise RuntimeError("The coordinate request timed out.") from error

    except requests.ConnectionError as error:
        raise RuntimeError("Could not connect to the geocoding service.") from error

    except requests.HTTPError as error:
        raise RuntimeError(
            f"Geocoding returned HTTP {response.status_code}."
        ) from error

    data = response.json()
    results = data.get("results", [])

    if not results:
        raise ValueError(f"No coordinates were found for {address!r}.")

    location = results[0]

    return (
        float(location["latitude"]),
        float(location["longitude"]),
    )

# koordinater ind og dataframen kommer ud
def fetch_air_quality(
    latitude: float,
    longitude: float,
    forecast_days: int = 1,
    past_days: int = 0,
) -> pd.DataFrame:
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": HOURLY,
        "forecast_days": forecast_days,
        "past_days": past_days,
        "timezone": "Europe/Copenhagen",
    }
    print("waiting for response", flush=True)

    response = requests.get(
        AIR_QUALITY_URL,
        params=params,
        timeout=10,
    )
    response.raise_for_status()
    print("Response received", flush=True)
    data = response.json()

    # den tjekker et tomt svar
    if not data.get("hourly", {}).get("time"):
        raise ValueError("Svaret fra Open-Meteo indeholder ingen data.")

    # data["hourly"] er en liste som bliver en del af dataframe
    hourly_dataframe = pd.DataFrame(data["hourly"])
    hourly_dataframe = hourly_dataframe.rename(columns={"time": "date"})
    hourly_dataframe["date"] = pd.to_datetime(hourly_dataframe["date"])

    return hourly_dataframe

# beholder kun de timer som allerede er gået
def hours_until_now(df: pd.DataFrame) -> pd.DataFrame:

    now = pd.Timestamp.now(tz="Europe/Copenhagen").tz_localize(None)
    return df[df["date"] <= now]


if __name__ == "__main__":
    print(fetch_coordinates("Copenhagen"))
    print(fetch_air_quality(55.6759, 12.5655).head())