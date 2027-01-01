Driving works well on its own. The lift also works well on its own. Start both together and the lights dim. The program even restarts. Draw the two branches on the same battery to see where they can affect each other.

## E1　Separate four readings { #E1 }

Draw two routes on paper. One runs from the battery through a wheel motor and back to the battery. The other connects the same two battery terminals through the lift motor. Each separate route is a **branch**.

Imagine a short stretch of metal wire as a corridor. It contains tiny particles called electrons, each carrying a little negative electric charge. When the circuit is complete, electrons drift along the wire. Draw an imaginary line across the corridor. The net charge passing the line each second is [[current|current]], measured in amperes (A). If both branches draw 3 A each, the battery supplies 6 A.

The energy difference per unit of charge between two points is [[voltage|voltage]], measured in volts (V). At a given voltage, a simple resistor that opposes the flow more strongly passes less current. We measure this [[resistance|resistance]] in ohms (Ω).

| Quantity | How to read it |
| --- | --- |
| Current | Charge passing per second |
| Voltage | Energy transferred per unit of charge |
| [[power|Power]] | Energy transferred per second, in watts (W) |
| [[energy|Energy]] | Total transferred, often in joules (J) |

A direct-current device receiving 12 volts and 2 amps takes in **12 × 2 = 24 watts** at that instant. Keep that up for 5 seconds and it takes in 120 joules. A high demand at one instant and a large total for a day are different questions.

## E2　Turn a changing signal into numbers { #E2 }

Imagine a voltage rising smoothly from 0 to 3 volts, like liquid rising in a thermometer. A computer records it at intervals and picks the nearest available mark each time. This conversion from a continuous electrical signal to numbers is **analogue-to-digital conversion**.

Two levels, low and high, can indicate a switch press. To find how far a voltage has dropped, you need more levels. Electrical interference from a running motor can also disturb readings. Watch the supply alongside the measurements.

## E3　How a small signal controls power { #E3 }

The program makes a request. Electronic switches inside the [[driver|motor driver]] turn on and off rapidly. Varying the fraction of each short period spent on changes the average effect. This is [[pwm|pulse-width modulation]], or PWM.

On for three parts of ten gives a 30% duty cycle. That does not guarantee exactly 30% of maximum motor speed. A rotating motor produces a voltage opposing part of the applied voltage, and the load affects speed too.

## E4　Account for a loss inside the battery { #E4 }

With no external load the voltage is 12.6 volts. Imagine a small opposition to current inside the battery. Represent it with a single resistor of 0.015 ohms. This is [[internal|internal resistance]].

At 60 amps, the internal voltage drop is about 60 × 0.015 = 0.9 volts. That leaves 11.7 volts at the terminals. Internal heating is about 60 × 0.9 = 54 watts. The exercise below is entirely on paper.

{{lab:power}}

Change the current from 20 A to 60 A. The current triples and the internal drop triples. Their product rises from 6 watts to 54 watts. Real battery behaviour also depends on temperature, remaining charge and protection devices.

## E5　Why might the program restart? { #E5 }

If two devices start together, total current can jump. Voltage losses inside the battery, cables and connectors can rise. If the controller board receives too little voltage to keep running, it can restart. This explanation needs to be checked against records.

Some devices limit or cut output when current or temperature exceeds a permitted range. A protection event calls for investigation. These examples omit actual parts, cables, temperatures and protection settings. They cannot determine current limits for hardware.

## E6　Put demands on the same timeline { #E6 }

Suppose driving draws its highest current at second one and lifting at second three. Adding the two peaks invents a simultaneous demand that never occurred. Align both records by time, then compare total current, lowest voltage, actual speed and which output was limited.

Try a paper change. Start lifting half a second later. Do the peaks still overlap? A smaller peak may cost extra trip time. On repeated deliveries heat can accumulate, so check temperature alongside completion time.

---
In our simplified battery, what happens to heating if we halve the current from 60 amps?
It falls to one quarter. Current halves and so does the internal voltage drop, bringing heating from 54 watts to 13.5 watts. This is an instantaneous estimate at fixed internal resistance.
I have no circuit background. Explain current, voltage and power one at a time. Use a paper battery with 12.6 V and 0.015 ohm internal resistance to calculate voltage drop and heating when two loads start together. Keep it to calculations.
