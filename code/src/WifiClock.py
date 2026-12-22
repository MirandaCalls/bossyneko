import time

CONNECT_TIMEOUT_SECONDS = 15

def syncClock():
    """Set the clock (to UTC) over Wi-Fi. Returns False if that isn't possible."""
    try:
        import network # type: ignore
        import ntptime # type: ignore
        from wifi_secrets import WIFI_SSID, WIFI_PASSWORD # type: ignore
    except ImportError:
        # No Wi-Fi on this board, or Wi-Fi hasn't been set up
        return False

    wlan = network.WLAN(network.STA_IF)
    try:
        wlan.active(True)
        wlan.connect(WIFI_SSID, WIFI_PASSWORD)
        for _ in range(CONNECT_TIMEOUT_SECONDS):
            if wlan.isconnected():
                break
            time.sleep(1)
        else:
            print("Wi-Fi connection timed out")
            return False

        ntptime.settime()
        return True
    except Exception as error:
        # A network problem should never stop the reminder from working
        print("Clock sync failed:", error)
        return False
    finally:
        wlan.active(False)
