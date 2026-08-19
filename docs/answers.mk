########################################################################################################################
# Shared rules for the per-year encrypted answer files.
#
# Include this file from a "docs/<year>/answers/Makefile":
#
#     include ../../answers.mk
#
# The passphrase is intentionally committed in cleartext: the encryption
# is a spoiler shield for casual repo browsing, not a secrecy mechanism.
########################################################################################################################

PLAINTEXT_KEY = theurdahesayopensesame

########################################################################################################################
# `make help` Needs to be first so it is ran when just `make` is called
########################################################################################################################

.PHONY: help
help: # Show this help screen
	@grep -hE '^[a-zA-Z_-]+:.*# .*$$' ${MAKEFILE_LIST} |\
	sort -k1,1 |\
	awk 'BEGIN {FS = ":.*?# "}; {printf "\033[1m%-30s\033[0m %s\n", $$1, $$2}'

.PHONY: clean
clean: # Clean plaintext answers
	rm -f ./answer_day_*.md

########################################################################################################################

.PHONY: encrypt
encrypt: # Encrypt every plaintext answer file
	@for f in ./answer_day_*.md; do \
		[ -e "$$f" ] || continue; \
		echo "Encrypting $$f ..."; \
		gpg --batch --yes -c --armor --passphrase "$(PLAINTEXT_KEY)" "$$f" \
			|| exit 1; \
	done

.PHONY: decrypt
decrypt: # Decrypt every encrypted answer file
	@for f in ./answer_day_*.md.asc; do \
		[ -e "$$f" ] || continue; \
		echo "Decrypting $$f ..."; \
		gpg --batch -d --passphrase "$(PLAINTEXT_KEY)" "$$f" \
			> "$${f%.asc}.tmp" \
			|| { rm -f "$${f%.asc}.tmp"; exit 1; }; \
		mv "$${f%.asc}.tmp" "$${f%.asc}"; \
	done
