from flask import Blueprint, jsonify, request
from sympy import SympifyError

from backend.calculations.functions import evaluate_function
from backend.calculations.limits import calculate_limit
from backend.calculations.derivatives import calculate_derivatives
from backend.calculations.integrals import calculate_integral
from backend.calculations.simulation import simulate
from backend.calculations.vectors_matrices import calculate_vectors, calculate_matrices, calculate_travel

api = Blueprint("api", __name__)


def run(operation):
    try:
        return jsonify(operation())
    except (ValueError, TypeError, SympifyError, ZeroDivisionError) as exc:
        return jsonify({"error": str(exc) or "Entrada inválida."}), 400
    except Exception:
        return jsonify({"error": "Não foi possível concluir o cálculo. Confira os dados informados."}), 400


@api.post("/functions")
def functions():
    return run(lambda: evaluate_function(request.get_json(force=True)))


@api.post("/limits")
def limits():
    return run(lambda: calculate_limit(request.get_json(force=True)))


@api.post("/derivatives")
def derivatives():
    return run(lambda: calculate_derivatives(request.get_json(force=True)))


@api.post("/integrals")
def integrals():
    return run(lambda: calculate_integral(request.get_json(force=True)))


@api.post("/simulation")
def simulation():
    return run(lambda: simulate(request.get_json(force=True)))


@api.post("/vectors")
def vectors():
    return run(lambda: calculate_vectors(request.get_json(force=True)))


@api.post("/matrices")
def matrices():
    return run(lambda: calculate_matrices(request.get_json(force=True)))


@api.post("/travel")
def travel():
    return run(lambda: calculate_travel(request.get_json(force=True)))
