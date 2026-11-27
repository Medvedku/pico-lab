tags:: #pico, #experiment, #microPython, #electronics, #logic-gates

- ## Purpose
	- Build software logic gates on the Pico. Two push buttons S1 and S2 are logic inputs, one LED is logic output.
	- To run the code, connect the peripherals to the corresponding pins shown in the [Wiring](((37f3400f-45bf-4fac-ba17-0bc79a2e8d76))) section below.
	- Before connecting anything, read [[Lab/Testing LEDs]], [[Lab/Testing Resistors]], and [[Lab/Resistor Calculation]] to pick the right components.
	- Inputs A and B are active-low: `Pin.PULL_UP` holds pin at logic `1` when button is unpressed, pressing button pulls pin to GND and logic `0`. Code normalizes this with `a = not btn_a.value()`, so `1` means pressed in all truth tables below.
	- The code lives in the `.py` files inside `experiments/02_logicGates/` (e.g., [02b_logicGate_OR.py](../experiments/02_logicGates/02b_logicGate_OR.py)).
- ## 02a AND
  id:: 83d3b910-80d5-42dd-bea8-e2aedf1ccea3
	- File: `experiments/02_logicGates/02a_logicGate_AND.py` — run this file.
	- Output Y is `1` only when both A and B are `1`. Logic in code: `y = a and b`.
	- Truth table: `0,0 -> 0` | `0,1 -> 0` | `1,0 -> 0` | `1,1 -> 1`.
	- Press both buttons to light the LED. Press only one and LED stays off.
- ## 02b OR
  id:: f94a3e45-bb18-47a6-a898-c868b57afc4e
	- File: `experiments/02_logicGates/02b_logicGate_OR.py` — run this file.
	- Output Y is `1` when at least one input is `1`. Logic in code: `y = a or b`.
	- Truth table: `0,0 -> 0` | `0,1 -> 1` | `1,0 -> 1` | `1,1 -> 1`.
	- Press either button to light the LED.
- ## 02c NOT
  id:: c7693379-05c9-47af-9ce5-5848e3b244e5
	- File: `experiments/02_logicGates/02c_logicGate_NOT.py` — run this file.
	- Single input gate. Output Y is inverted A. Logic in code: `y = not a`.
	- Truth table: `0 -> 1` | `1 -> 0`.
	- LED is on when button is unpressed, turns off when button is pressed. This one feels backwards at first — that is correct for NOT.
- ## 02d NAND
  id:: 62a5ba96-e94f-4221-a3aa-be8e97ecdd5a
	- File: `experiments/02_logicGates/02d_logicGate_NAND.py` — run this file.
	- AND gate with inverted output. Logic in code: `y = not (a and b)`.
	- Truth table: `0,0 -> 1` | `0,1 -> 1` | `1,0 -> 1` | `1,1 -> 0`.
	- LED is on except when both buttons are pressed.
- ## 02e NOR
  id:: a359e1a9-c5a5-4ce3-8a0a-727746dbd6d9
	- File: `experiments/02_logicGates/02e_logicGate_NOR.py` — run this file.
	- OR gate with inverted output. Logic in code: `y = not (a or b)`.
	- Truth table: `0,0 -> 1` | `0,1 -> 0` | `1,0 -> 0` | `1,1 -> 0`.
	- LED is on only when no button is pressed.
- ## 02f XOR
  id:: 993841c4-1a7a-4b96-a511-ab4c3c5eaf1c
	- File: `experiments/02_logicGates/02f_logicGate_XOR.py` — run this file.
	- Output Y is `1` only when inputs differ. Logic in code: `y = a != b`.
	- Truth table: `0,0 -> 0` | `0,1 -> 1` | `1,0 -> 1` | `1,1 -> 0`.
	- Press exactly one button to light the LED. Press both and LED goes off again.
