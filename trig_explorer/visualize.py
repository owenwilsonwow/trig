"""Visualization module — Matplotlib-based trig plots and animations."""
from __future__ import annotations

from typing import Optional

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Arc


_DARK_BG = "#0d1117"
_PANEL = "#161b22"
_GRID = "#21262d"
_SIN_COLOR = "#e05561"
_COS_COLOR = "#4ea8de"
_TAN_COLOR = "#61c454"
_ANGLE_COLOR = "#f0c040"
_TEXT_COLOR = "#c9d1d9"


def _dark_fig(*args, **kwargs):
    fig = plt.figure(*args, **kwargs)
    fig.patch.set_facecolor(_DARK_BG)
    return fig


def _style_ax(ax):
    ax.set_facecolor(_PANEL)
    ax.tick_params(colors=_TEXT_COLOR, labelsize=8)
    for spine in ax.spines.values():
        spine.set_edgecolor(_GRID)
    ax.grid(True, color=_GRID, linewidth=0.6)
    ax.title.set_color(_TEXT_COLOR)
    ax.xaxis.label.set_color(_TEXT_COLOR)
    ax.yaxis.label.set_color(_TEXT_COLOR)


# ---------------------------------------------------------------------------
# Unit circle static plot
# ---------------------------------------------------------------------------

def plot_unit_circle(angle_deg: float = 45.0, save_path: Optional[str] = None) -> None:
    """Static unit circle + wave plot for *angle_deg*."""
    angle = np.radians(angle_deg)
    s = np.sin(angle)
    c = np.cos(angle)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    fig.patch.set_facecolor(_DARK_BG)
    fig.suptitle(f"Unit Circle  —  θ = {angle_deg:.1f}°", fontsize=14,
                 color=_TEXT_COLOR, fontweight="bold")

    # --- circle panel ---
    _style_ax(ax1)
    theta = np.linspace(0, 2 * np.pi, 500)
    ax1.plot(np.cos(theta), np.sin(theta), color="#555", lw=1.5)
    ax1.axhline(0, color="#444", lw=0.5)
    ax1.axvline(0, color="#444", lw=0.5)

    # radius
    ax1.plot([0, c], [0, s], color=_TEXT_COLOR, lw=2)
    # cosine leg
    ax1.plot([0, c], [0, 0], color=_COS_COLOR, lw=3, label=f"cos = {c:.4f}")
    # sine leg
    ax1.plot([c, c], [0, s], color=_SIN_COLOR, lw=3, label=f"sin = {s:.4f}")

    # angle arc
    arc = Arc((0, 0), 0.28, 0.28, angle=0, theta1=0, theta2=angle_deg,
              color=_ANGLE_COLOR, lw=2)
    ax1.add_patch(arc)
    mid = angle / 2
    ax1.text(0.18 * np.cos(mid), 0.18 * np.sin(mid), "θ",
             fontsize=12, color=_ANGLE_COLOR, ha="center", va="center")

    # labels
    ax1.text(c / 2, -0.12, f"cos={c:.3f}", color=_COS_COLOR, fontsize=8, ha="center")
    ax1.text(c + 0.08, s / 2, f"sin={s:.3f}", color=_SIN_COLOR, fontsize=8, va="center")

    # point
    ax1.plot(c, s, "o", color="white", markersize=8, zorder=5,
             markeredgecolor="#ccc", markeredgewidth=1.5)
    ax1.text(c + 0.06, s + 0.06, f"({c:.2f}, {s:.2f})", fontsize=8,
             color=_TEXT_COLOR)

    ax1.set_xlim(-1.5, 1.5)
    ax1.set_ylim(-1.5, 1.5)
    ax1.set_aspect("equal")
    ax1.legend(loc="lower right", fontsize=9, facecolor=_PANEL,
               edgecolor=_GRID, labelcolor=_TEXT_COLOR)
    ax1.set_title("Unit Circle", fontsize=11)

    # --- wave panel ---
    _style_ax(ax2)
    t = np.linspace(0, 2 * np.pi, 500)
    ax2.plot(t, np.sin(t), color=_SIN_COLOR, lw=2, label="sin θ")
    ax2.plot(t, np.cos(t), color=_COS_COLOR, lw=2, label="cos θ")
    ax2.axvline(angle, color=_ANGLE_COLOR, lw=1.5, ls="--", alpha=0.8,
                label=f"θ = {angle_deg:.1f}°")
    ax2.plot(angle, s, "o", color=_SIN_COLOR, markersize=8, zorder=5)
    ax2.plot(angle, c, "o", color=_COS_COLOR, markersize=8, zorder=5)
    ax2.set_xlim(0, 2 * np.pi)
    ax2.set_ylim(-1.4, 1.4)
    ax2.set_xticks([0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi])
    ax2.set_xticklabels(["0", "π/2", "π", "3π/2", "2π"])
    ax2.axhline(0, color="#444", lw=0.5)
    ax2.legend(fontsize=9, facecolor=_PANEL, edgecolor=_GRID, labelcolor=_TEXT_COLOR)
    ax2.set_title("Sine & Cosine Waves", fontsize=11)

    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches="tight", facecolor=_DARK_BG)
    plt.show()


