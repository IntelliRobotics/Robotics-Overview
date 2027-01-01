A teammate built automatic alignment. The driver switches it off during every match. Sometimes pressing the button seems to do nothing. Sometimes the rover keeps turning after release. Look at the problem from the driver’s seat.

## K1　Why move after the stick is released? { #K1 }

Operating a robot from a distance using a controller and a view is **teleoperation**. Imagine a joystick ranging from −100 to 100. At rest it should read zero but wobbles between −2 and 2. Taking every value literally sends small unwanted motion requests.

On paper, treat −3 to 3 as zero. This unresponsive range is a [[deadband|deadband]]. Make it too large and fine steering becomes difficult. Record the released stick and consider how small a deliberate adjustment should be.

Also agree whether forward follows the driver, room or rover. Changing that reference can undo a learned habit even when the buttons stay the same.

## K2　Make control ownership visible { #K2 }

Write an agreement for automatic alignment. Holding a button requests help. Only start with a clear marker and timely data. Display “Alignment active”. Define what happens on release, loss of sight or lost communication.

| Situation | Message to the person | Program check |
| --- | --- | --- |
| Manual driving | You are in control | Is handset data fresh? |
| Requesting assistance | Looking for a marker | Is the target visible and current? |
| Assistance active | Assistance is steering | Are the conditions still met? |
| Conditions fail | Assistance ended, with a reason | End the old command and enter the agreed controlled state. |

This is a classroom design. A real vehicle on a slope, holding a suspended load or moving at speed may need different responses. The people responsible for the equipment must design and verify the response for its risks.

## K3　Leave attention for the decision { #K3 }

People can track only so much at once. A screen of numbers is detailed, but someone turning a corner may just need to know who is steering and what release will do.

Use words and shapes as well as colour. Keep the conditions, cancellation and reasons for failure in predictable places. When a person must guess which mode the system is in, you have **mode confusion**.

## K4　Compare two interfaces { #K4 }

Sketch two screens on paper. A changes an icon’s colour. B also says “Aligning. Release to exit.” Use the same simulated record to judge which helps you recognise control ownership more quickly. Note time, mistakes and confidence.

If A always comes first, B may be quicker simply through practice. Vary the order to separate learning and fatigue. Start with your own paper records. Check consent, privacy and applicable review requirements before formal research involving others.

## K5　What if a part fails? { #K5 }

The ability to keep doing a job under agreed conditions is [[reliability|reliability]]. Listing what can go wrong, its consequences, how to detect it and what to do is a failure modes and effects analysis, often abbreviated FMEA.

A frozen camera may still show a perfectly clear last image. Checking only for a picture misses the fault. Check that capture times advance too. If a single failed element can defeat the whole job, it is a **single point of failure**. Plan for replacement, retesting and restoring control.

## K6　Help the next teammate investigate { #K6 }

Hand over the conditions for starting and ending a feature, the last failure, steps to reproduce it and the version in use. Ask a new teammate to explain why steering continued after release using only that record. Their unanswered questions show what to document next.

---
A driver likes B better but takes longer with it. How should we interpret that?
Compare mistakes, familiarity and order first. A screen may take slightly longer to read but reduce mistakes. Consider the user’s experience, time and errors together, then weigh them against the task.
Play a first-time book rover driver. I will describe an alignment button. Ask me in turn how it takes over, how I cancel and what happens if the picture freezes. Help me make a paper test sheet.
