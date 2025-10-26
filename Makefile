all: test/test.py
	python3 test/test.py


clean:
	rm -f graph/*.png
	rm -r src/__pycache__/