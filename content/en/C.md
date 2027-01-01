Lay a book flat on a table. Let its top edge be the front of a rover. Stay in place and turn the book to the right. When you now say “forward”, do you mean towards the book’s top edge or towards the same wall as before?

## C1　Give directions a reference { #C1 }

Mark an origin on paper. Draw two arrows pointing east and north in the room. Let each square mean ten centimetres. The origin, directions and units define a [[frame|coordinate frame]].

Draw two more arrows on the rover. One points forward and one to its left. They turn with the body. When the rover faces north, east is to its right. When it faces east, east is straight ahead.

{{diagram:frame}}

“20 cm east and 10 cm north” and “20 cm forward and 10 cm left” describe the same point when the origins coincide and the rover faces east.

## C2　Can the body move sideways without turning? { #C2 }

The base that supports and moves a vehicle is its [[chassis|chassis]]. Look at how it touches the ground to predict which directions will be easy.

| Wheel arrangement | How it moves |
| --- | --- |
| [[differential|Differential drive]] with separate left and right drives | Different distances turn the body. Direct sideways motion is usually unavailable. |
| Front steering like a car | Curved turns need room. |
| Mecanum wheels with slanted rollers | Coordinating the directions and speeds of four wheels can give sideways motion. |
| Independently steered [[swerve|swerve modules]] | Point the wheels in the desired direction and roll together. |

Tracks have more contact area and frequently slide while turning. Legs lift off the floor, changing which points support the body.

## C3　From wheels to body and back { #C3 }

Imagine two parallel pens 30 cm apart as the wheels. Move both forwards 20 cm and the body goes straight. Hold the left still and roll the right forwards. The body turns left. On a level floor with pure rolling, the signed distance traced by the axle midpoint is the average of the signed wheel distances.

Predicting body motion from wheel motion is the forward problem. Choosing wheel motions to give a desired straight move, turn or spin is the inverse problem. This study of the geometry of motion is [[kinematics|kinematics]].

## C4　Why reverse a swerve wheel? { #C4 }

A swerve module has two jobs. One motor steers the wheel and another rolls it. The measured direction also needs a reference. Otherwise the program’s idea of straight ahead may be several degrees off.

Draw an arrow on paper. Let right be 0°, up 90° and down −90°. The wheel points at −89°, almost down. You want motion upwards at 2 metres per second.

1. Steer from −89° to 90°, turning through 179°, and roll forward.
2. Steer just 1° to −90° and reverse the wheel. Rolling backwards while aimed down still moves it upwards.

The final ground velocity is the same. During a spin, each wheel travels along a small circle around the turning centre, pointing along the circle at that instant. Wheels farther out cover more distance in the same time. For simultaneous translation and rotation, place the two velocity arrows head to tail.

## C5　Can the floor supply the push? { #C5 }

An empty cart accelerates more easily under the same push than one full of books. Studying how forces change motion takes us into [[dynamics|dynamics]]. Available [[friction|friction]] is limited. A large request can cause [[slip|slip]] and make a wheel-based distance estimate unreliable.

## C6　Why keep heavy objects low? { #C6 }

Imagine balancing a piece of cardboard. Its balance point depends on how the mass is distributed. Average the positions of the parts, giving greater weight to heavier ones, to find the [[com|centre of mass]]. On level ground at rest, its vertical projection should fall within the region enclosed by the wheel contacts. Near an edge there is less room for tilt.

Acceleration, braking and cornering redistribute wheel loads. For a simplified paper comparison, divide the horizontal distance to the potential tipping edge by the height of the centre of mass. A smaller ratio makes wheel lift easier under comparable grip. Lowering the load, widening the support or turning before lifting can help. Real stability also depends on slope, tyres and moving loads.

---
The rover faces east. The driver wants eastward travel in the room. Should the body move forward or right?
Forward relative to the body. Define the reference first. A body-relative move to the right would head south in the room.
Help me draw separate arrows for the room and the rover. Give me three headings and ask me to express east in rover directions. Then explain how pointing down and rolling backwards can save 178 degrees of steering travel.
