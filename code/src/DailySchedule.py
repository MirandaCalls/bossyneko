SECONDS_PER_DAY = 24 * 60 * 60

class DailySchedule:
    """Reports when a daily wake time has passed. Times are in seconds."""

    def __init__(self, wakeSecond):
        self.wakeSecond = wakeSecond
        self.lastDay = None

    def isDue(self, now):
        """True once per day, and on the first call after power-on."""
        day = self._dayNumber(now)
        # ">" so a clock correction backwards can't trigger the same day twice
        if self.lastDay is None or day > self.lastDay:
            self.lastDay = day
            return True

        return False

    def reschedule(self, wakeSecond, now):
        """Change the wake time; the next wake is the first one after now."""
        self.wakeSecond = wakeSecond
        self.lastDay = self._dayNumber(now)

    def _dayNumber(self, now):
        # Days are counted from wake time to wake time instead of from midnight
        return (now - self.wakeSecond) // SECONDS_PER_DAY
