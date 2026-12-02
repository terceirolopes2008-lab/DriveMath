import sympy as sp
import re
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, convert_xor

TRANSFORMATIONS = standard_transformations + (convert_xor,)
ALLOWED = {
    "sin": sp.sin, "cos": sp.cos, "tan": sp.tan, "exp": sp.exp,
    "sqrt": sp.sqrt, "log": sp.log, "abs": sp.Abs,
    "pi": sp.pi, "E": sp.E, "e": sp.E,
}


def parse_expression(value, variable="x"):
    if not isinstance(value, str) or not value.strip() or len(value) > 200:
        raise ValueError("Informe uma expressão matemática com até 200 caracteres.")
    if "__" in value or any(ch in value for ch in "[]{};`\\"):
        raise ValueError("A expressão contém caracteres não permitidos.")
    names = set(re.findall(r"[A-Za-z][A-Za-z0-9_]*", value))
    if names - set(ALLOWED) - {variable}:
        raise ValueError("A expressão contém uma função ou variável desconhecida.")
    var = sp.Symbol(variable)
    try:
        expr = parse_expr(value, local_dict={**ALLOWED, variable: var}, transformations=TRANSFORMATIONS,
                          global_dict={"__builtins__": {}, "Integer": sp.Integer, "Float": sp.Float, "Rational": sp.Rational,
                                       "Symbol": sp.Symbol, "Add": sp.Add, "Mul": sp.Mul,
                                       "Pow": sp.Pow, "Function": sp.Function})
    except Exception as exc:
        raise ValueError("Expressão inválida. Use x, números, +, -, *, /, ^ e funções como sin, cos, exp, log.") from exc
    if expr.free_symbols - {var}:
        raise ValueError(f"A expressão só pode conter a variável {variable}.")
    return expr, var
