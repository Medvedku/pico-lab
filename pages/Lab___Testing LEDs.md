tags:: #pico, #electronics, #multimeter, #measurement, #led

- ## Multimeter basics
  - To test LEDs in diode test mode 𜰏, you must use a multimeter with a sufficient output test voltage.
  - **Vici VC99** (powered by 2× AAA batteries) provides approximately $2.8\ \text{V}$ – $3.0\ \text{V}$ in diode mode, which is enough to dimly light up and measure the forward voltage ($V_f$) of almost all common LED colors.
  - **EMOS MD-300** (pen multimeter) has too low a voltage in diode mode (approx. $1.5\ \text{V}$ – $2.0\ \text{V}$), intended only for silicon rectifier diodes (~$0.7\ \text{V}$). It will not light up green, blue, or white LEDs and will only display `OL` / `1` (open circuit).
- ## LED
  - Standard LEDs are semiconductor components (they conduct current in only one direction) and have two leads:
    - **Anode (+):** longer lead, connects to the positive pole (red multimeter probe).
    - **Cathode (-):** shorter lead (usually has a flat edge on the LED housing on this side), connects to the negative pole (black multimeter probe).
  - Typical forward voltage ($V_f$ – *Forward Voltage*) by color:
    - Red / yellow / orange: $1.8\ \text{V}$ – $2.2\ \text{V}$
    - Green / blue / white: $2.8\ \text{V}$ – $3.4\ \text{V}$
- ## Measurement procedure (Vici VC99 – diode mode)
  - Turn the dial to the **diode / continuity** symbol and press `SELECT` to choose diode mode ($\rightarrow|-$).
  - Touch the **red probe** to the **anode (+, longer lead)** and the **black probe** to the **cathode (-, shorter lead)**.
  - **Result:** The LED lights up dimly and the display shows its forward voltage $V_f$ (theoretically we expect ~$1.8$–$2.2\ \text{V}$ for red and ~$2.8$–$3.4\ \text{V}$ for blue, though at the multimeter's low test current we measure slightly lower values in practice).
  - If the probes are reversed (reverse bias), the display shows `OL` (open circuit) and the LED stays off.
  - | Red LED ($V_f = 1.824\ \text{V}$) | Blue LED ($V_f = 2.563\ \text{V}$) |
    | :---: | :---: |
    | ![Red LED Vf measurement](../assets/photos/Lab_testLED_red.jpg) | ![Blue LED Vf measurement](../assets/photos/Lab_testLED_blue.jpg) |
- **Note:** The measured values ($1.824\ \text{V}$ and $2.563\ \text{V}$) are completely valid – the multimeter tests the LED with a small current (approx. $1\ \text{mA}$), where the voltage drop is lower than at the full operating current of $10$–$20\ \text{mA}$.