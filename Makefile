PY := .venv/bin/python
DIR ?= app/receipts

run:
	. COMMAND_API_OPENAI.txt && PYTHONPATH=src $(PY) -m receipt_app.main $(DIR) --print
