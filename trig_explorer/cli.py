"""Command-line interface for TrigExplorer.

Usage examples
--------------
  trig compute 45 --degrees
  trig identity 30
  trig circle 60
  trig animate
  trig fourier --terms 15 --wave sawtooth
  trig lissajous --a 5 --b 4 --delta 90
  trig 3d
"""
from __future__ import annotations

import argparse
import math
import sys

from . import core


# ---------------------------------------------------------------------------
# Sub-command handlers
# ---------------------------------------------------------------------------

def cmd_compute(args: argparse.Namespace) -> None:
    angle = math.radians(args.angle) if args.degrees else args.angle
    v = core.compute(angle)
    print(v)
    print(f"\nQuadrant       : {core.quadrant(angle)}")
    ref = core.reference_angle(angle)
    print(f"Reference angle: {math.degrees(ref):.4f}°  ({ref:.6f} rad)")


def cmd_identity(args: argparse.Namespace) -> None:
    angle = math.radians(args.angle)
    results = core.verify_identities(angle)
    print(f"Identity verification for θ = {args.angle}°:\n")
    for identity, holds in results.items():
        mark = "✓" if holds else "✗"
        print(f"  {mark}  {identity}")


def cmd_circle(args: argparse.Namespace) -> None:
    from . import visualize
    visualize.plot_unit_circle(angle_deg=args.angle)


def cmd_animate(args: argparse.Namespace) -> None:
    from . import visualize
    visualize.animate_unit_circle(interval=args.interval)


def cmd_fourier(args: argparse.Namespace) -> None:
    from . import visualize
    visualize.plot_fourier_series(n_terms=args.terms, waveform=args.wave)


def cmd_lissajous(args: argparse.Namespace) -> None:
    from . import visualize
    visualize.plot_lissajous(a=args.a, b=args.b, delta_deg=args.delta)


def cmd_3d(args: argparse.Namespace) -> None:  # noqa: N802
    from . import visualize
    visualize.plot_3d_helix()


# ---------------------------------------------------------------------------
# Argument parser
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="trig",
        description="TrigExplorer — interactive trigonometry toolkit",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    sub = parser.add_subparsers(dest="command", metavar="<command>")
    sub.required = True

    # compute
    p = sub.add_parser("compute", help="Compute all six trig values for an angle")
    p.add_argument("angle", type=float, help="Angle value")
    p.add_argument("-d", "--degrees", action="store_true",
                   help="Interpret angle as degrees (default: radians)")
    p.set_defaults(func=cmd_compute)

    # identity
    p = sub.add_parser("identity", help="Verify trig identities at a given angle (degrees)")
    p.add_argument("angle", type=float, help="Angle in degrees")
    p.set_defaults(func=cmd_identity)

    # circle
    p = sub.add_parser("circle", help="Plot the unit circle for an angle (degrees)")
    p.add_argument("angle", type=float, nargs="?", default=45.0,
                   help="Angle in degrees (default: 45)")
    p.set_defaults(func=cmd_circle)

    # animate
    p = sub.add_parser("animate", help="Animate the unit circle")
    p.add_argument("--interval", type=int, default=20,
                   help="Frame interval in milliseconds (default: 20)")
    p.set_defaults(func=cmd_animate)

    # fourier
    p = sub.add_parser("fourier", help="Fourier series approximation visualisation")
    p.add_argument("--terms", type=int, default=10,
                   help="Maximum number of harmonic terms (default: 10)")
    p.add_argument("--wave", choices=["square", "sawtooth", "triangle"],
                   default="square",
                   help="Target waveform (default: square)")
    p.set_defaults(func=cmd_fourier)

    # lissajous
    p = sub.add_parser("lissajous", help="Plot a Lissajous figure")
    p.add_argument("--a", type=int, default=3, help="x-axis frequency (default: 3)")
    p.add_argument("--b", type=int, default=2, help="y-axis frequency (default: 2)")
    p.add_argument("--delta", type=float, default=45.0,
                   help="Phase offset in degrees (default: 45)")
    p.set_defaults(func=cmd_lissajous)

    # 3d
    p = sub.add_parser("3d", help="3-D trig helix plot")
    p.set_defaults(func=cmd_3d)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    try:
        args.func(args)
    except KeyboardInterrupt:
        sys.exit(0)
    except Exception as exc:  # noqa: BLE001
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
