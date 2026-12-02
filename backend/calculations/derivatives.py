import sympy as sp
from backend.calculations.safe_expr import parse_expression


def _rule(expr):
    if expr.is_Number: return "Regra da constante"
    if expr.is_Add: return "Regra da soma e subtração"
    if expr.is_Mul and any(arg.is_Pow and arg.exp.is_negative for arg in expr.args): return "Regra do quociente"
    if expr.is_Mul and len(expr.args) > 1: return "Regra do produto (e constante multiplicativa)"
    if expr.is_Pow: return "Regra da potência"
    if expr.func in (sp.sin, sp.cos, sp.exp, sp.log): return "Regra da cadeia aplicada à função elementar"
    return "Regras de derivação simbólica"


def calculate_derivatives(data):
    variable = str(data.get("variable", "x"))
    if not variable.isidentifier() or len(variable) > 20: raise ValueError("Nome de variável inválido.")
    expr, var = parse_expression(data.get("expression"), variable)
    first = sp.diff(expr, var)
    second = sp.diff(first, var) if data.get("second", False) else None
    return {"original": sp.sstr(expr), "rule": _rule(expr), "first": sp.sstr(first),
            "second": sp.sstr(second) if second is not None else None,
            "steps": [f"Função original: f({variable}) = {sp.sstr(expr)}", f"Regra principal: {_rule(expr)}", f"Derivando em relação a {variable}: f'({variable}) = {sp.sstr(first)}"] + ([f"Derivando novamente: f''({variable}) = {sp.sstr(second)}"] if second is not None else []),
            "interpretation": "A derivada descreve a taxa de variação instantânea da função em relação à variável escolhida."}
