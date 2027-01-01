Change the task to moving a fingertip one metre or flying one metre. The machine still needs a target, measurements and corrections. Its body changes what it can do and what conditions matter.

## Wheels and legs on the ground { #ground }

**01　Differential and omnidirectional bases.** A [[differential|differential drive]] with wheels pointing forward turns by changing the relative speeds of its sides. It cannot generally shift directly left while facing forward. An omnidirectional base can move directly in several directions. Four independent [[swerve|swerve modules]] can all point left to try that move.

**02　Balancing and wheeled-legged robots.** Imagine balancing a broom on your palm. When it tips forward, move your hand forward to catch it. A two-wheeled balancing robot adjusts its lean and moves the wheels to catch itself. Bending legs introduce changes in body height and wheel loading too.

**03　Quadrupeds, bipeds and humanoids.** Lifting a foot removes a support. Where and when the next foot lands affect whether the body can keep going. For slow standing, start with the support under the [[com|centre of mass]]. Fast walking also depends on the direction and speed of the moving body.

[Revisit motion and stability](../systems/chassis.md#C6)

## Bring a tool into contact { #hands }

**04　Industrial arms.** An arm may repeat a move consistently and still miss a part by 3 mm every time. Check the tool tip against a known reference. This is a chance to distinguish [[precision|precision]] from [[accuracy|accuracy]].

**05　Dexterous hands.** A paper cup and a metal cup may need different finger positions and forces. Fingers need to sense contact and the onset of slipping. Converting pressure and sliding into signals gives a robot a sense of touch.

**06　Soft robots.** An inflatable finger can bend along its whole length. At the same pressure its shape may differ between inflation and deflation. This dependence on history is **hysteresis**. Modelling it as perfectly rigid segments can miss that difference.

[Revisit arms and grippers](../systems/actuation.md#D3)

## Away from the ground { #environment }

**07　Drones.** Imagine an upward arrow representing the force from the propellers. Tilt the body and the arrow tilts too. Part of the force now pushes forward and the upward part becomes smaller. To accelerate forward while maintaining height, consider both direction and total thrust.

**08　Underwater robots.** Water pushes up on submerged objects. This is buoyancy. Battery position inside the vehicle can affect its tendency to tilt. Moving forward also means pushing against water resistance. Cutting thrust does not stop the vehicle instantly.

**09　Space robots.** With little external turning action, swinging an arm one way can rotate a free-floating base the other way. The formerly fixed base is now part of the movement.

[Revisit force and motion](../systems/chassis.md#C5)

## Other actors in the scene { #people }

**10　Autonomous vehicles and service robots.** An aisle empty when a path was drawn may have a person in it a moment later. Update the surroundings and check whether the route still works. Options include waiting, replanning or asking a person to take over.

**11　Medical and rehabilitation robots.** Imagine a device moving together with a person’s arm. Both can exert force, so matching positions need not mean matching contact conditions. Researchers must also consider contact force, individual differences and limits set by qualified professionals. This is a comparison of tasks only.

**12　Groups of robots.** Several rovers carrying things may each know what is nearby but must coordinate who enters a narrow door first. Which actions depend on knowing where the other rovers are if communication stops? Which remain independent? Decide before starting.

[Revisit task decisions and coordination](../systems/planning.md#I5)

## Draw your own comparison { #transfer }

Pick two bodies and give them the same movement goal. Write four lines for each. What does it measure? What can it do? How do you check success? Which failure matters most? Matching rows reveal transferable ideas and differences point to useful new subjects.
---
For a drone moving forward one metre while holding height, is forward distance alone enough?
We also need information such as height and body orientation. Tilting for forward motion changes the upward component of thrust. The goal, measurement, correction and testing framework still applies.
I just studied a rover moving one metre. Let me choose an arm, drone or quadruped and compare its goal, sensors, actions, feedback and tests with the rover’s. Ask what knowledge transfers first, then explain each new constraint.
