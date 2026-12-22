# Override if your board is on another port, e.g. make install PORT=/dev/ttyACM1
PORT ?= /dev/ttyACM0

install:
	python3 tools/detect_timezone.py > src/time_zone.py
	ampy --port $(PORT) put src/main.py
	ampy --port $(PORT) put src/RgbButton.py
	ampy --port $(PORT) put src/CatLed.py
	ampy --port $(PORT) put src/DailySchedule.py
	ampy --port $(PORT) put src/WifiClock.py
	ampy --port $(PORT) put src/LocalTime.py
	ampy --port $(PORT) put src/time_zone.py
	ampy --port $(PORT) put src/config.py
	if [ -f .env ]; then ampy --port $(PORT) put .env; else echo "No .env file found, so the cat will not use Wi-Fi"; fi

run:
	make install
	ampy --port $(PORT) run -n src/main.py
