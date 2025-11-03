docker-build:
	@docker compose build

docker-up:
	@docker compose up -d

docker-down:
	@docker compose down

test:
	@docker compose run --rm web pytest

run:
	@docker compose up
