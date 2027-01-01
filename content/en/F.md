A set square gives you a known 90° angle. The rover’s angle sensor reports 93° ten times in a row. Would you rate the sensor as good or bad?

## F1　Closeness and agreement { #F1 }

The ten readings agree with one another. That shows good [[precision|precision]] in these repeated trials. All ten are 3° away from the reference, so [[accuracy|accuracy]] needs attention. Both judgements can be true.

| Known angle | Sensor A | Sensor B |
| --- | --- | --- |
| 0° | 3° | 0° |
| 45° | 48° | 46.5° |
| 90° | 93° | 93° |

At 90° the sensors agree. A reads 3° high at all three positions. Subtracting 3° is worth testing. B’s excess varies with angle. Taking 3° off every reading would spoil its correct zero.

Using known references to establish the relationship between readings and real values is [[calibration|calibration]]. Find the relationship and reserve an unused angle, perhaps 60°, to test the correction.

## F2　Turn positions into speeds { #F2 }

A wheel with 100 counts and 20 cm per turn gives 0.2 cm per count. The smallest step you can distinguish is the **resolution**. Five more counts in 0.1 seconds suggest 1 cm of travel, an average of 10 cm per second.

At low speeds the count may stay the same for a short interval. The rover could still be moving. Wait longer or time the gap between two counts. Check whether the [[encoder|encoder]] counts changes or can report an absolute angle at power-up.

## F3　Add up little turns { #F3 }

A [[gyro|gyroscope]] measures how quickly something turns. Turning left at 30 degrees per second for 2 seconds changes the heading by 60°. Add the small changes over successive intervals to estimate direction.

Suppose a stationary sensor reports an extra 0.5 degrees per second. A systematic offset like this is a [[bias|bias]]. As the small extras add up, the estimated heading moves farther from the truth. That gradual departure is [[drift|drift]].

{{lab:drift}}

At ten readings per second each covers 0.1 seconds and contributes 0.05° of extra turn. At a hundred per second each contributes only 0.005°. After 120 seconds both add up to 60°. More frequent readings leave the fixed bias in place.

## F4　Choose the question before the device { #F4 }

- **Have we reached the end?** A limit switch triggered at a chosen position can give a clear yes.
- **How far away?** Send sound or light and time the reflection. The signal travels out and back, so divide its total travel distance by two.
- **How hard are we pressing?** A force sensor can turn tiny deformations into a measurement of force.
- **What is that?** A camera gives you a picture. Recognising an object takes more work, as the next chapter explains.

## F5　What does smoothing cost? { #F5 }

Taking readings at intervals is [[sampling|sampling]]. If the object is still and the numbers jump between 99, 101 and 100, the unwanted variation is [[noise|noise]]. Using the average of the last three readings, 100, is one form of [[filter|filtering]].

Now consider 100, 100 and 130. If the rover really did move, the average of 110 lags the latest position by 20. There is a trade-off between smoothness and prompt response. Keep the raw readings, processed results and capture times together so you can find where the wait was introduced.

---
Are ten readings at 90° enough to subtract 3° at every angle?
No. Sensors A and B agree at 90° but differ elsewhere. Use several known angles to find the relationship, then test it on fresh data.
A sensor reports 93 degrees ten times for a true angle of 90 degrees. Let me distinguish accuracy from precision. Give me two sets of readings at different angles and ask when a single 3-degree correction would work.
