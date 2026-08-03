import ast
import math
import operator
from datetime import datetime

from langchain_core.tools import tool

# FIX: the previous implementation called eval(expression, {"__builtins__": {}, ...}).
# Clearing __builtins__ does NOT make eval() safe - it's a well-known sandbox
# escape (e.g. an expression can still reach `().__class__.__bases__[0].
# __subclasses__()` and from there arbitrary objects/imports), so a user
# question containing a crafted "expression" could execute arbitrary code
# server-side. This is a critical remote-code-execution risk on an endpoint
# that is reachable by any authenticated user.
#
# Replaced with a small AST-walking evaluator that only allows numeric
# literals, the basic arithmetic operators, and a fixed whitelist of
# functions. Anything else (names, attribute access, subscripts, calls to
# non-whitelisted functions, comprehensions, etc.) is rejected before any
# evaluation happens.

_ALLOWED_BINOPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}

_ALLOWED_UNARYOPS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}

_ALLOWED_FUNCS = {
    "sqrt": math.sqrt,
    "pow": pow,
    "abs": abs,
    "round": round,
}


class _UnsafeExpression(ValueError):
    pass


def _eval_node(node: ast.AST):
    if isinstance(node, ast.Expression):
        return _eval_node(node.body)

    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)):
            return node.value
        raise _UnsafeExpression("Only numeric constants are allowed.")

    if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED_BINOPS:
        return _ALLOWED_BINOPS[type(node.op)](
            _eval_node(node.left),
            _eval_node(node.right),
        )

    if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED_UNARYOPS:
        return _ALLOWED_UNARYOPS[type(node.op)](_eval_node(node.operand))

    if isinstance(node, ast.Call):
        if not isinstance(node.func, ast.Name) or node.func.id not in _ALLOWED_FUNCS:
            raise _UnsafeExpression("Function not allowed.")
        if node.keywords:
            raise _UnsafeExpression("Keyword arguments not allowed.")
        args = [_eval_node(arg) for arg in node.args]
        return _ALLOWED_FUNCS[node.func.id](*args)

    raise _UnsafeExpression("Expression contains a disallowed construct.")


def _safe_eval(expression: str):
    try:
        parsed = ast.parse(expression, mode="eval")
    except SyntaxError as e:
        raise _UnsafeExpression(f"Invalid expression: {e}") from e

    return _eval_node(parsed)


@tool
def calculator(expression: str) -> str:
    """
    Evaluate a mathematical expression.

    Example:
        45 * 90
        sqrt(25)
        (15 + 10) / 5
    """

    try:
        result = _safe_eval(expression)
        return str(result)
    except _UnsafeExpression as e:
        return f"Calculation Error: {e}"
    except Exception as e:
        return f"Calculation Error: {e}"


@tool
def current_time() -> str:
    """
    Returns the current date and time.
    """
    return datetime.now().strftime("%d-%m-%Y %H:%M:%S")


@tool
def word_count(text: str) -> str:
    """
    Counts words inside a text.
    """
    return str(len(text.split()))
