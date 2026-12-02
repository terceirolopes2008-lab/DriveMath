import math


def _num(data, key, default=None):
    try:
        value = float(data.get(key, default))
    except (TypeError, ValueError):
        raise ValueError(f"O parâmetro {key} deve ser numérico.")
    if not math.isfinite(value):
        raise ValueError(f"O parâmetro {key} deve ser finito.")
    return value


def evaluate_function(data):
    kind = data.get("kind")
    x0, x1 = _num(data, "xmin", -5), _num(data, "xmax", 5)
    if x1 <= x0:
        raise ValueError("O limite superior deve ser maior que o inferior.")
    if x1 - x0 > 10000:
        raise ValueError("O intervalo é grande demais (máximo: 10000 unidades).")
    a, b = _num(data, "a", 1), _num(data, "b", 0)
    names = {"constant": "Constante", "affine": "Afim", "linear": "Linear", "quadratic": "Quadrática", "exponential": "Exponencial"}
    if kind not in names:
        raise ValueError("Selecione um dos cinco tipos de função disponíveis.")
    def f(x):
        if kind == "constant": return b
        if kind == "affine": return a*x+b
        if kind == "linear": return a*x
        if kind == "quadratic": return a*x*x+b*x+_num(data, "c", 0)
        try: return a * math.exp(b*x)
        except OverflowError: return math.inf
    exprs = {"constant": f"f(x) = {b:g}", "affine": f"f(x) = {a:g}x + {b:g}", "linear": f"f(x) = {a:g}x", "quadratic": f"f(x) = {a:g}x² + {b:g}x + {_num(data, 'c', 0):g}", "exponential": f"f(x) = {a:g} · e^({b:g}x)"}
    table_x = [x0 + (x1-x0)*i/10 for i in range(11)]
    points = [{"x": round(x, 6), "y": round(f(x), 8) if math.isfinite(f(x)) else None} for x in table_x]
    vals = [f(x) for x in table_x]
    if kind == "quadratic" and a != 0:
        vertex = -b/(2*a)
        if x0 <= vertex <= x1: vals.append(f(vertex))
    finite = [v for v in vals if math.isfinite(v)]
    return {"type": names[kind], "expression": exprs[kind], "domain": "ℝ (no intervalo exibido)",
            "range": f"imagem amostrada ≈ [{min(finite):.6g}, {max(finite):.6g}]" if finite else "valores fora do intervalo numérico",
            "table": points, "points": points}
