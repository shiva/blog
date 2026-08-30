NAME    = resume-shiva
FONTS   = https://fonts.googleapis.com/css2?family=Lato:ital,wght@0,400;0,700;0,900;1,400&display=swap
CHROME ?= /Applications/Google Chrome.app/Contents/MacOS/Google Chrome

all: $(NAME).html symlnk

symlnk:
	rm -f index.html
	ln -s $(NAME).html index.html

%.html: %.md res/resume.css res/header.html res/footer.html
	pandoc -s -t html5 -o $@ $< \
	    -c "$(FONTS)" -c res/resume.css \
	    -B res/header.html -A res/footer.html \
	    --variable pagetitle="Shivanand Velmurugan - Resume"

# The two-column layout lives in CSS, so the PDF is printed from the HTML
# rather than generated through LaTeX.
%.pdf: %.html
	"$(CHROME)" --headless --disable-gpu --no-pdf-header-footer \
	    --print-to-pdf=$@ "file://$(CURDIR)/$<"

%.docx: %.md
	pandoc -t docx -o $@ $<

.PHONY: all symlnk clean
clean:
	rm -f *~ *.log
