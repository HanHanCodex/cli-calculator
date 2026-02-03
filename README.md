# CLI Calculator

A tiny, dependency-free command-line calculator for safe arithmetic expression evaluation.

## Usage

Run an expression directly:

```bash
./calc "2 + 3 * 4"
```

Use module execution:

```bash
python -m calc "(2 + 3) * 4"
```

Start the interactive REPL:

```bash
./calc --repl
```

## Supported Syntax

- Operators: `+`, `-`, `*`, `/`, `**`
- Parentheses
- Unary minus (e.g. `-5`)

The evaluator uses `ast.parse` and only permits safe AST nodes.

## Tests

Run the test suite with:

```bash
python -m unittest
```
