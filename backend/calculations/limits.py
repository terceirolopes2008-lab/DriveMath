import sympy as sp
from backend.calculations.safe_expr import parse_expression


def _fmt(x):
    return sp.sstr(x)


def calculate_limit(data):
    variable = str(data.get("variable", "x"))
    if not variable.isidentifier() or len(variable) > 20:
        raise ValueError("Nome de variável inválido.")
    expr, var = parse_expression(data.get("expression"), variable)
    try: point, _ = parse_expression(str(data.get("point", "0")), variable)
    except ValueError as exc: raise ValueError("Ponto de aproximação inválido.") from exc
    if point.free_symbols:
        raise ValueError("O ponto deve ser numérico.")
    direction = data.get("direction", "both")
    if direction not in ("both", "left", "right"):
        raise ValueError("Tipo de limite inválido.")
    left = sp.limit(expr, var, point, dir="-") if direction in ("both", "left") else None
    right = sp.limit(expr, var, point, dir="+") if direction in ("both", "right") else None
    if direction == "left": result = left
    elif direction == "right": result = right
    else: result = left if left == right else sp.nan
    exists = result is not sp.nan and result != sp.nan and result not in (sp.oo, -sp.oo, sp.zoo, sp.nan)
    if direction == "both" and left != right:
        interpretation = "O limite bilateral não existe: os limites laterais são diferentes."
    elif result in (sp.oo, -sp.oo):
        interpretation = "A função diverge para infinito; não há limite finito."
    elif result in (sp.zoo, sp.nan):
        interpretation = "O limite não existe como valor finito."
    else:
        interpretation = "A função se aproxima deste valor, mesmo que possa não estar definida no ponto."
    steps = [f"Expressão: {_fmt(expr)}", f"Ponto de aproximação: {_fmt(point)}"]
    if direction == "both": steps.extend([f"Pela esquerda: {_fmt(left)}", f"Pela direita: {_fmt(right)}"])
    return {"expression": _fmt(expr), "point": _fmt(point), "direction": direction,
            "result": _fmt(result), "exists": bool(exists), "interpretation": interpretation, "steps": steps}
