
.PHONY: install run test zip

install:
	python -m pip install -r requirements.txt

run:
	python app.py

test:
	pytest -q

zip:
	python -c "import shutil; shutil.make_archive('nemo_guardrails_starter', 'zip', '.')"
