// Flow measurement and PWM speed control for the regenerative pump test rig.
//
// - YF-S201 Hall-effect flow sensor on pin 2 (interrupt), pulses counted per second
// - HW-039 (BTS7960-type) H-bridge motor driver; only the R_PWM channel is used
// - The pump speed is set by a "supply voltage" value that is mapped to an
//   8-bit PWM duty cycle: duty = voltage / 12 V * 255
//
// This is the project sketch ("code uptill now" in the hardware notes) with
// comments added. Logic and constants are unchanged; see the notes at the end.

// Pin numbers
const int sensorPin = 2;   // YF-S201 signal
const int R_IS = 6;        // HW-039 current sense (unused, held low)
const int R_EN = 8;        // HW-039 right enable
const int R_PWM = 3;       // HW-039 right PWM -> pump speed
const int L_IS = 7;
const int L_EN = 4;
const int L_PWM = 5;

// Constants
const float density = 997;        // water density, kg/m^3
const int maxRPM = 8000;          // not used below
const float voltageValue = 6.0;   // speed set-point, volts (4 to 12 V on the rig)

// State
volatile long pulse = 0;
unsigned long lastTime = 0;
float volumeFlowRate = 0.0;
float massFlowRate = 0.0;

void setup() {
  Serial.begin(9600);

  pinMode(sensorPin, INPUT);
  attachInterrupt(digitalPinToInterrupt(sensorPin), increase, RISING);

  pinMode(R_IS, OUTPUT);
  pinMode(R_EN, OUTPUT);
  pinMode(R_PWM, OUTPUT);
  pinMode(L_IS, OUTPUT);
  pinMode(L_EN, OUTPUT);
  pinMode(L_PWM, OUTPUT);
  digitalWrite(R_IS, LOW);
  digitalWrite(L_IS, LOW);
  digitalWrite(R_EN, HIGH);
  digitalWrite(L_EN, HIGH);

  analogWrite(R_PWM, 255);  // start at full speed
}

void loop() {
  // Once per second, convert the pulse count to a flow rate
  if (millis() - lastTime > 1000) {
    if (pulse > 0) {
      volumeFlowRate = 2.40494759 * 0.00087875 * pulse;   // calibration from the project notes
      massFlowRate = volumeFlowRate * density / 1000.0;

      Serial.print("Flow Rate: ");
      Serial.print(volumeFlowRate);   // the original prints volumeFlowRate with a "kg/s" label
      Serial.println(" kg/s");
      pulse = 0;
    }
    lastTime = millis();
  }

  // Set pump speed from the voltage set-point
  int dutyCycle = map(voltageValue, 0, 12, 0, 255);
  analogWrite(R_PWM, dutyCycle);
}

void increase() {
  pulse++;
}

// Notes for anyone reusing this sketch
// - The serial line prints volumeFlowRate but labels it kg/s; massFlowRate is
//   computed but not printed. Check which value was logged before reusing it.
// - map() works on integers, so a set-point such as 6.0 V gives 127, not 127.5.
