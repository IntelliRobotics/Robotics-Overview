A university class asks for a plot of speed over time. A team asks why its rover keeps passing the line. Connect these questions and they lead to the same investigation.

[[frc|FRC]] stands for FIRST Robotics Competition. Student teams build and operate robots for a season’s tasks. [[rm|RoboMaster]] includes different events and team roles. We use mobile platforms in university teams as examples. These are learning contexts. Equipment and rules vary by team and season.

## Read across one row first { #compare }

Pick a familiar move, such as pointing the nose at a door. A class might draw direction arrows. One team uses them to steer a vehicle. Another team wants a camera mount to keep pointing at the door as the body moves. A rotating mount that can maintain direction is often called a **gimbal**.

| University question | An FRC exercise | A RoboMaster exercise |
| --- | --- | --- |
| Maths · How do references change? | Field forward versus body forward | Body direction versus gimbal direction |
| Mechanics · Where do forces go? | Frame and lift deflection | Suspension and camera vibration |
| Motors · How does speed respond? | Estimate effort in advance from records | Compare speed requests with motor readings |
| Power · What starts together? | Measure the voltage drop under combined demands | Compare power assigned to each wheel |
| Measurement · Are readings biased? | Check encoder distance with a ruler | Look for heading drift at rest |
| Embedded systems · When is data ready? | Check board and device update times | Examine interactions between timed tasks and interrupts |
| Control · How do we correct? | Hold steering angle or lift height | Let an outer loop request speed from angle error |
| Vision · How does a picture fit the room? | Use known field markers to estimate position | Transform camera directions to the moving body |
| Planning · Which route works? | Time a route for autonomous operation | Replan when obstacles change |
| Software · Who can send commands? | Examine two commands requiring the drive | Agree on messages between devices and tasks |
| Interaction · Who is steering? | Test return of control after assistance | Check that the display shows the current mode |
| Evidence · Can we reproduce it? | Compare simulation, replay and field records | Test a part alone, then with the whole rover |

## Read down a column to trace a stop { #trace }

Find measurement and ask which way the rover faces. Find control and ask how much correction remains. Look at motors and power to see whether the required action is possible at this instant. Finally check the evidence with a separate record of where it stopped.

When comparing code, cover the function names. Fill in five things for a reading. Its value, unit, positive direction, time of capture and allowed range. If those are unclear, changing software libraries may leave the same problem.

## Choose a small project { #choose }

- **Mechanics.** Draw a camera bracket. Mark the holes, the path of its weight to the frame and space for a tool. [Start with structure](../systems/structure.md#B1)
- **Programming.** Write three examples for target minus position and a rule for an expired message. [Start with software](../systems/software.md#J1)
- **Vision.** Mark an object’s image location, lens offset from the nose and capture time. [Start with imaging](../systems/vision.md#G1)
- **Team organisation.** Assign responsibility for loading, departure, stopping and delivery. Define how each step knows the last one is complete. [Start with tasks](../systems/tasks.md#A2)

Take one question to the [ten guided readings](../resources.md#reading). Come back to the paper rover with one testable idea.
---
Two teams use entirely different names for motor functions. How can you tell what transfers?
Compare the meanings of requested and reported values, units, positive directions, update times and limits. Check load and supply conditions. Common physical principles can transfer, while interfaces, parameters and competition rules need separate checks.
Help me compare a university robotics course, FRC and RoboMaster. Ask me to choose a subject, then give three concrete exercises about travelling a metre and stopping. Ask which principles transfer and what parameters or rules need checking again.
