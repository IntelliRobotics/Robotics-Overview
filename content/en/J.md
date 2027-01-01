You press “forward” and the rover moves after a pause. The wait could be in the handset, a computer, a communication link or the motor. Follow a single message.

## J1　Turn a spoken rule into a program { #J1 }

A program is a set of instructions a computer can execute. Name a calculation and specify what it accepts and returns. You now have a **function**. A “gap” function takes a target and a measured position and returns their difference.

Give it three paper tests. Keep the target at 100 cm and use positions 97, 100 and 104 cm. The answers should be 3, 0 and −4 cm. This simple exercise can catch reversed subtraction before connecting hardware.

A named place to hold a reading is a variable. To keep ten readings you can arrange ten places in order. Choose how to store information by thinking about how you will retrieve it.

## J2　Which board does which job? { #J2 }

Small boards near a handset or motor often carry a chip that computes, stores numbers and exchanges signals with the outside world. A chip combining these functions is a [[mcu|microcontroller]], or MCU. Regularly counting wheel turns is a good fit.

An image contains many cells of colour. Another computer may handle the heavier work. Performing similar calculations in several units at the same time is **parallel computing**. After dividing the work, agree on messages, times and units between the boards.

## J3　Connect a program to the outside world { #J3 }

Programs built into a device are [[embedded|embedded software]]. Picture an alarm that rings at regular intervals. Each time, record the wheel reading and time, then calculate the next command.

Some events arrive unexpectedly. A mechanism that lets a processor pause its current work, record an event and then return is an **interrupt**. Long interruptions can delay regular tasks.

## J4　Why a fast average can be too slow { #J4 }

One second contains 1,000 milliseconds. Suppose a command must be updated every 10 milliseconds, before the next round. The ability to deliver results by the agreed deadline is part of [[real-time|real-time behaviour]].

{{lab:clock}}

Set the last round to 14 ms. The mean for ten rounds is just 5 ms, yet one deadline was missed. Log the time spent waiting, computing and sending separately. Variation in the gaps between successive updates is often called **jitter**.

## J5　Help two boards understand each other { #J5 }

A shared path for messages is called a [[bus|bus]]. When several devices want to talk at once, they need a rule for priority. A common robotics example is the [[can|CAN bus]], which arbitrates between competing messages.

| Name | First question it solves |
| --- | --- |
| UART | How can two ends send a series of bits at an agreed rate and format? |
| I²C | How can a shared link address several small devices? |
| SPI | How can a clock coordinate data exchange while another signal selects a device? |
| Ethernet | How can computers and cameras exchange large amounts of data? |

For any channel, define each number, its sender, measurement time and update interval. Waiting past a defined limit is a [[timeout|timeout]]. An old “forward” message should not count as a fresh request forever.

## J6　What if two commands want to drive? { #J6 }

In a programming framework used in [[frc|FRC]], the drive is a resource. Manual driving and automatic alignment both declare that they require it. A **scheduler** decides when the commands can run.

If the current command permits interruption, end it and perform its cleanup before automatic alignment begins. Otherwise the new command can be rejected. A configured default drive command can resume when the resource becomes free. Define what happens to the previous output on interruption.

## J7　Coordinate vision and driving { #J7 }

In one [[rm|RoboMaster]] training setup a larger computer handles the camera and a smaller board reads motors and controls motion regularly. If vision reports “five degrees left”, the board needs a reference, camera or body, and the picture’s time and expiry. Dividing the work does not remove delay.

## J8　Make the next investigation easier { #J8 }

Record inputs, decisions, outputs and times in sequence. That gives you a [[log|log]]. Here is one constructed for practice.

| Time | Event |
| --- | --- |
| 0 ms | Handset requests forward motion |
| 3 ms | Board receives the request |
| 5 ms | Program calculates and sends the command |
| 17 ms | First wheel movement is recorded |

From sending to detecting motion took 12 ms. That interval includes transmission, sensing and the wait until the next reading. We cannot assign it all to the motor.

Save the software version, settings, message agreement and tests. After a person or an AI changes code, rerun the three paper cases and then check how the pieces work together.

---
A calculation takes just 2 ms. Does that guarantee an update every 10 ms?
Also check waiting for input, interruptions, transmission and the longest computation. Measure the whole interval from needing a reading to delivering the command.
Use a restaurant taking, preparing and serving an order to explain a rover command. Give me a four-line log in milliseconds and ask me to separate waiting and computation. Help me explain why time from sending a command to detecting motion is not just motor response time.
