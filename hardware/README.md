# Test rig hardware

The rig runs the pump in a closed loop and records the quantities that drive the twin.

<p align="center">
<img src="../figures/thesis/hardware_setup.png" width="48%">
<img src="../figures/thesis/validation_rig.png" width="42%">
</p>

## Build

- Wooden table, 18 × 18 in and 2 ft high, with two shelves (8 in and 2 ft).
- The pump is fixed on the lower shelf on a rubber pad to damp vibration.
- A 20 L water tank on the upper shelf feeds the pump; the discharge returns to the tank,
  so the loop is closed. Garden hose, reducers and elbows connect the parts.
- A dedicated supply powers the pump and electronics so the rig is stand-alone.

## Components

| Component | Part | Role |
|---|---|---|
| Pump | LSWQB-12, 12 V DC regenerative pump: 180 W, 15 A, max head 15 m, max suction 5 m, max flow 1.5 m³/h | physical asset |
| Motor driver | HW-039 (BTS7960-type H-bridge) | sets pump speed by PWM from the Arduino |
| Pressure sensors | 2 × HK1100C, inlet and outlet | live inputs to the twin |
| Speed sensor | IR sensor aimed at a marked cooling-fan blade | live input to the twin |
| Flow sensor | YF-S201 Hall-effect, at the outlet | CFD validation only |
| Controller | Arduino Uno | data acquisition and PWM speed control |

## Speed control

The Arduino writes an 8-bit PWM duty cycle to the HW-039, which switches the 12 V supply to the
pump. The duty cycle is set from a target voltage, duty = V / 12 × 255, so 255 is full speed.
Between 4 V and 12 V the pump ran from 910 to 2,300 rpm
([`data/rig_operating_points.csv`](../data/rig_operating_points.csv)).

<p align="center"><img src="../figures/rig_operating_points.png" width="95%"></p>

The sketches are in [`firmware/`](../firmware).

Signal path: sensors → Arduino Uno → PC → Twin Builder model → dashboard.
