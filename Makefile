.PHONY: install lint test run docker-build docker-run compose-up compose-down smoke k8s-dev terraform-validate

install:
	python -m pip install --upgrade pip
	pip install -r requirements.txt -r requirements-dev.txt

lint:
	ruff check .
	black --check .
	test -d terraform && terraform fmt -recursive -check terraform || true

test:
	pytest -q

run:
	uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

docker-build:
	docker build -f docker/Dockerfile -t devsecops-api:local .

docker-run: docker-build
	docker run --rm -p 8000:8000 devsecops-api:local

compose-up:
	docker compose up --build

compose-down:
	docker compose down -v

smoke:
	./scripts/smoke_test.sh http://localhost:8000

k8s-dev:
	kubectl apply -k k8s/overlays/dev

terraform-validate:
	cd terraform/envs/dev && terraform init -backend=false && terraform validate
