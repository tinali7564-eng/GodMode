.PHONY: build-backend build-ml run-backend run-ml

build-backend:
	docker build -t ideology-audit-backend:latest -f backend/Dockerfile ./backend

build-ml:
	docker build -t ideology-audit-ml:latest -f backend/ml_service/Dockerfile ./backend

run-backend:
	docker run --rm -p 8080:8080 ideology-audit-backend:latest

run-ml:
	docker run --rm -p 8081:8080 ideology-audit-ml:latest
