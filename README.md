# 煩い猫 (Bossy Cat)

This silly project is an 3D-printed lucky cat statue that will light up once every day and will "fall back asleep" once you press the button on its pedestal. It's an over-engineered way for me to remind myself to help my cat out, like cleaning the litter box and refilling the cat feeder. For now, only the cat statue and arcade button will light up, but in the future I might add a speaker that makes meowing sounds with increasing frequency until the button is pressed.

## Project Components
 - [maneki-neko -lucky cat-](https://www.thingiverse.com/thing:923097) from Thingiverse
 - Pedestal designed in FreeCAD for mounting the cat, buttons and storing electronics
 - Raspberry Pi Pico
 - Arcade button from Google AIY voice kit

## Setting the Reminder Time
The cat lights up when it gets power, then once a day after that. Pressing the button while the cat is asleep does nothing.

 - **With a Pico W or Pico 2 W on Wi-Fi:** set `WAKE_HOUR` and `WAKE_MINUTE` in `code/src/config.py`. Copy `code/src/wifi_secrets.example.py` to `code/src/wifi_secrets.py` and fill in your network. The clock is set over the internet at power-on and once a day.
 - **Without Wi-Fi:** the cat wakes up every day at the time it was plugged in. If Wi-Fi is set up but unavailable, it does this until an hourly retry succeeds.

Run `make install` from `code/` to copy everything to the board, then unplug it and plug it back in. This also copies your computer's time zone and daylight saving rules, so the reminder stays at the same local time all year. Run it again if you move to another time zone or the rules change.
