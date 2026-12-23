from machine import Pin, PWM
import time

LED_FREQUENCY = 1000 # Fast enough that dimming does not flicker
DEBOUNCE_MS = 20 # Short enough to catch a quick tap

class RgbButton:
    def __init__(self, ledNumRed, ledNumGreen, ledNumBlue, switchNum):
        self.ledRed = self.createLed(ledNumRed)
        self.ledGreen = self.createLed(ledNumGreen)
        self.ledBlue = self.createLed(ledNumBlue)
        self.switchPin = Pin(switchNum, Pin.IN, Pin.PULL_UP)
        self.switchPressCallback = None
        self.switchReleaseCallback = None
        # Start as "not pressed" so electrical noise can't look like a release
        self.lastSwitchValue = 1
        self.switchPin.irq(trigger=Pin.IRQ_FALLING | Pin.IRQ_RISING, handler=self.switchHandler)

    def switchHandler(self, _):
        time.sleep_ms(DEBOUNCE_MS)

        currentValue = self.switchPin.value()
        if currentValue == self.lastSwitchValue:
            return

        if self.switchPin.value() == 1 and self.switchReleaseCallback != None:
            self.switchReleaseCallback()
        elif self.switchPressCallback != None:
            self.switchPressCallback()

        self.lastSwitchValue = currentValue

    def setSwitchPressHandler(self, callback):
        self.switchPressCallback = callback

    def setSwitchReleaseHandler(self, callback):
        self.switchReleaseCallback = callback

    def createLed(self, pinNum):
        led = PWM(Pin(pinNum, Pin.OUT))
        led.freq(LED_FREQUENCY)
        self.setBrightness(led, 0)
        return led

    def setBrightness(self, led, brightness):
        """Brightness is 0-255. The LEDs are lit while their pin is low."""
        led.duty_u16(65535 - brightness * 257)

    def assignColor(self, red, green, blue):
        """Each color is 0-255."""
        self.setBrightness(self.ledRed, red)
        self.setBrightness(self.ledGreen, green)
        self.setBrightness(self.ledBlue, blue)

    def turnOffLight(self):
        self.assignColor(0, 0, 0)

    def isButtonPressed(self):
        return self.switchPin.value() == 0

