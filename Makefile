.PHONY: up down logs test venv install

up:
	docker compose up -d --build

down:
	docker compose down

logs:
	docker compose logs -f --tail=100

venv:
	python3 -m venv .venv

install:
	. .venv/bin/activate && pip install -r requirements.txt

test:
	. .venv/bin/activate && pytest
