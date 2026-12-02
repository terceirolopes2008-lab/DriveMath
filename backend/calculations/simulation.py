import math


def _finite(data, key, default):
    try: value = float(data.get(key, default))
    except (ValueError, TypeError): raise ValueError(f"{key} deve ser um número.")
    if not math.isfinite(value): raise ValueError(f"{key} deve ser finito.")
    return value


def simulate(data):
    s0, v0, a, duration = (_finite(data, k, d) for k, d in (("s0", 0), ("v0", 0), ("a", 0), ("duration", 10)))
    if duration <= 0 or duration > 3600: raise ValueError("O tempo deve estar entre 0 e 3600 segundos.")
    end_v = v0 + a*duration
    displacement = v0*duration + 0.5*a*duration**2
    distance = abs(displacement)
    reversal = None
    if a != 0:
        t_turn = -v0/a
        if 0 < t_turn < duration:
            reversal = t_turn
            distance = abs(v0*t_turn + 0.5*a*t_turn**2) + abs(end_v*(duration-t_turn) - 0.5*a*(duration-t_turn)**2)
    count = max(2, min(201, math.ceil(duration*4)+1))
    points = []
    for i in range(count):
        t = duration*i/(count-1)
        points.append({"t": round(t, 5), "position": round(s0+v0*t+0.5*a*t*t, 6), "velocity": round(v0+a*t, 6), "acceleration": a})
    return {"s0": s0, "initialVelocity": v0, "acceleration": a, "duration": duration,
            "finalPosition": s0+displacement, "finalVelocity": end_v, "displacement": displacement,
            "distance": distance, "finalVelocityKmh": end_v*3.6, "turnTime": reversal, "points": points,
            "equations": ["s(t) = s₀ + v₀t + ½at²", "v(t) = v₀ + at", "a(t) = a"],
            "explanation": "Deslocamento é a posição final menos a inicial. A distância soma o percurso sem sinal; quando a velocidade muda de sinal, o trajeto é dividido no instante de inversão."}
