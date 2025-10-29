"""
SightDistance - A library for calculating stopping sight distances and decision sight distances
based on AASHTO standards for highway design.
"""

from sightdistance.core import (
    # Constants
    REACTION_TIME,
    DECELERATION_RATE,
    Maneuver,

    # Conversion functions
    mph_to_fps,
    feet_to_station,
    round_to_5,

    # Core calculation functions
    braking_distance,
    stopping_sight_distance,
    decision_sight_distance,

    # Horizontal curve functions
    sagitta,
    hso,
    clear_offset,
    clear_inside_shoulder,
)

__version__ = "1.0.0"
__all__ = [
    "REACTION_TIME",
    "DECELERATION_RATE",
    "Maneuver",
    "mph_to_fps",
    "feet_to_station",
    "round_to_5",
    "braking_distance",
    "stopping_sight_distance",
    "decision_sight_distance",
    "sagitta",
    "hso",
    "clear_offset",
    "clear_inside_shoulder",
]
