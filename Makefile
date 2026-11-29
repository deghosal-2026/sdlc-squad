.PHONY: lint sync bundles check-bundles check-links check-frontmatter check-kit test security gate build upload check clean

# test: the CLI test + the doc tests.
test:
	python3 tests/cli/test_prompt.py
	python3 tests/cli/test_load_order.py
	python3 tests/cli/test_verbs.py
	python3 tests/cli/test_pack.py
	python3 tests/cli/test_tools.py
	python3 tests/docs/test_doc_checks.py
	python3 tests/docs/test_docs_index.py
	python3 tests/docs/test_frontmatter_yaml.py
	python3 tests/docs/test_raci_mirror.py
	python3 tests/docs/test_kit_checks.py
	python3 tests/lint/test_lint.py
	python3 tests/lint/test_ledger.py
	python3 tests/lint/test_trace.py
	python3 tests/scrub/test_scrub.py
	python3 tests/calc/test_calc.py

# gate: the release gate — bundles fresh, links resolve, frontmatter valid, tests pass.
gate: check-bundles check-links check-frontmatter check-kit check-sync test

# check-kit: built skills have evidence; every schema is bound (L5).
check-kit:
	python3 scripts/check-kit.py

# lint: check an artifact's shape (L1). Usage: make lint FILE=reply.md SKILL=sdm/standup-execution
lint:
	python3 scripts/lint-artifact.py $(FILE) --skill $(SKILL)

# check-links: fail on any broken relative Markdown link (I7).
check-links:
	python3 scripts/check-links.py

# check-frontmatter: fail on any roles/ or skills/ frontmatter violation (I7).
check-frontmatter:
	python3 scripts/check-frontmatter.py

# security: scan the tree + git history for secrets (release gate, Phase 7).
security:
	trufflehog filesystem --no-update --fail .
	gitleaks detect --no-banner --redact

# bundles: generate usage/bundles/ (one paste per skill) from the canonical files.
# Generated artifacts, committed so pip users receive them; `make check-bundles`
# guards freshness.
bundles:
	scripts/build-bundles.sh

# check-bundles: fail if usage/bundles/ is stale vs the canonical files.
check-bundles:
	@tmp=$$(mktemp -d) && \
	 scripts/build-bundles.sh "$$tmp" >/dev/null && \
	 if diff -r usage/bundles "$$tmp" >/dev/null; then \
	   echo "bundles: fresh"; rm -rf "$$tmp"; \
	 else \
	   echo "bundles: STALE — run 'make bundles'"; diff -rq usage/bundles "$$tmp"; rm -rf "$$tmp"; exit 1; \
	 fi

# sync: generate the package copy of the kit (build artifact, gitignored —
# the repo root stays the single canonical copy; nothing is edited here).
# Ships kit content only (D15): no docs/*-plans/ release plans, no field-test/.
# NOTE: no trailing slashes on the source dirs — rsync would flatten them.
sync:
	rm -rf sdlc_squad/kit
	rsync -a --delete --exclude '.git/' --exclude '*-plans/' --exclude '__pycache__/' --exclude '.DS_Store' \
		README.md WHAT-THIS-IS.md AGENTS.md CONVENTIONS.md ROADMAP.md CHANGELOG.md \
		CONTRIBUTING.md CODE_OF_CONDUCT.md SECURITY.md SUPPORT.md LICENSE \
		usage docs roles skills shared tests \
		sdlc_squad/kit/

# check-sync: fail if a local sdlc_squad/kit copy is older than the kit sources (a pip install of
# the checkout would ship it). Absent copy is fine; `make sync` makes one.
check-sync:
	@if [ -d sdlc_squad/kit ]; then \
	  for d in usage docs roles skills shared tests; do \
	    diff -rq --exclude '*-plans' --exclude '__pycache__' --exclude '.DS_Store' $$d sdlc_squad/kit/$$d >/dev/null || { echo "check-sync: sdlc_squad/kit/$$d is stale — run 'make sync'"; exit 1; }; \
	  done; \
	  for f in README.md WHAT-THIS-IS.md AGENTS.md CHANGELOG.md; do cmp -s $$f sdlc_squad/kit/$$f || { echo "check-sync: sdlc_squad/kit/$$f is stale — run 'make sync'"; exit 1; }; done; \
	fi; echo "check-sync: fresh"

# build: sync, then sdist + wheel
build: sync
	rm -rf build sdlc_squad.egg-info
	python3 -m build

# check: verify the wheel carries the kit before upload
check: build
	python3 -m twine check dist/sdlc_squad-$(shell python3 -c 'import sdlc_squad; print(sdlc_squad.__version__)')*

# upload: check, then publish to PyPI
upload: check
	python3 -m twine upload dist/sdlc_squad-$(shell python3 -c 'import sdlc_squad; print(sdlc_squad.__version__)')*

clean:
	rm -rf dist build *.egg-info sdlc_squad/kit