“This rover is slow. Let’s fit a bigger motor.” Before buying anything, watch a delivery from beginning to end. The motor may run for two seconds while the rover spends eight waiting for someone to load a book.

Putting the people, vehicle, room and rules together, then deciding how the pieces should work together and how to check them, is the job of **systems engineering** here.

## A1　Turn a wish into something testable { #A1 }

For a classroom book delivery, find out who uses the rover, what it carries, how wide the door is and whether there is a step. Suppose there’s a delivery line near the door. Consider six different statements.

| Statement | Question it answers |
| --- | --- |
| Reduce the time classmates wait | [[goal|Goal]] · Why do this? |
| Stop in the zone on at least nine of ten trips | [[requirement|Requirement]] · What counts as done? |
| Pass through a 60 cm doorway | [[constraint|Constraint]] · What limit applies? |
| Set maximum body width to 48 cm | Specification · Which design value? |
| Drive the two wheels separately | Solution · Which approach? |
| Compare seconds from request to handover | [[metric|Metric]] · What do we measure? |

Heavier books don’t change the doorway, but they might change the preferred drive. Keeping requirements separate from solutions helps a team revise a design without losing the purpose.

## A2　Divide the work and reconnect it { #A2 }

Parts working together on a job form a [[system|system]]. Our delivery system includes both the rover and the people working with it.

Split a trip into accepting the request, loading, driving, stopping and unloading. Assign each task to someone or something. What permits each step to begin? If the person loading the books hasn’t moved clear, prevent a start. A condition that blocks an action like this is an [[interlock|interlock]].

When the driving team reports “arrived”, what should the unloading team receive? Agree on front-edge position, whether motion has stopped and when the measurement was made. Use centimetres, define positive as towards the door and keep waiting if readings go stale. These agreements form an [[interface|interface]].

## A3　Is saving half a second worth it? { #A3 }

Imagine a 60-second game. Each parcel delivered earns a point. At five seconds per parcel, A fits in twelve attempts. With a nine-in-ten chance of success each time, the expected average over many rounds is 10.8 points.

B takes only four seconds. It can try fifteen times, with a seven-in-ten chance of success. That gives 10.5 expected points. Saving a second reduced the expected score slightly. B could still win an individual round.

{{lab:cycle}}

First rule out options that break firm constraints. Then compare speed, reliability and cost. If the difference between designs is small compared with variation between test runs, gather more evidence.

## A4　Translate game rules into checks { #A4 }

The [[frc|FIRST Robotics Competition]] and [[rm|RoboMaster]] give teams different settings to practise engineering. Ask three questions about a move. Is a person or a program in charge now? What limits apply to dimensions, power and parts? If a partner needs the same route, who goes first?

Set your own rules for a paper exercise. For a real competition, check the official event and season documents for limits, permitted actions and inspection requirements. The 60 seconds here are a teaching choice.

## A5　Decide what has to happen first { #A5 }

Sketch a two-day plan. On day one, make a cardboard outline the width of the rover and check the doorway. On day two, use a worksheet to rehearse loading, starting and stopping. Give the results to a teammate who hasn’t seen the design.

If the frame dimensions determine the box and the box determines the gripper, these decisions have an order. The longest chain of dependent tasks that sets the project duration is the **critical path**. Hand over the drawing version, interface agreement, failures and next test conditions.

---
Turn “make the rover faster” into a requirement someone else could test.
For example, carrying one specified book, take at most 20 seconds from the request to rest in the delivery zone on at least nine of ten trips. Specify the start point, floor and timing method as well. These figures are for practice.
I am designing a classroom book rover. Play the user and give me one condition at a time. Ask me to distinguish a goal, requirement, constraint, metric and solution. End with a case where a faster motor did not reduce delivery time.
