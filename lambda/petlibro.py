"""Minimal client for PETLIBRO's unofficial cloud API (main PETLIBRO app).

Request format follows the community project praveensharma/HomebridgeLibro (MIT).
"""
import hashlib
import json
import uuid
from urllib import request

BASE_URL = "https://api.us.petlibro.com"
APP_ID = 1
APP_SN = "c35772530d1041699c87fe62348507a8"
APP_VERSION = "1.8.20"
TIMEOUT = 2.5  # Alexa gives the whole reply about 8 seconds


class PetlibroError(Exception):
    """Nothing was dispensed."""


class FeedUnconfirmed(Exception):
    """The feed command was sent but no answer came back."""


def _post(path, body, timezone, token=None):
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "Accept-Language": "en-US",
        "User-Agent": "PetLibro/" + APP_VERSION,
        "source": "ANDROID",
        "language": "EN",
        "version": APP_VERSION,
        "timezone": timezone,
    }
    if token:
        headers["token"] = token
    req = request.Request(BASE_URL + path, json.dumps(body).encode(), headers, method="POST")
    with request.urlopen(req, timeout=TIMEOUT) as resp:
        return json.loads(resp.read().decode())


def _data(result, step):
    if not isinstance(result, dict) or result.get("code") != 0:
        msg = result.get("msg") if isinstance(result, dict) else result
        raise PetlibroError("%s failed: %s" % (step, msg))
    return result.get("data")


def _login(cfg):
    body = {
        "appId": APP_ID,
        "appSn": APP_SN,
        "country": cfg.COUNTRY,
        "email": cfg.EMAIL,
        "password": hashlib.md5(cfg.PASSWORD.encode()).hexdigest(),
        "phoneBrand": "",
        "phoneSystemVersion": "",
        "timezone": cfg.TIMEZONE,
        "thirdId": None,
        "type": None,
    }
    data = _data(_post("/member/auth/login", body, cfg.TIMEZONE), "Login")
    if not data or not data.get("token"):
        raise PetlibroError("Login returned no token")
    return data["token"]


def _find_feeder(cfg, token):
    if cfg.DEVICE_SN:
        return cfg.DEVICE_SN
    devices = _data(_post("/device/device/list", {}, cfg.TIMEZONE, token), "Device list") or []
    serials = [d.get("deviceSn") for d in devices if d.get("deviceSn")]
    if len(serials) == 1:
        return serials[0]
    if not serials:
        raise PetlibroError("No devices on this account. Share the feeder with it first.")
    for d in devices:  # printed to the skill's logs so you can pick one
        print("Device:", d.get("name") or d.get("deviceName"), d.get("productName"), d.get("deviceSn"))
    raise PetlibroError("Several devices found. Set DEVICE_SN in config.py.")


def feed(cfg, rounds):
    """Dispense `rounds` portions once. Never retries, to avoid double feeding."""
    try:
        token = _login(cfg)
        serial = _find_feeder(cfg, token)
    except PetlibroError:
        raise
    except Exception as exc:
        raise PetlibroError("Could not reach PETLIBRO: %r" % exc)

    body = {"deviceSn": serial, "grainNum": rounds, "requestId": uuid.uuid4().hex}
    try:
        result = _post("/device/device/manualFeeding", body, cfg.TIMEZONE, token)
    except Exception as exc:
        raise FeedUnconfirmed(repr(exc))
    if result != 0:
        _data(result, "Feeding")
