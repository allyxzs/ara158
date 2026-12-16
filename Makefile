.PHONY: test demo grafico serve assets check clean

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara158 demo

grafico:
	./bin/ara158 grafico assets/grafico.svg

serve:
	./bin/ara158 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara158 grafico grafico-check.svg
	diff assets/grafico.svg grafico-check.svg
	rm -f grafico-check.svg
	./bin/ara158 demo > /dev/null
	./bin/ara158 estudar exemplo/estudo.json > /dev/null

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
