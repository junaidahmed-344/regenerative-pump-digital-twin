# Arduino firmware

Two sketches ran on the Arduino Uno of the test rig. Both are copied from the project notes
in Google Drive, with comments added.

| Sketch | What it does |
|---|---|
| [`rpm_ir_sensor/`](rpm_ir_sensor/rpm_ir_sensor.ino) | Counts pulses from the IR sensor aimed at the marked cooling-fan blade and prints the pump speed in RPM every 2 s. |
| [`flow_and_pwm_control/`](flow_and_pwm_control/flow_and_pwm_control.ino) | Reads the YF-S201 flow sensor and sets the pump speed through the HW-039 motor driver with PWM, `duty = V / 12 × 255`. |

The changes from the originals are listed at the top or bottom of each file. Open a sketch in
the Arduino IDE, choose **Arduino Uno**, and upload. Readings go out on the serial port at
9600 baud.

Both sketches use pin 3 (interrupt 1 for the IR sensor, R_PWM for the driver), so they ran as
separate sketches, not together on one board as written.

The pressure sensors (2 × HK1100C) were read on the same board; their sketch was not in the
Drive folder.
