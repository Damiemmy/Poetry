.PHONY:install
install:
	poetry install

.PHONY:run
run:
	python -m core.manage runserver

.PHONY:migrations
migrations:
	python -m core.manage makemigrations
	

.PHONY:migrate
migrate:
	python -m core.manage migrate

.PHONY:superuser
superuser:
	python -m core.manage createsuperuser

.PHONY:test
test:
	python -m core.manage test

.PHONY:update
update:install migrate;


