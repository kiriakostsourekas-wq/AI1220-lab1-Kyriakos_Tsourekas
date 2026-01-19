# Receipt Extractor

This project extracts structured information from receipt images using the OpenAI API. It reads images from a directory and prints a JSON object for each receipt containing:
- date
- amount
- vendor
- category

## Setup

1) Create and activate a virtual environment:

```sh
python -m venv .venv
source .venv/bin/activate
```

2) Install dependencies:

```sh
python -m pip install -r app/requirements.txt
```

## Run

Set the API key in your environment, then run the app:

```sh
source COMMAND_API_OPENAI.txt
PYTHONPATH=src .venv/bin/python -m receipt_app.main app/receipts --print
```

Or use the Makefile:

```sh
make run DIR=app/receipts
```

Replace `app/receipts` with the path to your receipt image directory.

## Repository

https://github.com/kiriakostsourekas-wq/AI1220-lab1-Kyriakos_Tsourekas
