install:
	python3 tools/detect_timezone.py > src/time_zone.py
	ampy --port /dev/ttyACM0 put src/main.py
	ampy --port /dev/ttyACM0 put src/RgbButton.py
	ampy --port /dev/ttyACM0 put src/CatLed.py
	ampy --port /dev/ttyACM0 put src/DailySchedule.py
	ampy --port /dev/ttyACM0 put src/WifiClock.py
	ampy --port /dev/ttyACM0 put src/LocalTime.py
	ampy --port /dev/ttyACM0 put src/time_zone.py
	ampy --port /dev/ttyACM0 put src/config.py
	if [ -f src/wifi_secrets.py ]; then ampy --port /dev/ttyACM0 put src/wifi_secrets.py; fi

run:
	make install
	ampy --port /dev/ttyACM0 run -n src/main.py
