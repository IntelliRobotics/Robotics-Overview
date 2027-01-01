A new bracket holds the rover’s camera. At rest the lens points at the tape. As the rover starts, the view dips. The bracket is intact and the screws look tight. What changed?

## B1　Look at the connections first { #B1 }

Draw the camera, bracket and frame together. A side view shows the overhang. A top view shows the spacing of the mounting holes. Agree on a surface everyone can measure from. Engineers call it a **datum plane**.

Drawing parts to size and checking how they fit on a computer is [[cad|computer-aided design]], or CAD. Put a hole centre 10 mm from an edge. Change the length of the plate. Did the hole move with an edge that should have stayed fixed?

Manufacturing allows small variations. A hole allowed to measure between 9.9 and 10.1 mm has a [[tolerance|tolerance]] of 0.2 mm. Several small variations in the same direction can add up to a large assembly error.

## B2　Strong and stiff describe different things { #B2 }

Gently bend a plastic ruler and release it. The ruler can spring back and still change position while pressed. If the camera takes a picture during that bend, restoring the bracket later cannot fix the picture.

**Which part bends less under the same force?** That asks about [[stiffness|stiffness]]. **When does permanent deformation or failure occur?** That asks about [[strength|strength]]. Shape, thickness and support position also affect how the part behaves.

| Material | Possible use | Question to ask |
| --- | --- | --- |
| Aluminium alloy | Light bracket | Is it stiff enough after reducing mass? |
| Steel | Shafts and fasteners | Is the extra weight acceptable? |
| Clear polycarbonate | Cover | Can it deflect into the lens or block the view? |
| Elastic plastic | Cushion | How quickly does it recover after compression? |

## B3　Follow the forces to the bend { #B3 }

The camera’s weight passes through the bracket and screws to the frame. Forces and twisting actions on a part are its [[load|load]]. Draw the bracket alone and mark the downward pull of the camera and the support at the fixed end. This is a **free-body diagram**.

A slender bracket fixed at one end is like a ruler overhanging a desk. It’s a **cantilever**. Keep the same material, cross-section and small force at the tip. Doubling its length then multiplies the sag by approximately 2 × 2 × 2, or eight.

{{lab:beam}}

Moving the camera closer to the fixing or adding a support might be good first changes. A heavier material is just one option.

## B4　Why does the picture shake at one speed? { #B4 }

Small pushes at the right rhythm can build up a large swing. Motors and wheels can also deliver repeated forces. When that rhythm is close to one at which the bracket naturally vibrates, [[resonance|resonance]] can occur.

Compare recordings with a short and a long overhang. Keep other conditions fixed and note the speeds with the most shake. If the worst speed moves with bracket length, investigate the structure further. A single comparison cannot rule out an uneven wheel or image processing delay.

## B5　Three places to check before assembly { #B5 }

Cutting material away from a block is subtractive manufacturing. Adding it in layers is additive manufacturing, such as 3D printing. A layered bracket can resist pulls differently in different directions.

Check **mounts** for alignment, **loaded parts** for excessive bending and **service access** for unplugging a cable or removing a screw. Pass on the material, dimensions, quantities and version with the drawing.

---
The camera bracket originally sagged 0.8 mm. What happens if you halve the overhang under the ideal conditions?
Half the length gives one eighth of the sag, about 0.1 mm. Revisit the estimate if the support or cross-section changes.
I have a camera bracket fixed at one end. Use a plastic ruler over a desk to explain stiffness and strength. Ask me to predict what doubling the length does. Identify the conditions needed for the factor of eight.
