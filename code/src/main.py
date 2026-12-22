import random
import time
import config
from CatLed import CatLed
from DailySchedule import DailySchedule
from LocalTime import localTime
from RgbButton import RgbButton
from WifiClock import isWifiSetUp, syncClock

ERROR_COLOR = (255, 0, 0)
ERROR_RETRY_SECONDS = 60
RETRY_SYNC_MS = 60 * 60 * 1000
RESYNC_MS = 24 * 60 * 60 * 1000

def main():
    color = (0, 0, 0)
    awake = False

    button = RgbButton(18, 19, 20, 21)
    button.turnOffLight()
    catLed = CatLed(2)
    catLed.assignColor(0, 0, 0)

    def wakeUpNeko():
        nonlocal color, awake
        color = randomColor()
        print("Waking up with color", color)
        button.assignColor(color[0], color[1], color[2])
        awake = True

    def sleep():
        nonlocal awake
        print("Button pressed")
        awake = False
        button.turnOffLight()

    usesWifi = isWifiSetUp()
    if usesWifi:
        # Stay solid red until the time is known. The button does nothing yet.
        while not syncClock():
            button.assignColor(*ERROR_COLOR)
            catLed.assignColor(*ERROR_COLOR)
            time.sleep(ERROR_RETRY_SECONDS)

        button.turnOffLight()
        catLed.assignColor(0, 0, 0)

    lastSync = time.ticks_ms()
    syncInterval = RESYNC_MS

    def now():
        return localTime(time.time()) if usesWifi else time.time()

    # Without Wi-Fi, wake at the time of day the box was plugged in
    schedule = DailySchedule(configuredWakeSecond() if usesWifi else now())
    button.setSwitchReleaseHandler(sleep)

    while True:
        if schedule.isDue(now()) and not awake:
            wakeUpNeko()

        if awake:
            pulseCat(catLed, color, lambda: awake)
            continue

        # Done here on every pass so a press can never leave the cat dimly lit
        catLed.assignColor(0, 0, 0)

        # Correct clock drift. This can block for a while, so only do it while
        # the cat is asleep. If it fails the clock is still close enough to use.
        if usesWifi and time.ticks_diff(time.ticks_ms(), lastSync) >= syncInterval:
            syncInterval = RESYNC_MS if syncClock() else RETRY_SYNC_MS
            lastSync = time.ticks_ms()

        time.sleep(1)

def configuredWakeSecond():
    """The configured wake time as a local second of the day."""
    return config.WAKE_HOUR * 3600 + config.WAKE_MINUTE * 60

def pulseCat(catLed, color, isAwake):
    """Fade the cat in and out once, stopping early if it falls asleep."""
    for i in range(0, 2 * 256, 8):
        if not isAwake():
            return

        val = i if i < 256 else 511 - i
        catLed.assignColor(
            color[0] * val // 255,
            color[1] * val // 255,
            color[2] * val // 255
        )
        time.sleep(0.05)

def randomColor():
    """Pick a random spot on the color wheel, so it's always bright and vivid."""
    section, position = divmod(random.randint(0, 6 * 255 - 1), 255)
    rising, falling = position, 255 - position
    return (
        (255, rising, 0),  # red to yellow
        (falling, 255, 0), # yellow to green
        (0, 255, rising),  # green to cyan
        (0, falling, 255), # cyan to blue
        (rising, 0, 255),  # blue to magenta
        (255, 0, falling), # magenta to red
    )[section]

if __name__ == "__main__":
    main()
