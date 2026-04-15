"""Core trigonometry mathematics module.

Provides pure-math functions for computing all six trig functions,
angle utilities, and identity verification — no dependencies beyond stdlib.
"""
from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass(frozen=True)
class TrigValues:
    """All six trig values for a given angle."""

    angle_rad: float
    sin: float
    cos: float
    tan: float
    csc: float
    sec: float
    cot: float

    @property
    def angle_deg(self) -> float:
        return math.degrees(self.angle_rad)

    def __str__(self) -> str:
        def fmt(v: float) -> str:
            return f"{v:.6f}" if math.isfinite(v) else "undefined"

        return (
            f"Angle: {self.angle_deg:.4f}°  ({self.angle_rad:.6f} rad)\n"
            f"  sin = {fmt(self.sin):<14}  csc = {fmt(self.csc)}\n"
            f"  cos = {fmt(self.cos):<14}  sec = {fmt(self.sec)}\n"
            f"  tan = {fmt(self.tan):<14}  cot = {fmt(self.cot)}"
        )


def _safe_recip(v: float) -> float:
    """Return 1/v or ±inf when v ≈ 0."""
    if abs(v) < 1e-14:
        return math.copysign(math.inf, v if v != 0.0 else 1.0)
    return 1.0 / v


def compute(angle_rad: float) -> TrigValues:
    """Compute all six trig functions for *angle_rad* (radians)."""
    s = math.sin(angle_rad)
    c = math.cos(angle_rad)
    return TrigValues(
        angle_rad=angle_rad,
        sin=s,
        cos=c,
        tan=_safe_recip(c) * s,
        csc=_safe_recip(s),
        sec=_safe_recip(c),
        cot=_safe_recip(s) * c,
    )


def from_degrees(degrees: float) -> TrigValues:
    """Compute all six trig functions for *degrees*."""
    return compute(math.radians(degrees))


def quadrant(angle_rad: float) -> int:
    """Return the quadrant (1–4) of *angle_rad*."""
    a = angle_rad % (2 * math.pi)
    if a < math.pi / 2:
        return 1
    if a < math.pi:
        return 2
    if a < 3 * math.pi / 2:
        return 3
    return 4


def reference_angle(angle_rad: float) -> float:
    """Return the reference angle in radians (always in [0, π/2])."""
    a = angle_rad % (2 * math.pi)
    q = quadrant(a)
    if q == 1:
        return a
    if q == 2:
        return math.pi - a
    if q == 3:
        return a - math.pi
    return 2 * math.pi - a


def verify_identities(angle_rad: float, tol: float = 1e-10) -> dict[str, bool]:
    """Verify common trig identities at *angle_rad*. Returns {identity: holds}."""
    s = math.sin(angle_rad)
    c = math.cos(angle_rad)
    return {
        "sin²θ + cos²θ = 1": abs(s**2 + c**2 - 1) < tol,
        "sin(2θ) = 2·sin·cos": abs(math.sin(2 * angle_rad) - 2 * s * c) < tol,
        "cos(2θ) = cos²θ − sin²θ": abs(math.cos(2 * angle_rad) - (c**2 - s**2)) < tol,
        "tan(θ) = sin/cos (Q1)": (
            abs(c) < 1e-10 or abs(math.tan(angle_rad) - s / c) < tol
        ),
        "|sin(θ)| ≤ 1": abs(s) <= 1 + tol,
        "|cos(θ)| ≤ 1": abs(c) <= 1 + tol,
    }
