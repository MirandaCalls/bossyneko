import random
import time
import config
from CatLed import CatLed
from DailySchedule import DailySchedule
from LocalTime import localTime
from RgbButton import RgbButton
from WifiClock import syncClock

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
        button.assignColor(color[0], color[1], color[2])
        awake = True

    def sleep():
        nonlocal awake
        awake = False
        button.turnOffLight()

    button.setSwitchReleaseHandler(sleep)

    # Without a synced clock, wake at the time of day the box was plugged in
    synced = syncClock()
    lastSync = time.ticks_ms()
    schedule = DailySchedule(configuredWakeSecond() if synced else time.time())

    def now():
        return localTime(time.time()) if synced else time.time()

    while True:
        if schedule.isDue(now()) and not awake:
            wakeUpNeko()

        if awake:
            pulseCat(catLed, color, lambda: awake)
            continue

        # Done here on every pass so a press can never leave the cat dimly lit
        catLed.assignColor(0, 0, 0)

        # Syncing can block for a while, so only do it while the cat is asleep
        syncInterval = RESYNC_MS if synced else RETRY_SYNC_MS
        if time.ticks_diff(time.ticks_ms(), lastSync) >= syncInterval:
            if syncClock() and not synced:
                synced = True
                schedule.reschedule(configuredWakeSecond(), now())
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
            val if color[0] else 0,
            val if color[1] else 0,
            val if color[2] else 0
        )
        time.sleep(0.05)

def randomColor():
    red = bool(random.randint(0, 1))
    green = bool(random.randint(0, 1))
    blue = bool(random.randint(0, 1))
    if (
        (red == 1 and green == 1 and blue == 1) or
        (red == 1 and green == 0 and blue == 1) or
        (red == 0 and green == 0 and blue == 0)
    ):
        return randomColor()

    return (red, green, blue)

if __name__ == "__main__":
    main()
