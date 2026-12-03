import math

STANDARD_GRAVITY = 9.80665  # m/s^2


def delta_v(specific_impulse: float, initial_mass: float, final_mass: float) -> float:
    """Return the ideal change in velocity (m/s) from the Tsiolkovsky equation.

    specific_impulse is in seconds; masses are in any consistent unit.
    """
    if specific_impulse <= 0:
        raise ValueError("specific_impulse must be positive")
    if final_mass <= 0:
        raise ValueError("final_mass must be positive")
    if initial_mass < final_mass:
        raise ValueError("initial_mass cannot be smaller than final_mass")
    return specific_impulse * STANDARD_GRAVITY * math.log(initial_mass / final_mass)
