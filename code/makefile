# The board's USB port, from PORT in .env. "make install PORT=..." overrides it.
PORT := $(shell sed -n 's/^ *PORT *= *//p' .env 2>/dev/null | tr -d "\"' \r")
ifeq ($(PORT),)
PORT := /dev/ttyACM0
endif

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
	@if [ -f .env ]; then echo "Copying .env"; ampy --port $(PORT) put .env; else echo "No .env file found, so the cat will not use Wi-Fi"; fi

run:
	make install
	ampy --port $(PORT) run -n src/main.py
