# Resume build. Source lives here (cv/ is not published by Hugo); the
# generated page and downloads go to static/cv/, served at $(BASE)/.

NAME    = resume-shiva
OUT     = ../static/cv
BASE   ?= /cv
# Lato for print/PDF; Hanken Grotesk + JetBrains Mono match the rest of shiv.me on screen.
FONTS   = https://fonts.googleapis.com/css2?family=Lato:ital,wght@0,400;0,700;0,900;1,400&family=Hanken+Grotesk:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap
CHROME ?= /Applications/Google Chrome.app/Contents/MacOS/Google Chrome
TITLE   = Shivanand Velmurugan - Resume

GENERATED = res/header.html res/footer.html res/style.html res/reference.docx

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

$(OUT)/index.html: $(NAME).md res/resume.lua res/noindex.html $(GENERATED) | $(OUT)
	pandoc -s -t html5 --section-divs -o $@ $< \
	    --lua-filter res/resume.lua \
	    -M lang=en \
	    -c "$(FONTS)" \
	    -H res/noindex.html -H res/style.html \
	    -B res/header.html -A res/footer.html \
	    --variable pagetitle="$(TITLE)"

# The two-column layout lives in CSS, so the PDF is printed from the HTML
# rather than generated through LaTeX.
$(OUT)/$(NAME).pdf: $(OUT)/index.html
	"$(CHROME)" --headless --disable-gpu --no-pdf-header-footer \
	    --print-to-pdf=$@ "file://$(abspath $<)"

# Word has no CSS: the look comes from a reference doc whose styles mirror
# res/resume.css, and res/resume.lua tags paragraphs with those styles.
res/reference.docx: res/make-reference.py
	python3 $< $@

$(OUT)/$(NAME).docx: $(NAME).md res/resume.lua res/reference.docx res/docx-post.py | $(OUT)
	pandoc -t docx -o $@ $< \
	    --lua-filter res/resume.lua \
	    --reference-doc res/reference.docx
	python3 res/docx-post.py $@ "$(TITLE)" "Shivanand Velmurugan"

$(OUT):
	mkdir -p $@

# Two pages is the target for an executive resume. Guard against a third,
# which is where a resume starts getting skimmed instead of read.
check: $(OUT)/$(NAME).pdf
	@python3 res/pagecheck.py $<

.PHONY: all html pdf docx check clean
clean:
	rm -f $(GENERATED) *~ *.log
