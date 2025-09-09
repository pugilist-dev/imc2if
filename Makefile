# Makefile

# Define the Python version
PYTHON_VERSION=python3.11

# Define the Poetry installation command
POETRY_INSTALL_URL=https://install.python-poetry.org

# Define the virtual environment directory
VENV_DIR=venv

# Install Poetry
.PHONY:	install-poetry
install-poetry:
	curl	-sSL	$(POETRY_INSTALL_URL)	|	python3	-

# Install production dependencies
.PHONY:	install
install:	install-poetry
	poetry	install

# Install development dependencies
.PHONY:	install-dev
install-dev:	install
	poetry	install	--dev

# Run the project
.PHONY:	run
run:
	poetry	run	python	imc2if/main.py

# Lint the project
.PHONY:	lint
lint:
	poetry	run	flake8	src

# Test the project
.PHONY:	test
test:
	poetry	run	pytest	-p	no:warnings	tests/test_config.py

# Clean the project
.PHONY:	clean
clean:
	rm	-rf	$(VENV_DIR)
	find	.	-type	d	-name	"__pycache__"	-exec	rm	-r	{}	+
	find	.	-type	d	-name	"*.pytest_cache"	-exec	rm	-r	{}	+
	find	.	-type	f	-name	"*.pyc"	-exec	rm	-r	{}	+

# Update dependencies
.PHONY:	update
update:
	poetry	update

# Remove venv
.PHONY:	remove-venv
remove-venv:
	rm	-rf	$(VENV_DIR)

# make venv
.PHONY:	create-venv
create-venv:
	$(PYTHON_VERSION) -m venv $(VENV_DIR)
	. $(VENV_DIR)/bin/activate && \
	pip install --upgrade pip && \
	pip install -r requirements.txt

# activate venv
