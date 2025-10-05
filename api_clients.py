import random
import requests
from datetime import timedelta, date

def demo_fetch_et(lat, lon, the_date):
    """Offline demo mode: generates a deterministic ET value."""
    seed = int(abs(lat*1000 + lon*1000 + int(the_date.strftime('%Y%m%d')))) % 1000000
    rnd = random.Random(seed)
    et = round(1.0 + rnd.random()*5.0, 2)  # ET between 1 and 6 mm/day
    if et < 2.0:
        status = "Low"
        advice = "Reduced ET. Irrigate less often; monitor soil moisture."
    elif et < 4.0:
        status = "Normal"
        advice = "Conditions normal. Continue your irrigation schedule."
    else:
        status = "High"
        advice = "High ET. Soil drying quickly, consider more irrigation."
    return {
        "lat": lat, "lon": lon, "date": the_date.isoformat(),
        "et_mm_day": et, "status": status, "advice": advice
    }


def live_fetch_et_nasa_power(lat, lon, the_date):
    """NASA POWER example — daily data fetch and simple ET proxy."""
    start = the_date.strftime("%Y%m%d")
    end = start
    url = (
        "https://power.larc.nasa.gov/api/temporal/daily/point"
        f"?parameters=T2M_MAX,T2M_MIN,PRECTOTCORR&community=ag&latitude={lat}&longitude={lon}"
        f"&start={start}&end={end}&format=JSON"
    )
    r = requests.get(url, timeout=10)
    r.raise_for_status()
    j = r.json()
    params = j.get("properties", {}).get("parameter", {})

    date_key = str(start)
    tmax = params.get("T2M_MAX", {}).get(date_key, -999.0)
    tmin = params.get("T2M_MIN", {}).get(date_key, -999.0)
    precip = params.get("PRECTOTCORR", {}).get(date_key, 0.0)

    # if NASA returns -999.0 → no data
    if tmax == -999.0 or tmin == -999.0:
        raise RuntimeError("NASA POWER returned no valid data for this date")

    tavg = (tmax + tmin) / 2.0
    # very simple ET proxy (not scientific)
    et = round(max(0.3, 0.08 * tavg - 0.03 * precip + 0.7), 2)

    if et < 2.0:
        status = "Low"
        advice = "Reduced ET - consider saving water."
    elif et < 4.0:
        status = "Normal"
        advice = "ET normal, continue as planned."
    else:
        status = "High"
        advice = "High ET - soil drying faster, irrigate more."
    return {
        "lat": lat, "lon": lon, "date": the_date.isoformat(),
        "et_mm_day": et, "status": status, "advice": advice,
        "nasa_power_sample": {"tmax": tmax, "tmin": tmin, "precip": precip}
    }


def safe_fetch_et(lat, lon, the_date, mode="demo"):
    """Safe wrapper that chooses between demo/live and falls back if needed."""
    if mode == "demo":
        return demo_fetch_et(lat, lon, the_date)
    try:
        return live_fetch_et_nasa_power(lat, lon, the_date)
    except Exception as e:
        # fallback to demo
        return demo_fetch_et(lat, lon, the_date)
