.PHONY: html

DATA?=$(HOME)/.hbst/store.json
OUT?=board.html

html:
	python scripts/export_board.py -d $(DATA) -o $(OUT)

