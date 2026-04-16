.PHONY: test fmt lint demo

test:
	pytest

demo:
	@echo "Create a run with:"
	@echo "  eed init-run --task examples/contracts/uart_tx.task.yaml --design examples/contracts/uart_tx.design.yaml"
