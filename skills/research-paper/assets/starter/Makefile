# Paper build and checks. Copy this next to your main.tex.
#
# The point of the `check` target is that the compliance, figure, and reference
# checks run every time you build, not the week of the deadline.

PAPER   ?= main
RP      ?= ../skills/research-paper/scripts     # path to the plugin's scripts
VENUE   ?= neurips
COLUMN  ?= 3.25                                 # inches; 7.0 for a full-width float

.PHONY: all check clean figures watch

all: $(PAPER).pdf

$(PAPER).pdf: $(PAPER).tex refs.bib figures
	latexmk -pdf -halt-on-error $(PAPER).tex

figures:
	@[ -d figures ] && $(MAKE) -C figures || true

# Everything the plugin can check mechanically. Non-zero exit on a fatal finding,
# so this is safe to put in CI.
check: $(PAPER).pdf
	python3 $(RP)/check_paper.py $(PAPER).tex $(PAPER).pdf --venue $(VENUE)
	python3 $(RP)/check_references.py refs.bib $(PAPER).tex
	python3 $(RP)/check_figures.py figures/ --column-width $(COLUMN)

# Stricter: fail on anything score-impacting, not only desk-reject risks.
check-strict: $(PAPER).pdf
	python3 $(RP)/check_paper.py $(PAPER).tex $(PAPER).pdf --venue $(VENUE) --fail-on major
	python3 $(RP)/check_references.py refs.bib $(PAPER).tex --fail-on major
	python3 $(RP)/check_figures.py figures/ --column-width $(COLUMN) --fail-on major

watch:
	latexmk -pdf -pvc $(PAPER).tex

clean:
	latexmk -C
	rm -f $(PAPER).bbl $(PAPER).synctex.gz
