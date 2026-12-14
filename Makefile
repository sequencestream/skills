PYTHON ?= python3
REV ?= HEAD
VERSION ?=
DIST ?= dist

ifeq ($(strip $(DIST)),)
$(error DIST must not be empty)
endif

.PHONY: package test clean

package:
	@$(PYTHON) scripts/package_skills.py --rev "$(REV)" --out "$(DIST)" $(if $(VERSION),--version "$(VERSION)")

test:
	$(PYTHON) -B -m unittest discover -s evals -v

clean:
	rm -f -- "$(DIST)"/sequencestream-*.zip "$(DIST)"/sequencestream-*.zip.sha256
