"""Simple CLI calculator module."""

from __future__ import annotations

import argparse
import ast
import sys
from dataclasses import dataclass
from typing import Iterable


class CalculatorError(ValueError):
    """Raised when an expression is invalid or unsafe."""


_ALLOWED_BIN_OPS = (ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Pow)
_ALLOWED_UNARY_OPS = (ast.UAdd, ast.USub)


@dataclass(frozen=True)
class _EvalResult:
    value: float


class _SafeEvaluator(ast.NodeVisitor):
    def visit_Expression(self, node: ast.Expression) -> _EvalResult:  # type: ignore[override]
        return self.visit(node.body)

    def visit_Constant(self, node: ast.Constant) -> _EvalResult:  # type: ignore[override]
        if isinstance(node.value, (int, float)):
            return _EvalResult(float(node.value))
        raise CalculatorError("Only numeric literals are allowed.")

    def visit_BinOp(self, node: ast.BinOp) -> _EvalResult:  # type: ignore[override]
        if not isinstance(node.op, _ALLOWED_BIN_OPS):
            raise CalculatorError("Operator is not supported.")
        left = self.visit(node.left).value
        right = self.visit(node.right).value
        try:
            if isinstance(node.op, ast.Add):
                return _EvalResult(left + right)
            if isinstance(node.op, ast.Sub):
                return _EvalResult(left - right)
            if isinstance(node.op, ast.Mult):
                return _EvalResult(left * right)
            if isinstance(node.op, ast.Div):
                return _EvalResult(left / right)
            if isinstance(node.op, ast.Pow):
                return _EvalResult(left ** right)
        except ZeroDivisionError as exc:
            raise CalculatorError("Division by zero.") from exc
        raise CalculatorError("Operator is not supported.")

    def visit_UnaryOp(self, node: ast.UnaryOp) -> _EvalResult:  # type: ignore[override]
        if not isinstance(node.op, _ALLOWED_UNARY_OPS):
            raise CalculatorError("Unary operator is not supported.")
        operand = self.visit(node.operand).value
        if isinstance(node.op, ast.UAdd):
            return _EvalResult(+operand)
        if isinstance(node.op, ast.USub):
            return _EvalResult(-operand)
        raise CalculatorError("Unary operator is not supported.")

    def generic_visit(self, node: ast.AST) -> _EvalResult:  # type: ignore[override]
        raise CalculatorError(f"Unsupported syntax: {node.__class__.__name__}.")


def evaluate_expression(expression: str) -> float:
    if not expression.strip():
        raise CalculatorError("Expression cannot be empty.")
    try:
        parsed = ast.parse(expression, mode="eval")
    except SyntaxError as exc:
        raise CalculatorError("Invalid syntax.") from exc

    evaluator = _SafeEvaluator()
    result = evaluator.visit(parsed)
    return result.value


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="calc",
        description="Evaluate arithmetic expressions safely.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  calc \"2 + 3 * 4\"\n"
            "  calc \"(2 + 3) * 4\"\n"
            "  calc \"-5 ** 2\"\n"
            "  calc --repl\n"
        ),
    )
    parser.add_argument(
        "expression",
        nargs="?",
        help="Arithmetic expression to evaluate.",
    )
    parser.add_argument(
        "--repl",
        action="store_true",
        help="Start interactive REPL mode.",
    )
    return parser


def _print_result(value: float) -> None:
    if value.is_integer():
        print(int(value))
    else:
        print(value)


def _run_repl() -> int:
    print("Calculator REPL. Type 'exit' or 'quit' to leave.")
    while True:
        try:
            line = input("> ").strip()
        except EOFError:
            print("")
            break
        if not line:
            continue
        if line.lower() in {"exit", "quit"}:
            break
        try:
            result = evaluate_expression(line)
        except CalculatorError as exc:
            print(f"Error: {exc}")
            continue
        _print_result(result)
    return 0


def _run_once(expression: str) -> int:
    try:
        result = evaluate_expression(expression)
    except CalculatorError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    _print_result(result)
    return 0


def main(argv: Iterable[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)

    if args.repl:
        return _run_repl()

    if args.expression is None:
        parser.print_help(sys.stderr)
        return 2

    return _run_once(args.expression)


if __name__ == "__main__":
    raise SystemExit(main())
