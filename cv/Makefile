# Resume build. Source lives here (cv/ is not published by Hugo); the
# generated page and downloads go to static/cv/, served at $(BASE)/.

NAME    = resume-shiva
OUT     = ../static/cv
BASE   ?= /cv
FONTS   = https://fonts.googleapis.com/css2?family=Lato:ital,wght@0,400;0,700;0,900;1,400&display=swap
CHROME ?= /Applications/Google Chrome.app/Contents/MacOS/Google Chrome
TITLE   = Shivanand Velmurugan - Resume

GENERATED = res/header.html res/footer.html res/style.html

all: html pdf docx

html: $(OUT)/index.html
pdf:  $(OUT)/$(NAME).pdf
docx: $(OUT)/$(NAME).docx

# Download links point at wherever the resume is published. Override for a
# local file:// preview:  make BASE=.
res/%.html: res/%.html.in
	sed -e 's|@@BASE@@|$(BASE)|g' -e 's|@@NAME@@|$(NAME)|g' $< > $@

# CSS is inlined so the published page is a single self-contained file.
res/style.html: res/resume.css
	{ echo '<style>'; cat $<; echo '</style>'; } > $@

$(OUT)/index.html: $(NAME).md res/noindex.html $(GENERATED) | $(OUT)
	pandoc -s -t html5 -o $@ $< \
	    -c "$(FONTS)" \
	    -H res/noindex.html -H res/style.html \
	    -B res/header.html -A res/footer.html \
	    --variable pagetitle="$(TITLE)"

# The two-column layout lives in CSS, so the PDF is printed from the HTML
# rather than generated through LaTeX.
$(OUT)/$(NAME).pdf: $(OUT)/index.html
	"$(CHROME)" --headless --disable-gpu --no-pdf-header-footer \
	    --print-to-pdf=$@ "file://$(abspath $<)"

# Pandoc's docx writer has no CSS, so the layout divs are converted to a Word
# table by the filter, then bordered/shaded into a sidebar by the postprocessor.
$(OUT)/$(NAME).docx: $(NAME).md res/two-column.lua res/docx-layout.py | $(OUT)
	pandoc -t docx --lua-filter=res/two-column.lua -o $@ $<
	python3 res/docx-layout.py $@

$(OUT):
	mkdir -p $@

# The resume is meant to be one page and the content fills it almost exactly,
# so adding a bullet can silently push it to two. Guard against that.
check: $(OUT)/$(NAME).pdf
	@python3 -c "import re,sys; \
	n=len(re.findall(rb'/Type\s*/Page[^s]', open('$<','rb').read())); \
	print('PDF is %d page(s)' % n); \
	sys.exit(0 if n == 1 else 'FAIL: resume must fit one page — adjust the density knobs in res/resume.css')"

.PHONY: all html pdf docx check clean
clean:
	rm -f $(GENERATED) *~ *.log