# ---------------------------------------------------------------------------
# Animated unit circle
# ---------------------------------------------------------------------------

def animate_unit_circle(interval: int = 20) -> None:
    """Smoothly animated unit circle with live sin/cos waves."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    fig.patch.set_facecolor(_DARK_BG)
    fig.suptitle("Animated Unit Circle", fontsize=14, color=_TEXT_COLOR,
                 fontweight="bold")

    for ax in (ax1, ax2):
        _style_ax(ax)

    theta_all = np.linspace(0, 2 * np.pi, 300)

    # static circle
    ax1.plot(np.cos(theta_all), np.sin(theta_all), color="#555", lw=1.5)
    ax1.axhline(0, color="#444", lw=0.5)
    ax1.axvline(0, color="#444", lw=0.5)
    ax1.set_xlim(-1.5, 1.5)
    ax1.set_ylim(-1.5, 1.5)
    ax1.set_aspect("equal")
    ax1.set_title("Unit Circle", fontsize=11)

    # static wave backgrounds
    ax2.plot(theta_all, np.sin(theta_all), color=_SIN_COLOR, lw=1.5, alpha=0.3)
    ax2.plot(theta_all, np.cos(theta_all), color=_COS_COLOR, lw=1.5, alpha=0.3)
    ax2.set_xlim(0, 2 * np.pi)
    ax2.set_ylim(-1.4, 1.4)
    ax2.axhline(0, color="#444", lw=0.5)
    ax2.set_xticks([0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi])
    ax2.set_xticklabels(["0", "π/2", "π", "3π/2", "2π"])
    ax2.set_title("Live Sine & Cosine", fontsize=11)
    ax2.legend(
        handles=[
            mpatches.Patch(color=_SIN_COLOR, label="sin θ"),
            mpatches.Patch(color=_COS_COLOR, label="cos θ"),
        ],
        fontsize=9, facecolor=_PANEL, edgecolor=_GRID, labelcolor=_TEXT_COLOR,
    )

    # animated artists
    (radius_line,) = ax1.plot([], [], color=_TEXT_COLOR, lw=2)
    (cos_line,) = ax1.plot([], [], color=_COS_COLOR, lw=3)
    (sin_line,) = ax1.plot([], [], color=_SIN_COLOR, lw=3)
    (point,) = ax1.plot([], [], "o", color="white", markersize=8, zorder=5)
    angle_text = ax1.text(
        0, -1.35, "", fontsize=10, color=_ANGLE_COLOR, ha="center"
    )

    (sin_trace,) = ax2.plot([], [], color=_SIN_COLOR, lw=2)
    (cos_trace,) = ax2.plot([], [], color=_COS_COLOR, lw=2)
    (dot_sin,) = ax2.plot([], [], "o", color=_SIN_COLOR, markersize=7, zorder=5)
    (dot_cos,) = ax2.plot([], [], "o", color=_COS_COLOR, markersize=7, zorder=5)

    def update(frame):
        angle = theta_all[frame]
        s = np.sin(angle)
        c = np.cos(angle)

        radius_line.set_data([0, c], [0, s])
        cos_line.set_data([0, c], [0, 0])
        sin_line.set_data([c, c], [0, s])
        point.set_data([c], [s])
        angle_text.set_text(f"θ = {np.degrees(angle):.1f}°")

        sin_trace.set_data(theta_all[: frame + 1], np.sin(theta_all[: frame + 1]))
        cos_trace.set_data(theta_all[: frame + 1], np.cos(theta_all[: frame + 1]))
        dot_sin.set_data([angle], [s])
        dot_cos.set_data([angle], [c])

        return (radius_line, cos_line, sin_line, point, angle_text,
                sin_trace, cos_trace, dot_sin, dot_cos)

    ani = FuncAnimation(  # noqa: F841 (keeps reference alive)
        fig, update, frames=len(theta_all), interval=interval, blit=True
    )
    plt.tight_layout()
    plt.show()


# ---------------------------------------------------------------------------
# Fourier series
# ---------------------------------------------------------------------------

def plot_fourier_series(n_terms: int = 10, waveform: str = "square") -> None:
    """Visualise how a Fourier series converges for common waveforms.

    Parameters
    ----------
    n_terms:
        How many harmonic terms to include at most.
    waveform:
        One of ``"square"``, ``"sawtooth"``, ``"triangle"``.
    """
    t = np.linspace(-np.pi, np.pi, 1200)

    if waveform == "square":
        target = np.sign(np.sin(t))
        title = "Square Wave"
        harmonics = range(1, 2 * n_terms, 2)

        def term(k):
            return (4 / (np.pi * k)) * np.sin(k * t)

    elif waveform == "sawtooth":
        target = t / np.pi
        title = "Sawtooth Wave"
        harmonics = range(1, n_terms + 1)

        def term(k):
            return (2 * (-1) ** (k + 1) / (np.pi * k)) * np.sin(k * t)

    elif waveform == "triangle":
        target = (2 / np.pi) * np.arcsin(np.sin(t))
        title = "Triangle Wave"
        harmonics = range(1, 2 * n_terms, 2)

        def term(k):
            idx = (k - 1) // 2
            return (8 / (np.pi**2 * k**2)) * ((-1) ** idx) * np.sin(k * t)

    else:
        raise ValueError(f"Unknown waveform {waveform!r}. Choose square/sawtooth/triangle.")

    fig, axes = plt.subplots(2, 2, figsize=(14, 9))
    fig.patch.set_facecolor(_DARK_BG)
    fig.suptitle(f"Fourier Series Approximation — {title}", fontsize=14,
                 color=_TEXT_COLOR, fontweight="bold")

    approx = np.zeros_like(t)
    milestones = [1, 3, 7, n_terms]
    panels = iter(axes.flat)

    term_count = 0
    for k in harmonics:
        approx = approx + term(k)
        term_count += 1
        if term_count in milestones:
            ax = next(panels, None)
            if ax is None:
                break
            _style_ax(ax)
            ax.plot(t, target, color="#555", lw=1.5, ls="--", label="Target")
            ax.plot(t, approx, color=_COS_COLOR, lw=2,
                    label=f"{term_count} term{'s' if term_count > 1 else ''}")
            ax.set_xlim(-np.pi, np.pi)
            ax.set_ylim(-1.5, 1.5)
            ax.set_xticks([-np.pi, -np.pi / 2, 0, np.pi / 2, np.pi])
            ax.set_xticklabels(["-π", "-π/2", "0", "π/2", "π"])
            ax.axhline(0, color="#444", lw=0.5)
            ax.legend(fontsize=9, facecolor=_PANEL, edgecolor=_GRID,
                      labelcolor=_TEXT_COLOR)
            ax.set_title(f"{term_count} term{'s' if term_count > 1 else ''}", fontsize=11)

    plt.tight_layout()
    plt.show()


# ---------------------------------------------------------------------------
# Lissajous figures
# ---------------------------------------------------------------------------

def plot_lissajous(a: int = 3, b: int = 2, delta_deg: float = 45.0,
                   save_path: Optional[str] = None) -> None:
    """Plot a Lissajous figure  x = sin(a·t + δ),  y = sin(b·t).

    Parameters
    ----------
    a, b:
        Frequency ratio numerator / denominator.
    delta_deg:
        Phase offset in degrees.
    """
    delta = np.radians(delta_deg)
    t = np.linspace(0, 2 * np.pi, 2000)
    x = np.sin(a * t + delta)
    y = np.sin(b * t)

    fig, ax = plt.subplots(figsize=(7, 7))
    fig.patch.set_facecolor(_DARK_BG)
    _style_ax(ax)

    # colour gradient along the curve
    points = np.array([x, y]).T.reshape(-1, 1, 2)
    segments = np.concatenate([points[:-1], points[1:]], axis=1)
    from matplotlib.collections import LineCollection
    from matplotlib.cm import get_cmap
    lc = LineCollection(segments, cmap=get_cmap("plasma"), linewidth=2, alpha=0.9)
    lc.set_array(np.linspace(0, 1, len(segments)))
    ax.add_collection(lc)

    ax.set_xlim(-1.15, 1.15)
    ax.set_ylim(-1.15, 1.15)
    ax.set_aspect("equal")
    ax.set_title(f"Lissajous Figure  a={a}, b={b}, δ={delta_deg:.0f}°",
                 fontsize=12, color=_TEXT_COLOR)

    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches="tight", facecolor=_DARK_BG)
    plt.show()


# ---------------------------------------------------------------------------
# 3-D helix
# ---------------------------------------------------------------------------

def plot_3d_helix() -> None:
    """Plot a 3-D helix showing sin and cos as projections."""
    from mpl_toolkits.mplot3d import Axes3D  # noqa: F401

    theta = np.linspace(0, 4 * np.pi, 800)
    x = np.cos(theta)
    y = np.sin(theta)
    z = theta / (4 * np.pi)

    fig = _dark_fig(figsize=(10, 8))
    ax = fig.add_subplot(111, projection="3d")
    ax.set_facecolor(_PANEL)

    ax.plot(x, y, z, color=_COS_COLOR, lw=2, label="helix")
    # projections
    ax.plot(x, y, np.zeros_like(z), color="#444", lw=1, alpha=0.5)
    ax.plot(x, -np.ones_like(y), z, color=_SIN_COLOR, lw=1.5, alpha=0.7, label="cos proj")
    ax.plot(np.ones_like(x), y, z, color=_TAN_COLOR, lw=1.5, alpha=0.7, label="sin proj")

    ax.set_xlabel("cos θ", color=_TEXT_COLOR)
    ax.set_ylabel("sin θ", color=_TEXT_COLOR)
    ax.set_zlabel("θ / 4π", color=_TEXT_COLOR)
    ax.set_title("3-D Trig Helix", fontsize=13, color=_TEXT_COLOR)
    ax.legend(facecolor=_PANEL, edgecolor=_GRID, labelcolor=_TEXT_COLOR)
    ax.tick_params(colors=_TEXT_COLOR, labelsize=7)

    plt.tight_layout()
    plt.show()
