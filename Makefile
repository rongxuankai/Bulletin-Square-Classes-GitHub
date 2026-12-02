PYTHON ?= python3
.PHONY: check paper

check:
	$(PYTHON) supplement/verify.py > supplement/actual-output.txt
	diff -u supplement/expected-output.txt supplement/actual-output.txt
	@echo "Verification passed."

paper:
	cd manuscript && pdflatex -halt-on-error -interaction=nonstopmode main.tex
	cd manuscript && bibtex main
	cd manuscript && pdflatex -halt-on-error -interaction=nonstopmode main.tex
	cd manuscript && pdflatex -halt-on-error -interaction=nonstopmode main.tex
