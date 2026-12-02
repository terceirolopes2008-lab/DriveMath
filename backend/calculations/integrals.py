import sympy as sp
from backend.calculations.safe_expr import parse_expression


def calculate_integral(data):
    variable = str(data.get("variable", "x"))
    if not variable.isidentifier() or len(variable) > 20: raise ValueError("Nome de variável inválido.")
    expr, var = parse_expression(data.get("expression"), variable)
    definite = bool(data.get("definite", False))
    primitive = sp.integrate(expr, var)
    if definite:
        try:
            low, _ = parse_expression(str(data.get("lower")), variable)
            high, _ = parse_expression(str(data.get("upper")), variable)
            if low.free_symbols or high.free_symbols: raise ValueError()
        except Exception as exc: raise ValueError("Os limites devem ser números válidos.") from exc
        if low.is_finite is not True or high.is_finite is not True: raise ValueError("Os limites devem ser finitos.")
        if float(high) <= float(low): raise ValueError("O limite superior deve ser maior que o inferior.")
        result = sp.integrate(expr, (var, low, high))
        steps = [f"Integrando: {sp.sstr(expr)}", f"Primitiva: {sp.sstr(primitive)} + C", f"Avaliação de {sp.sstr(low)} até {sp.sstr(high)}: {sp.sstr(result)}"]
    else:
        result = primitive
        steps = [f"Integrando: {sp.sstr(expr)}", f"Primitiva: {sp.sstr(result)} + C"]
    if expr.is_Number: rule = "Integral de constante"
    elif expr.is_Add: rule = "Regra da soma e subtração"
    elif expr.func in (sp.sin, sp.cos, sp.tan): rule = "Integral trigonométrica"
    elif expr.func == sp.exp or (expr.is_Mul and any(arg.func == sp.exp for arg in expr.args)): rule = "Integral exponencial"
    elif expr.is_Pow or expr.is_Symbol: rule = "Regra da potência"
    else: rule = "Regras de integração simbólica"
    return {"expression": sp.sstr(expr), "rule": rule, "definite": definite,
            "result": sp.sstr(result), "primitive": sp.sstr(primitive), "steps": steps,
            "interpretation": "A integral definida representa acumulação líquida; uma primitiva é uma família de funções cuja derivada recupera o integrando."}
