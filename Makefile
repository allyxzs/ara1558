.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1558 demo
grafico:
	./bin/ara1558 grafico assets/grafico.svg
serve:
	./bin/ara1558 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1558 grafico /tmp/ara1558-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1558-grafico-check.svg
	./bin/ara1558 demo > /dev/null
	./bin/ara1558 assembly exemplo/assembly.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
