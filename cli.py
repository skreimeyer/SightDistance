#!/usr/bin/env python3
"""
Command-line interface for SightDistance calculator.

This CLI provides the same functionality as the VIKTOR app for calculating
stopping sight distances and decision sight distances based on AASHTO standards.
"""

import argparse
import sys
from sightdistance import (
    stopping_sight_distance,
    decision_sight_distance,
    hso,
    clear_offset,
    clear_inside_shoulder,
    Maneuver,
)


def main():
    parser = argparse.ArgumentParser(
        description="Calculate stopping sight distances and decision sight distances for highway design",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic straight road calculation
  python cli.py --speed 70 --grade 0

  # Curved road with all parameters
  python cli.py --speed 65 --grade -2.5 --curve --radius 1500 --lanes 2 --lane-width 12 --median 4 --median-clear

  # Highway curve with obstructed median
  python cli.py -s 55 -g 1.5 -c -r 800 -l 3 -w 11 -m 6
        """
    )

    # Basic parameters
    parser.add_argument(
        "-s", "--speed",
        type=float,
        required=True,
        help="Design speed in miles per hour (mph)"
    )

    parser.add_argument(
        "-g", "--grade",
        type=float,
        default=0.0,
        help="Grade in percent (negative for descent, positive for ascent). Default: 0.0"
    )

    # Curve parameters
    parser.add_argument(
        "-c", "--curve",
        action="store_true",
        help="Specify if the road segment is curved"
    )

    parser.add_argument(
        "-r", "--radius",
        type=float,
        default=1000.0,
        help="Radius of curvature in feet (required if --curve is specified). Default: 1000.0"
    )

    parser.add_argument(
        "-l", "--lanes",
        type=int,
        default=1,
        help="Number of lanes. Default: 1"
    )

    parser.add_argument(
        "-w", "--lane-width",
        type=float,
        default=12.0,
        help="Lane width in feet. Default: 12.0"
    )

    parser.add_argument(
        "-m", "--median",
        type=float,
        default=0.0,
        help="Median offset in feet (width of dividing barrier). Default: 0.0"
    )

    parser.add_argument(
        "--median-clear",
        action="store_true",
        help="Specify if the median is clear (default is obstructed)"
    )

    # Output options
    parser.add_argument(
        "-q", "--quiet",
        action="store_true",
        help="Only output values without labels (for scripting)"
    )

    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Show additional details and descriptions"
    )

    args = parser.parse_args()

    # Convert grade from percent to decimal
    grade = args.grade / 100.0

    # Calculate stopping sight distance
    ssd = stopping_sight_distance(args.speed, grade)

    # Calculate horizontal curve parameters if applicable
    if args.curve:
        hso_value = round(hso(args.radius, args.speed, args.lanes, args.lane_width, grade, args.median), 2)
        offset = round(clear_offset(args.radius, args.speed, args.lanes, args.lane_width, grade, args.median), 2)
        inside_offset = clear_inside_shoulder(args.radius, args.speed, grade, args.median, args.median_clear)
    else:
        hso_value = 0.0
        offset = 0.0
        inside_offset = 0.0

    # Calculate decision sight distances for all maneuvers
    dsds = {
        maneuver.name: decision_sight_distance(args.speed, maneuver, grade)
        for maneuver in Maneuver.list_maneuvers()
    }

    # Output results
    if args.quiet:
        # Quiet mode: just values, one per line
        print(ssd)
        if args.curve:
            print(hso_value)
            print(offset)
            print(inside_offset)
        for maneuver_name in ['A', 'B', 'C', 'D', 'E']:
            print(dsds[maneuver_name])
    else:
        # Normal output with formatting
        print("\n" + "="*70)
        print("SIGHT DISTANCE CALCULATION RESULTS")
        print("="*70)

        print("\nINPUT PARAMETERS:")
        print(f"  Speed:                    {args.speed} mph")
        print(f"  Grade:                    {args.grade}%")
        if args.curve:
            print(f"  Curved Section:           Yes")
            print(f"  Radius:                   {args.radius} ft")
            print(f"  Number of Lanes:          {args.lanes}")
            print(f"  Lane Width:               {args.lane_width} ft")
            print(f"  Median Offset:            {args.median} ft")
            print(f"  Median Visibility:        {'Clear' if args.median_clear else 'Obstructed'}")
        else:
            print(f"  Curved Section:           No")

        print("\n" + "-"*70)
        print("STOPPING SIGHT DISTANCE:")
        print("-"*70)
        print(f"  SSD:                      {ssd} ft")

        if args.verbose:
            print("\n  The stopping sight distance is the length of roadway ahead")
            print("  visible to the driver, required to stop safely.")

        if args.curve:
            print("\n" + "-"*70)
            print("HORIZONTAL CURVE OFFSETS:")
            print("-"*70)
            print(f"  Horizontal Sight Offset:  {hso_value} ft")
            print(f"  Outside Shoulder Offset:  {offset} ft")
            print(f"  Inside Shoulder Offset:   {inside_offset} ft")

            if args.verbose:
                print("\n  These offsets represent the minimum clearance needed from")
                print("  obstructions to maintain adequate sight distance on curves.")

        print("\n" + "-"*70)
        print("DECISION SIGHT DISTANCES:")
        print("-"*70)

        maneuver_descriptions = {
            'A': "Stop on road in rural area",
            'B': "Stop on road in urban area",
            'C': "Speed/path/direction change in rural area",
            'D': "Speed/path/direction change in suburban area",
            'E': "Speed/path/direction change in urban area"
        }

        for maneuver_name in ['A', 'B', 'C', 'D', 'E']:
            dsd_value = dsds[maneuver_name]
            if args.verbose:
                print(f"  Maneuver {maneuver_name}: {dsd_value} ft")
                print(f"    ({maneuver_descriptions[maneuver_name]})")
            else:
                print(f"  Maneuver {maneuver_name}:               {dsd_value} ft")

        if args.verbose:
            print("\n  Decision sight distances provide additional distance for")
            print("  complex maneuvers requiring more time for driver response.")

        print("\n" + "="*70 + "\n")

    return 0


if __name__ == "__main__":
    sys.exit(main())
