You have no rover yet. The stopping program runs ten times on a computer and gets every stop right. What can you claim about the real rover? Begin by listing which features of a real floor exist in your computer’s floor.

## L1　Cut continuous motion into small steps { #L1 }

Suppose speed increases from rest by 20 cm per second each second. The first second begins at zero and ends at 20 cm/s. Under uniform acceleration the mean speed is 10 cm/s, giving 10 cm of travel.

A computer can split the second into pieces, multiply the speed at the start of each piece by its duration and add the distances. Using the start of a step to predict the next value is the **forward Euler method**.

| Step duration | Speeds sampled (cm/s) | Total travel |
| --- | --- | --- |
| 1 second | 0 | 0 cm |
| 0.5 seconds | 0, 10 | 5 cm |
| 0.25 seconds | 0, 5, 10, 15 | 7.5 cm |

Shorter steps move the estimate towards 10 cm. Halve the duration again to get 8.75 cm. Changing only the calculation step changed the conclusion from stationary to moving. Check the numerical method too.

## L2　What has to be in the model? { #L2 }

Running a [[model|model]] over time on a computer is a [[simulation|simulation]]. A single calculation checks whether five turns give 100 cm. Explaining an overshoot also needs speed, braking, measurement delay and contact with the floor.

| Question | Starting point |
| --- | --- |
| Turns to distance | Paper or a spreadsheet, then a programming language such as Python to repeat calculations |
| Two correction methods | Compare position curves for the same input in a modelling tool such as Simulink |
| Wheels on different surfaces | A model of contact and friction, for example in MuJoCo |
| Did the whole program receive its messages? | Run virtual sensors with the robot program using Webots, Gazebo or a competition simulator |

Write the claim first, then decide whether a more elaborate tool is useful. Paper is enough for this page.

## L3　What can yesterday’s record prove? { #L3 }

Give yesterday’s wheel readings and images to today’s program in sequence. This is [[replay|log replay]]. It can reveal the first moment the new program would start slowing earlier.

Yesterday’s journey has already happened. Today’s new command cannot change yesterday’s next picture. To test whether earlier braking reduces overshoot, the new action needs to influence the next input. Let a simulated rover move under the new command and generate fresh readings. That is a [[closed-loop|closed-loop]] experiment.

Increase realism in steps. Interact with models first, then bring in the actual program, the target processor and eventually checked hardware. At each layer, note what you have newly tested and what remains simulated.

## L4　Design a fair comparison { #L4 }

Turn “the new version is better” into a claim that can fail. For example, “On the same floor from the same start, the new version passes more of ten stops.” The old version is the [[baseline|baseline]]. Alternate versions. Keep the start, load and measurement method consistent and record every result.

Compare two practice sets. A stops at 96, 100 and 104 cm. B stops at 99, 100 and 101 cm. Both means are 100. A passes once, B three times. Average the unsigned distances from the target and A misses by about 2.67 cm, B by about 0.67 cm.

Three stops demonstrate that equal means can hide different performance. They cannot establish that B wins on every floor.

## L5　Ask what “it works” really means { #L5 }

| Question | Evidence |
| --- | --- |
| [[verification|Verification]] · Does the code compute correctly? | Five turns at 20 cm give 100 cm. |
| [[validation|Validation]] · Does the model fit this floor? | Check with an independent ruler, especially for slip. |
| [[calibration|Calibration]] · What came from a reference? | Estimate circumference on a known run and keep another run for checking. |
| Sensitivity · What if a parameter changes a little? | A 1% larger circumference gives 1% more distance at the same count. |
| [[robust|Robustness]] · Does it still pass under change? | Repeat over the specified range of loads. |
| Reproducibility · Can someone else repeat it? | Keep the version, inputs and configuration. |
| [[generalization|Generalization]] · Does it work somewhere new? | Save an unused floor for a final test. |

## L6　Give a conclusion its boundaries { #L6 }

Write a five-sentence report. State the question, comparison and fixed conditions, raw data, supported conclusion and one remaining uncertainty.

For a research project, search for “stopping error” and related phrases, then follow the cited experiments. Save versions and parameters and disclose which parts came from your observations and which used AI assistance. Remove one new feature and check whether performance falls. This way of testing a component’s contribution is an **ablation study**.

---
The new program sends a brake command earlier during replay. Does this prove a more accurate final stop?
It proves a different decision on that recorded input. To compare stops you need a simulation that reacts to new actions or a suitable independent test with the same criteria.
Review the claim “I replayed ten old runs. My new program braked earlier every time, so the real rover will stop more accurately.” Ask whether new actions can change old inputs. Help me write a narrower conclusion and plan a closed-loop test.
