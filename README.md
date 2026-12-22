# 煩い猫 (Bossy Cat)

This silly project is an 3D-printed lucky cat statue that will light up once every day and will "fall back asleep" once you press the button on its pedestal. It's an over-engineered way for me to remind myself to help my cat out, like cleaning the litter box and refilling the cat feeder. For now, only the cat statue and arcade button will light up, but in the future I might add a speaker that makes meowing sounds with increasing frequency until the button is pressed.

## Project Components
 - [maneki-neko -lucky cat-](https://www.thingiverse.com/thing:923097) from Thingiverse
 - Pedestal designed in FreeCAD for mounting the cat, buttons and storing electronics
 - Raspberry Pi Pico
 - Arcade button from Google AIY voice kit

## Setting Up a New Computer
These steps are for Linux or macOS. You need `git`, `make` and Python 3.

 1. Clone this repository and go to the `code` folder.
 2. Install [ampy](https://github.com/scientifichackers/ampy), which copies files to the board: `pipx install adafruit-ampy`
 3. Copy `.env.example` to `.env` and fill in your Wi-Fi details.
 4. Plug the board in over USB and find its port. It is usually `/dev/ttyACM0` on Linux (`ls /dev/ttyACM*`) or `/dev/cu.usbmodem...` on macOS (`ls /dev/cu.usbmodem*`).
 5. Run `make install`, or `make install PORT=/dev/your-port` if the port isn't `/dev/ttyACM0`. Then unplug the board and plug it back in.

If Linux says "permission denied" for the port, run `sudo usermod -aG dialout $USER`, then log out and back in. Some distributions call the group `uucp`.

**New or blank board:** install MicroPython first. Hold the BOOTSEL button while plugging the board in, then copy the `.uf2` file for your exact board onto the drive that appears: [Pico W](https://micropython.org/download/RPI_PICO_W/) or [Pico 2 W](https://micropython.org/download/RPI_PICO2_W/).

**Optional tools:** [Pyright](https://github.com/microsoft/pyright) checks the code (`npx pyright` from `code/`, needs Node.js), and [FreeCAD](https://www.freecad.org/) opens `cad/box.FCStd`.

## Setting the Reminder Time
The cat lights up when it gets power, then once a day after that. Pressing the button while the cat is asleep does nothing.

 - **With a Pico W or Pico 2 W on Wi-Fi:** set `WAKE_HOUR` and `WAKE_MINUTE` in `code/src/config.py`. Copy `code/.env.example` to `code/.env` and fill in your network. The clock is set over the internet at power-on and once a day.
 - **Without Wi-Fi:** the cat wakes up every day at the time it was plugged in. This is used when there was no `.env` file to install.

**Solid red cat and button:** the cat can't get the time over Wi-Fi. It retries about once a minute and goes back to normal once it connects. If it stays red, check the name and password in `code/.env` and run `make install` again. The Pico only supports 2.4 GHz networks.

Run `make install` from `code/` to copy everything to the board, then unplug it and plug it back in. This also copies your computer's time zone and daylight saving rules, so the reminder stays at the same local time all year. Run it again if you move to another time zone or the rules change.
