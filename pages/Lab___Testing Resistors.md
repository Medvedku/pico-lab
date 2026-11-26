tags:: #pico, #electronics, #multimeter, #measurement, #resistor

- ## Multimeter basics
  - Unlike LEDs, measuring resistance does not require a high test voltage – both the **Vici VC99** (auto-ranging) and the **EMOS MD-300** (pen multimeter) work equally well for standard kit resistors.
  - **Out-of-circuit measurement rule:** Always measure a resistor disconnected (out of a live circuit or with the Pico unpowered), otherwise parallel paths in the circuit will skew the reading downward.
  - **Test lead resistance:** For low values (below ~10 $\Omega$), subtract the resistance of the probes themselves (typically $0.1$ – $0.3\ \Omega$, found by touching the probes together).
- ## Resistor
  - A resistor is a passive, non-polarized component – lead orientation does not matter when measuring or wiring it into a circuit.
  - The actual value differs from the nominal value according to its tolerance (gold band = $\pm 5\ \%$, brown band = $\pm 1\ \%$; e.g., a 150 $\Omega$ $\pm 5\ \%$ resistor can realistically measure $142.5$ – $157.5\ \Omega$).
  - To calculate the required resistor value for an LED, see [[Lab/Resistor Calculation]].
- ## Measurement procedure (Vici VC99 – resistance mode $\Omega$)
  - Turn the dial to the $\Omega$ symbol (the Vici VC99 features *Auto-Range* and automatically switches between $\Omega$ / k$\Omega$ / M$\Omega$).
  - Touch the probes to both leads of the resistor. Avoid holding both metal probe tips with bare fingers at the same time – for high values (above ~100 k$\Omega$), skin resistance in parallel will lower the measured reading.
  - **Result:** The measured resistance stabilizes on the display in $\Omega$, k$\Omega$, or M$\Omega$. If the display shows `OL`, the range is exceeded or the resistor is open-circuit.
  - | Resistor $150\ \Omega$ (measured $149.8\ \Omega$) | Resistor $270\ \Omega$ (measured $271.6\ \Omega$) |
	  | :---: | :---: |
	  | ![150 Ohm resistor measurement](../assets/photos/Lab_testRes_150.jpg) | ![270 Ohm resistor measurement](../assets/photos/Lab_testRes_270.jpg) |
- **Note:** The measured values ($149.8\ \Omega$ and $271.6\ \Omega$) are completely valid and well within the manufacturing tolerance of the resistors ($\pm 1\ \%$ to $\pm 5\ \%$).