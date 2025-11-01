#include <Stepper.h>

const int stepsPerRevolution = 2048; // for 28BYJ-48

// Pins connected to ULN2003 driver
Stepper stepper(stepsPerRevolution, 8, 10, 9, 11);

int currentAngle = 0; // current motor position in degrees

void setup() {
  Serial.begin(9600);
  stepper.setSpeed(15); // RPM, adjust for smoother/faster movement
}

void loop() {
  if (Serial.available() > 0) {
    String angleStr = Serial.readStringUntil('\n');
    int targetAngle = angleStr.toInt();
    
    // Compute the steps needed to move
    int stepDiff = map(targetAngle - currentAngle, -90, 90, -stepsPerRevolution/2, stepsPerRevolution/2);
    
    // Move stepper
    stepper.step(stepDiff);
    
    // Update current angle
    currentAngle = targetAngle;
  }
}
