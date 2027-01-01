A fast little motor must lift a bottle of water from the floor to a table. Imagine turning a drum by hand to wind up a cord. The bottle rises as the cord winds in. Two questions matter. Can you turn the drum, and can you do it in time?

## D1　Trade speed for turning effort { #D1 }

A push at a door handle opens the door more easily than the same push near the hinge. The turning effect of a force is [[torque|torque]]. For a perpendicular push, multiply force by distance from the axis. Force is measured in newtons and distance in metres, so the unit is the newton metre.

Suppose the bottle pulls down with about 10 newtons and the drum radius is 0.05 metres. Lifting at steady speed takes about **10 × 0.05 = 0.5 newton metres**. This leaves out cord weight, friction and starting acceleration.

If five motor turns give one output turn, the [[ratio|reduction ratio]] is 5. A motor delivering 0.2 newton metres would ideally give 1 at the output. With a tenth lost, [[efficiency|efficiency]] is 90% and the output is about 0.9 newton metres.

{{lab:gear}}

At 600 motor revolutions per minute, a reduction of 5 gives 120 revolutions per minute, or two per second. A drum of radius 5 cm takes in about 31.4 cm of cord per turn, so it lifts about 62.8 cm per second. Compare that with the required travel and time.

## D2　Constrain motion to a useful direction { #D2 }

A door rotates on a hinge. A drawer slides along a rail. In an idealised description each has one independent way to move, one [[dof|degree of freedom]]. Combine several joints to change the direction and range of motion.

| Desired move | One mechanism | Detail to check |
| --- | --- | --- |
| Rotation to straight motion | A gear drives a toothed bar | A small gap can delay reversal. |
| Turn distant shafts together | Join them with a toothed belt | Belt stretch and tension matter. |
| Raise a platform | Rails guide it and a drum winds cord | The lift must stop at the top. |

## D3　Reaching a point can leave no room to move { #D3 }

Stretch your arm so your fingertips just touch a wall. Keep your body still. Try to move those fingertips a little farther straight ahead. Now bend your elbow. You have room to extend again.

All the positions an arm can reach form its **workspace**. In certain postures it loses the ability to move instantly in a particular direction. Such a posture is called a **singularity**. Finding joint angles is only part of the task. Check which moves are possible next.

The tool touching the object is the [[gripper|end effector]]. A rigid gripper may crush an empty paper cup. A little flexibility at the contact can accommodate differences in shape and alignment.

## D4　Read a competition mechanism as a sequence { #D4 }

Two rollers can draw objects through an entrance. A second section separates one object at a time. A lift brings each to the required height. A gripper releases it.

If two objects jam in the entrance, ask who checks that the previous one has cleared. A switch that detects a blocked opening may help more than faster rollers. The question crosses mechanics, measurement and software.

## D5　Read a motor data sheet { #D5 }

Motors and cylinders that use compressed air to push a piston both convert energy to movement. Both are [[actuator|actuators]]. Think about four different operating conditions.

- **Starting** overcomes resistance and accelerates the load.
- **Steady motion** needs speed and torque at the same time.
- **Holding** may consume energy even without motion. Duration matters.
- **Stall** means the motor tries to turn but cannot. It can heat quickly. Study [[stall|stall]] from a data sheet without trying it on hardware.

No-load speed and stall torque belong to different operating conditions. Combining the maximum values gives an impossible operating point. Check continuous torque and cooling conditions before judging long-term capacity.

---
The bottle lifts but too slowly. What happens if you raise the reduction ratio from 5 to 10?
For fixed motor conditions and efficiency, the output torque doubles and speed halves. The bottle rises more slowly. Revisit the load, balancing, drum radius and time to see whether a lower ratio is possible.
Use a cord and drum lifting a water bottle to introduce torque, speed, reduction ratio and efficiency. Introduce one term at a time. With 600 rpm, 0.2 newton metres and 90% efficiency, let me compare ratios of 5 and 10.
