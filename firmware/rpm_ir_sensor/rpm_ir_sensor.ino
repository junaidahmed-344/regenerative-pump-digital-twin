// IR speed sensor for the regenerative pump test rig.
//
// An IR sensor faces the pump's cooling fan, which has one marked blade, so the
// sensor gives one pulse per revolution. Pulses are counted on an interrupt and
// converted to RPM every 2 s, then printed on the serial port.
//
// Wiring: IR sensor output -> Arduino Uno pin 3 (external interrupt 1).
//
// This is the project sketch as written, with comments added. One fix:
// the original called detachInterrupt(0) but attached interrupt 1, so the
// counter was never paused while the RPM was being computed. Both now use 1.

float REV = 0;          // pulses counted since the last reading
int RPM_VALUE;
int PREVIOUS = 0;
int TIME;

void INTERRUPT() {
  REV++;
}

void setup() {
  Serial.begin(9600);
  attachInterrupt(1, INTERRUPT, RISING);
}

void loop() {
  delay(2000);
  detachInterrupt(1);
  TIME = millis() - PREVIOUS;            // elapsed time in ms
  RPM_VALUE = (REV / TIME) * 60000 * 0.001;  // scaling as in the original sketch
  PREVIOUS = millis();
  REV = 0;
  Serial.println(RPM_VALUE);
  attachInterrupt(1, INTERRUPT, RISING);
}
