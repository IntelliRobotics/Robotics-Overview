You ask a wheel to reach 100 revolutions per minute immediately. It reaches 40, then 70, then approaches 100 after a short wait. To arrive on time, first learn how the wheel responds.

## H1　Recognise the question behind the maths { #H1 }

Draw time across a page and front-edge position up the side. Connect a few readings to see how position changes with time.

- **How fast is it changing?** Divide a change in position by the short time it took. Shrinking the interval towards an instant leads to a derivative.
- **How far in total?** Add up the distances covered in many small intervals. Making those intervals finer gives an intuition for integration.
- **How do several quantities work together?** Four wheel speeds help determine body motion. A rectangular array of numbers used to combine inputs by multiplication and addition is a matrix.

You can follow the next example with a table, multiplication and subtraction.

## H2　Pick a model for the question { #H2 }

A [[model|model]] keeps a simplified set of rules for making a prediction. “Turns times circumference gives distance” from lesson 2 is a model that assumes no slip.

Now we want to know how soon a motor can reach a speed. The command is our **input**. Measured speed is the **output**. Specify the initial speed, battery conditions and load. Adding a parcel halfway through can affect the result. We call this extra influence a **disturbance**.

## H3　Read the response from a record { #H3 }

Keep the load fixed and change a command abruptly from one constant level to another. This is a **step**. Watch the response and infer unknown numbers in the model from the record. This is [[identification|system identification]].

| Time (s) | 0 | 0.2 | 0.4 | 0.6 | Long after |
| --- | --- | --- | --- | --- | --- |
| Speed (rpm) | 0 | 63.2 | 86.5 | 95.0 | About 100 |

For a simple first-order model that approaches its final value smoothly, the [[time-constant|time constant]] is the time to complete about 63.2% of the change. This constructed data set gives about 0.2 seconds. If the start is 40 and the finish is 100, look for 40 + 0.632 × 60 = 77.92.

Compare predictions with a new recording that was left out of the estimate. If speed passes the target and comes back, this simple model may be missing an important effect.

## H4　Use the present, history and trend { #H4 }

Recall lesson 5. Subtract the measured position from the target for the [[error|error]]. Moving 0.5 cm for every 1 cm of error gives a proportional [[gain|gain]] of 0.5. Call this response to the present gap P. Now add two other clues.

| Clue | What it contributes | What to watch |
| --- | --- | --- |
| P looks at the gap now | Responds immediately | A strong response can go too far. |
| I accumulates error over time | Builds extra effort for a persistent gap | Accumulating while the motor is at its limit can lead to excessive effort later. |
| D looks at how fast the gap changes | Can ease off when closing too fast | Noisy readings can be amplified. |

Combine the three and you have [[pid|PID control]]. You may only need one or two. Another idea is [[feedforward|feedforward]]. If you already know the weight of a book, request the effort needed to hold it up in advance and let feedback correct the difference.

{{lab:feedback}}

<details class="extra" id="further" markdown="1">
<summary>Go further · When a single multiplier is not enough</summary>

| Problem | Method to explore |
| --- | --- |
| Only on or off is needed | On-off control. Watch for rapid switching near the threshold. |
| Position changes slowly but motor speed changes rapidly | Cascade control. An outer loop requests speed and an inner loop tracks it. |
| Empty and full loads behave differently | Gain scheduling changes response strengths with operating conditions. |
| Consider position, speed and effort together | State feedback uses several quantities. A linear quadratic regulator (LQR) balances deviation and effort for a particular model. |
| Future moves must stay within boundaries | Model predictive control (MPC) predicts several steps, applies the first and solves again with fresh data. The calculation must meet its deadline. |
| Model parameters are uncertain | Robust control handles a range of changes. Adaptive control adjusts during operation. Both need tested limits. |
| Grasp a paper cup gently | Impedance control sets a relationship between motion and force so a finger can yield on contact. |

</details>

## H5　What does a good trace look like? { #H5 }

Set a target of 100 rpm. How long to get close? A peak of 112 gives an [[overshoot|overshoot]] of 12 rpm. How long before speed stays between 98 and 102? What gap remains after a load is added? Measure these separately.

If a device can sustain only 80 rpm, raising a request from 100 to 120 cannot fix it. An output at its limit is in [[saturation|saturation]]. Revisit load, power, gearing or the target before changing response strength.

## H6　Ask four questions in order { #H6 }

{{diagram:choose}}

Keep target, measurement, action and evidence together. Before changing a method, identify the specific number it should improve, then retest under matched conditions.

---
Speed stays below target. Should you increase the proportional gain first?
Check the speed units, power, load and output limits first. Look for delayed readings. Compare gains once the target is reachable and measurements are trustworthy.
I’m learning how a motor approaches 100 rpm from rest. Ask me to estimate the time constant from 63.2 rpm at 0.2 seconds and 86.5 rpm at 0.4 seconds. Then introduce P, I and D one at a time using a bicycle approaching a stop line. Ask for an example after each.
