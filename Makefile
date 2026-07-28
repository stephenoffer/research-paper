.PHONY: test check-self lint-prose sync-human-voice all help

PY      ?= python3
HV_REPO ?= https://github.com/stephenoffer/human-voice.git
HV_DIR  := skills/human-voice
LINTER  := $(HV_DIR)/scripts/detect_ai_prose.py

help:
	@echo "test              run all three test suites (standard library only)"
	@echo "check-self        run both checkers against the bundled fixtures"
	@echo "lint-prose        run the vendored human-voice linter on this repo's docs"
	@echo "sync-human-voice  re-vendor skills/human-voice from upstream"
	@echo "all               test + check-self"

# Behavior, hostile input, and repo consistency.
test:
	$(PY) tests/test_checks.py
	$(PY) tests/test_robustness.py
	$(PY) tests/test_repo.py

# The checkers, run against the fixtures: the bad paper must fail, the clean one pass.
check-self:
	@echo "== bad_paper.tex (expected to fail) =="
	@! $(PY) skills/research-paper/scripts/check_paper.py tests/fixtures/bad_paper.tex \
		--no-info || (echo "FAIL: bad fixture should have tripped a fatal finding"; exit 1)
	@echo "== clean_paper.tex (expected to pass) =="
	@$(PY) skills/research-paper/scripts/check_paper.py tests/fixtures/clean_paper.tex \
		--bib tests/fixtures/refs.bib --no-info
	@echo "== Okabe-Ito palette =="
	@$(PY) skills/research-paper/scripts/check_figures.py \
		--palette "#000000,#E69F00,#56B4E9,#009E73,#F0E442,#0072B2,#D55E00,#CC79A7" \
		--fail-on major
	@echo "== messy.bib (expected to fail) =="
	@! $(PY) skills/research-paper/scripts/check_references.py tests/fixtures/messy.bib \
		--quiet || (echo "FAIL: messy bib should have tripped a fatal finding"; exit 1)
	@echo "== refs.bib (expected to pass) =="
	@$(PY) skills/research-paper/scripts/check_references.py tests/fixtures/refs.bib \
		--no-info
	@echo "== venue registry =="
	@$(PY) skills/research-paper/scripts/check_paper.py --list-venues >/dev/null

# Dogfooding: a repo about prose quality should survive its own linter.
lint-prose:
	$(PY) $(LINTER) --register technical README.md
	$(PY) $(LINTER) --register technical skills/research-paper/SKILL.md

# Re-vendor the human-voice skill. Prints the commit so VENDORED.md can be updated.
sync-human-voice:
	@tmp=$$(mktemp -d) && \
	git clone --depth 1 $(HV_REPO) $$tmp/hv >/dev/null 2>&1 && \
	rm -rf $(HV_DIR).new && cp -r $$tmp/hv/skills/human-voice $(HV_DIR).new && \
	cp $(HV_DIR)/VENDORED.md $(HV_DIR).new/VENDORED.md && \
	rm -rf $(HV_DIR) && mv $(HV_DIR).new $(HV_DIR) && \
	echo "vendored commit: $$(git -C $$tmp/hv rev-parse HEAD)" && \
	echo "update the commit and date in $(HV_DIR)/VENDORED.md" && \
	rm -rf $$tmp

all: test check-self
