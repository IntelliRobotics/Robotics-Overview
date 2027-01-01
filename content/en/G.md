The rover photographs a square marker beside a door. You can say, “The door is on the left of the image.” The rover needs to know how many centimetres separate its nose from the door. Several steps lie between a picture and a room.

## G1　What did the picture flatten? { #G1 }

Zoom into a photo to see tiny cells of colour. Each is a [[pixel|pixel]]. A program can report the upper-left corner of the square at column 120 and row 60. That is still a place in a flat picture.

Move the same card farther from the camera while keeping it face-on. It looks smaller. In a simple model with straight light rays, doubling the distance roughly halves its width in the image. The image width alone cannot distinguish a small nearby card from a large distant one.

## G2　Check three camera questions { #G2 }

Photograph a pattern with known dimensions from several directions. Compare the locations of its features with predicted ones to work out how the camera forms a picture. Keep three questions separate during [[calibration|calibration]].

| Question | What to check |
| --- | --- |
| How does the lens form the picture? | Image centre, magnification and distortion near the edges. These are internal camera properties. |
| Where is the camera on the rover? | Distance from the nose, direction and tilt. These describe the mounting. |
| When was the image taken? | Does its [[timestamp|timestamp]] mean capture or processing completion? Do the clocks agree? |

If a camera 10 cm behind the nose sees the door 50 cm straight ahead, the nose is only about 40 cm from the door. This assumes that the camera, nose and door line up.

## G3　Find the card against the background { #G3 }

A blue card sits on a pale wall. Pick a range of colours for blue. Check each pixel and keep the ones in range. Selecting regions by a cutoff is **thresholding**. Join neighbouring pixels and trace around the edges to find shapes close to quadrilaterals.

Under yellow light the same card may fall outside the chosen range. Inspect the original, then the retained regions, then the boxes drawn around them. Where the card disappeared tells you whether to investigate lighting, colour ranges or shape rules.

## G4　Recognise a marker, then locate yourself { #G4 }

A black and white square marker such as an AprilTag has a readable ID. The ID tells us which marker we saw. Its physical size, its four image corners and a camera model let us estimate its distance and orientation relative to the camera.

Position and orientation together are a [[pose|pose]]. If we know where the marker is in the room and how the camera sits on the rover, we can work backwards to the rover’s pose. A single picture may have several plausible interpretations. Another marker or a later picture can add evidence.

## G5　Let the wheels bridge a gap { #G5 }

Starting from a known position, add up short movements and heading changes. This lets the rover continue to estimate its position when the door is hidden. This is [[odometry|odometry]]. Overcount by 1 cm per turn and ten turns can add 10 cm of error. Slip can add a sudden jump.

## G6　Let clues correct one another { #G6 }

Predict position from the wheels. When the camera supplies fresh evidence, decide how much to correct the prediction. Combining clues like this is [[fusion|sensor fusion]]. A common method, the [[kalman|Kalman filter]], uses uncertainty in the prediction and observation to calculate the correction.

Return to 103 cm and 96 cm. First check for the same time, reference and direction. Then consider slip or an obscured marker. Only then decide how much to trust each reading.

Here we define error as **the reported position minus the true position at the same time**. The stationary camera reads 3 cm high. Now assume each image arrives 50 milliseconds, or 0.05 seconds, late.

{{lab:delay}}

At 2 metres per second forward the older image misses 10 cm, giving −7 cm overall. In reverse at the same speed the error is +13 cm. Their average is the fixed +3 cm bias. Test the delay explanation by predicting −4.5 cm at a new forward speed of 1.5 m/s and comparing with an independent record. Unsynchronised clocks can also produce a similar pattern.

## G7　Learn from pictures { #G7 }

Lighting and backgrounds may vary widely across rooms. People can mark doors in a collection of pictures and teach a program to locate them. Keep pictures for learning, choosing a design and final testing separate.

Neighbouring video frames look alike. Learning from one and treating the next as a test of a new environment can overstate performance. Split data by room or recording session for a more meaningful test of [[generalization|generalization]].

---
The camera always identifies the same marker. Does that give the rover its position in the room?
It also needs the marker’s room location, camera model, marker pose relative to the camera and the mounting relationship between camera and body. If moving, align the times too.
A rover has a camera 10 cm behind its nose. Use a square marker by a door to explain what information is missing between identification, relative pose and the rover’s place in the room. Ask me how delay differs in forward and reverse motion.
