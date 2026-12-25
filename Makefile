.DEFAULT_GOAL := help

PYTHON ?= python3
STUDY ?= data/my-stealth-study
WORKERS ?= 4
API_KEY_ENV ?= OPENROUTER_API_KEY
BASE_URL ?=
PROMPTS ?=
EXTRA_ARGS ?=

.PHONY: help init new-study dry-run collect validate analyze example test clean

help: ## Show available commands
	@printf "Usage: make <target> [STUDY=%s] [WORKERS=%s]\n\n" "$(STUDY)" "$(WORKERS)"
	@printf "Targets:\n"
	@awk 'BEGIN {FS = ":.*## "} /^[a-zA-Z0-9_-]+:.*## / {printf "  %-12s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

init: ## Install dependencies and configure API keys
	$(PYTHON) -m pip install -r script/requirements.txt
	$(PYTHON) script/setup_env.py

new-study: ## Create study directory from template
	$(PYTHON) script/new_study.py "$(STUDY)"

dry-run: ## Preview pending API collection requests
	$(PYTHON) script/collect_chat_completions.py \
		--study "$(STUDY)" \
		$(if $(PROMPTS),--prompts "$(PROMPTS)",--all-prompts) \
		--all-sources \
		--dry-run \
		$(EXTRA_ARGS)

collect: ## Collect model responses via API
	@set -a; [ -f .env ] && . ./.env; set +a; \
	$(PYTHON) script/collect_chat_completions.py \
		--study "$(STUDY)" \
		$(if $(PROMPTS),--prompts "$(PROMPTS)",--all-prompts) \
		--all-sources \
		--workers "$(WORKERS)" \
		--api-key-env "$(API_KEY_ENV)" \
		$(if $(BASE_URL),--base-url "$(BASE_URL)") \
		$(EXTRA_ARGS)

validate: ## Check study corpus integrity and overlap
	$(PYTHON) script/analyze.py --study "$(STUDY)" validate

analyze: ## Run stylometry fingerprint analysis
	$(PYTHON) script/analyze.py --study "$(STUDY)" run

example: ## Validate preserved ox-alpha case study
	$(PYTHON) script/analyze.py --study example/ox-alpha validate

test: ## Run smoke test suite
	$(PYTHON) -m unittest discover -s tests -v

clean: ## Remove Python cache and temporary files
	find . -not -path './.git/*' -type d \( -name '__pycache__' -o -name '.mplconfig' \) -prune -exec rm -rf {} +
	find . -not -path './.git/*' -type f -name '*.py[cod]' -delete
