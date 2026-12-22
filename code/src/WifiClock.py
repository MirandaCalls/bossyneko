import time

CONNECT_TIMEOUT_SECONDS = 15

def readEnv(path):
    """Read NAME=value lines. Values may be wrapped in quotes."""
    values = {}
    with open(path) as file:
        for line in file:
            line = line.strip()
            if line.startswith("#") or "=" not in line:
                continue

            # Split only once, since passwords can contain "="
            name, value = line.split("=", 1)
            value = value.strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1]

            values[name.strip()] = value

    return values

def isWifiSetUp():
    """True if this board has Wi-Fi and .env has Wi-Fi details."""
    try:
        import network # type: ignore
        return "WIFI_SSID" in readEnv(".env")
    except (ImportError, OSError):
        return False

def syncClock():
    """Set the clock (to UTC) over Wi-Fi. Returns False if that isn't possible."""
    try:
        import network # type: ignore
        import ntptime # type: ignore
    except ImportError:
        # No Wi-Fi on this board
        return False

    try:
        env = readEnv(".env")
        ssid, password = env["WIFI_SSID"], env["WIFI_PASSWORD"]
    except (OSError, KeyError):
        print("Wi-Fi name or password is missing from .env")
        return False

    wlan = network.WLAN(network.STA_IF)
    try:
        wlan.active(True)
        wlan.connect(ssid, password)
        for _ in range(CONNECT_TIMEOUT_SECONDS):
            if wlan.isconnected():
                break
            time.sleep(1)
        else:
            print("Wi-Fi connection timed out")
            return False

        ntptime.settime()
        print("Got the time over Wi-Fi")
        return True
    except Exception as error:
        # A network problem should never stop the reminder from working
        print("Clock sync failed:", error)
        return False
    finally:
        wlan.active(False)
