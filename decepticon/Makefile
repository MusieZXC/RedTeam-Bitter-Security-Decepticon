.PHONY: dev dogfood build clean

build:
	docker-compose build

dev:
	docker-compose up -d postgres litellm neo4j
	pip install -e .

dogfood: build dev
	decepticon onboard
	decepticon

clean:
	docker-compose down -v
	rm -rf *.egg-info build dist
