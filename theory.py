from __future__ import annotations

import hashlib
import json
from pathlib import Path


def get_student_params(student_id: str) -> dict[str, int]:
    """Generate deterministic proof coefficients personalized to student_id.

    Do NOT modify this function. The autograder uses the same formula
    with the student_id from student.json to verify your witnesses.
    """
    cleaned = str(student_id).strip()
    digest = int(hashlib.sha256(cleaned.encode("utf-8")).hexdigest(), 16)
    return {
        # Big-O: t_O(n) = a1 * n^2 + b1 * n + d1 in O(n^2)
        "a1": 3 + (digest % 7),
        "b1": 10 + ((digest >> 4) % 5) * 5,
        "d1": 20 + ((digest >> 8) % 6) * 20,
        # Big-Omega: t_Omega(n) = a2 * n^3 - b2 * n^2 in Omega(n^3)
        "a2": 3 + ((digest >> 12) % 6),
        "b2": 6 + ((digest >> 16) % 5) * 4,
        # Big-Theta: t_Theta(n) = a3 * n^2 - b3 * n + d3 in Theta(n^2)
        "a3": 2 + ((digest >> 20) % 5),
        "b3": 4 + ((digest >> 24) % 5) * 2,
        "d3": 2 + ((digest >> 28) % 5) * 2,
    }


def _load_params() -> dict[str, int]:
    """Read student_id from student.json and return personalized coefficients."""
    student_file = Path(__file__).resolve().parent / "student.json"
    data = json.loads(student_file.read_text(encoding="utf-8"))
    return get_student_params(str(data["student_id"]).strip())


def snippet_complexities() -> dict[str, str]:
    """Return a dict mapping 'snippet_1'..'snippet_5' to their tight Big-O class."""
    return {
        "snippet_1": "O(n)",
        "snippet_2": "O(log n)",
        "snippet_3": "O(n log n)",
        "snippet_4": "O(n^2)",
        "snippet_5": "O(n^3)",
    }


def big_o_witness() -> tuple[float, int]:
    """Return (c, n0) proving t_O(n) = a1*n^2 + b1*n + d1 is in O(n^2)."""
    p = _load_params()
    c = p["a1"] + p["b1"] + p["d1"]
    n0 = 1
    return (c, n0)




def big_omega_witness() -> tuple[float, int]:
    """Return (c, n0) proving t_Omega(n) = a2*n^3 - b2*n^2 is in Omega(n^3)."""
    p = _load_params()
    c = 1
    n0 = (p["b2"] + (p["a2"] - 1) - 1) // (p["a2"] - 1)  # ceil(b2 / (a2 - 1))
    return (c, n0)


def big_theta_witness() -> tuple[float, float, int]:
    """Return (c1, c2, n0) proving t_Theta(n) = a3*n^2 - b3*n + d3 is in Theta(n^2)."""
    p = _load_params()
    c1 = p["a3"] + p["d3"]
    c2 = 1
    n0 = (p["b3"] + (p["a3"] - 1) - 1) // (p["a3"] - 1)  # ceil(b3 / (a3 - 1))
    return (c1, c2, n0)


def _print_personalized_equations() -> None:
    student_file = Path(__file__).resolve().parent / "student.json"
    try:
        data = json.loads(student_file.read_text(encoding="utf-8"))
        student_id = str(data.get("student_id", "")).strip()
    except Exception as exc:
        print(f"Could not read student.json: {exc}")
        return

    if not student_id or "REPLACE" in student_id:
        print("Please update student.json with your real student_id first.")
        return

    p = get_student_params(student_id)
    print(f"Personalized Asymptotic Equations for Student ID: {student_id}")
    print("-" * 60)
    print(f"1. Big-O:     t_O(n)     = {p['a1']}n^2 + {p['b1']}n + {p['d1']}   in O(n^2)")
    print(f"2. Big-Omega: t_Omega(n) = {p['a2']}n^3 - {p['b2']}n^2          in Omega(n^3)")
    print(f"3. Big-Theta: t_Theta(n) = {p['a3']}n^2 - {p['b3']}n + {p['d3']}   in Theta(n^2)")


if __name__ == "__main__":
    _print_personalized_equations()