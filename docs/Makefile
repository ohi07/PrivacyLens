SOURCES := $(wildcard PrivacyLens-*.tex)
PDFS := $(SOURCES:.tex=.pdf)

.PHONY: all
all: $(PDFS)

%.pdf: %.tex style.tex team.tex ledger.tex $(wildcard figures/*.tex)
	pdflatex -interaction=nonstopmode -halt-on-error $<
	pdflatex -interaction=nonstopmode -halt-on-error $<