- ## 02g XNOR
  id:: 0d9d7948-2ee3-4048-88ce-7c525c815817
	- File: `experiments/02_logicGates/02g_logicGate_XNOR.py` — run this file.
	- Output Y is `1` only when inputs match. Logic in code: `y = a == b`.
	- Truth table: `0,0 -> 1` | `0,1 -> 0` | `1,0 -> 0` | `1,1 -> 1`.
	- LED is on when no button or both buttons are pressed, off when exactly one is pressed.
- ## Used `machine.Pin` Methods
  id:: ab6b41b2-7702-479c-b196-ee2c922ca99b
	- | Class | Method | Behavior | Used in |
	  | :--- | :--- | :--- | :--- |
	  | `Pin` | **`Pin(n, Pin.IN, Pin.PULL_UP)`** | Input with internal pull-up to $3.3\ \text{V}$, reads `1` unpressed, `0` pressed to GND | [02a](((83d3b910-80d5-42dd-bea8-e2aedf1ccea3))), [02b](((f94a3e45-bb18-47a6-a898-c868b57afc4e))), [02c](((c7693379-05c9-47af-9ce5-5848e3b244e5))), [02d](((62a5ba96-e94f-4221-a3aa-be8e97ecdd5a))), [02e](((a359e1a9-c5a5-4ce3-8a0a-727746dbd6d9))), [02f](((993841c4-1a7a-4b96-a511-ab4c3c5eaf1c))), [02g](((0d9d7948-2ee3-4048-88ce-7c525c815817))) |
	  | `Pin` | **`Pin(n, Pin.OUT, value=0)`** | Output starting at logic low ($0\ \text{V}$, `0`) | [02a](((83d3b910-80d5-42dd-bea8-e2aedf1ccea3))), [02b](((f94a3e45-bb18-47a6-a898-c868b57afc4e))), [02c](((c7693379-05c9-47af-9ce5-5848e3b244e5))), [02d](((62a5ba96-e94f-4221-a3aa-be8e97ecdd5a))), [02e](((a359e1a9-c5a5-4ce3-8a0a-727746dbd6d9))), [02f](((993841c4-1a7a-4b96-a511-ab4c3c5eaf1c))), [02g](((0d9d7948-2ee3-4048-88ce-7c525c815817))) |
	  | `Pin` | **`.value()` / `.value(x)`** | Reads input level with no args, or sets output state with `0`/`1` | [02a](((83d3b910-80d5-42dd-bea8-e2aedf1ccea3))), [02b](((f94a3e45-bb18-47a6-a898-c868b57afc4e))), [02c](((c7693379-05c9-47af-9ce5-5848e3b244e5))), [02d](((62a5ba96-e94f-4221-a3aa-be8e97ecdd5a))), [02e](((a359e1a9-c5a5-4ce3-8a0a-727746dbd6d9))), [02f](((993841c4-1a7a-4b96-a511-ab4c3c5eaf1c))), [02g](((0d9d7948-2ee3-4048-88ce-7c525c815817))) |
	  | `Pin` | **`.off()`** | Sets output to logic low ($0\ \text{V}$, `0`), used on Ctrl+C cleanup | [02a](((83d3b910-80d5-42dd-bea8-e2aedf1ccea3))), [02b](((f94a3e45-bb18-47a6-a898-c868b57afc4e))), [02c](((c7693379-05c9-47af-9ce5-5848e3b244e5))), [02d](((62a5ba96-e94f-4221-a3aa-be8e97ecdd5a))), [02e](((a359e1a9-c5a5-4ce3-8a0a-727746dbd6d9))), [02f](((993841c4-1a7a-4b96-a511-ab4c3c5eaf1c))), [02g](((0d9d7948-2ee3-4048-88ce-7c525c815817))) |
- ## Wiring
  id:: 37f3400f-45bf-4fac-ba17-0bc79a2e8d76
	- ![Experiment 02 - Logic Gates](../assets/schemes/experiments/02/02_Logic_Gates_Schematics.svg)