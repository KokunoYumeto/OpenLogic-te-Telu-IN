# పెట్టెలు, డైమండ్‌లు
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk -r ../../latexmkrc on whichever tex file you want to compile

.PHONY: FORCE_MAKE all print clean

all: bd-screen-te.pdf bd-print-te.pdf bd-print-cover-te.pdf index.html

print: bd-print-te.pdf bd-print-cover-te.pdf

# the cover reads the number of pages of the print version
bd-print-cover-te.pdf: bd-print-te.pdf

%-te.pdf: %.tex FORCE_MAKE
	latexmk -r ../../latexmkrc $<

# the page of the book on builds.openlogicproject.org, made from README.md
index.html: README.md ../../../../misc/index-template.html bd-screen-te.pdf
	convert bd-screen-te.pdf[0] bd.png
	pandoc --template ../../../../misc/index-template.html -f markdown -t html -o index.html README.md

clean:
	latexmk -r ../../latexmkrc -c bd-screen.tex bd-print.tex bd-print-cover.tex
