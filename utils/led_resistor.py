#!/usr/bin/env python3
"""Calculate a current-limiting resistor for an LED on a 3.3V Raspberry Pi Pico."""

V_SUPPLY = 3.3
DEFAULT_CURRENT_MA = 8.0
MAX_PIN_CURRENT_MA = 12.0

# Common standard E24 resistor values (in Ohms)
E24_BASE = [
    1.0,
    1.1,
    1.2,
    1.3,
    1.5,
    1.6,
    1.8,
    2.0,
    2.2,
    2.4,
    2.7,
    3.0,
    3.3,
    3.6,
    3.9,
    4.3,
    4.7,
    5.1,
    5.6,
    6.2,
    6.8,
    7.5,
    8.2,
    9.1,
]
STANDARD_RESISTORS = [
    round(val * mult, 1) for mult in (1, 10, 100, 1000, 10000) for val in E24_BASE
]


def find_safe_resistor(exact_ohms: float) -> tuple[float, float]:
    """Return (nearest_standard, next_higher_safe) resistor values."""
    nearest = min(STANDARD_RESISTORS, key=lambda r: abs(r - exact_ohms))
    higher = next((r for r in STANDARD_RESISTORS if r >= exact_ohms), nearest)
    return nearest, higher


def main() -> None:
    print("=" * 60)
    print("WARNING: Raspberry Pi Pico GPIO pins operate at 3.3V ONLY.")
    print("Connect the LED + resistor ONLY to a 3.3V GPIO pin (or 3V3_OUT).")
    print("Do NOT connect to VBUS (5V) and stay below 12 mA per pin.")
    print("=" * 60)

    try:
        raw_v = input("\nEnter target LED forward voltage V_f in Volts (e.g., 2.0): ").strip()
        v_led = float(raw_v)
    except ValueError:
        print("Invalid number entered.")
        return

    if v_led <= 0:
        print("LED voltage must be greater than 0V.")
        return
    if v_led >= V_SUPPLY:
        print(f"Error: LED voltage ({v_led}V) meets or exceeds Pico's {V_SUPPLY}V supply.")
        print("The LED will not light properly without a transistor/driver stage.")
        return

    raw_i = input(f"Enter target current in mA [default: {DEFAULT_CURRENT_MA} mA]: ").strip()
    try:
        current_ma = float(raw_i) if raw_i else DEFAULT_CURRENT_MA
    except ValueError:
        print("Invalid current entered.")
        return

    if current_ma <= 0:
        print("Current must be greater than 0 mA.")
        return
    if current_ma > MAX_PIN_CURRENT_MA:
        print(f"Caution: {current_ma} mA exceeds the Pico's safe 12 mA per-pin limit!")

    current_a = current_ma / 1000.0
    exact_r = (V_SUPPLY - v_led) / current_a
    nearest_r, safe_r = find_safe_resistor(exact_r)

    actual_ma_safe = ((V_SUPPLY - v_led) / safe_r) * 1000.0
    actual_ma_nearest = ((V_SUPPLY - v_led) / nearest_r) * 1000.0

    print("\n--- Results ---")
    print(f"Voltage drop across resistor : {V_SUPPLY - v_led:.2f} V")
    print(f"Exact calculated resistance  : {exact_r:.1f} Ω")
    print(f"Recommended safe resistor    : {safe_r:g} Ω  (actual current: {actual_ma_safe:.2f} mA)")
    if nearest_r != safe_r:
        print(
            f"Closest standard resistor    : {nearest_r:g} Ω  (actual current: {actual_ma_nearest:.2f} mA)"
        )


if __name__ == "__main__":
    main()