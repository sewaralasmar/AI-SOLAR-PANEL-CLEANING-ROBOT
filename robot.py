# Phase 2: draft supervised motion and sensor demonstration
# Do not run until the lab supervisor verifies power and pin wiring.
import RPi.GPIO as GPIO
import time

IN1 = 17
IN2 = 27
IN3 = 22
IN4 = 23
TRIG = 24
ECHO = 25
SERVO = 18

GPIO.setmode(GPIO.BCM)
for pin in [IN1, IN2, IN3, IN4, TRIG, SERVO]:
    GPIO.setup(pin, GPIO.OUT)
    GPIO.output(pin, GPIO.LOW)
GPIO.setup(ECHO, GPIO.IN)

servo = GPIO.PWM(SERVO, 50)
servo.start(7.5)

def stop():
    GPIO.output(IN1, GPIO.LOW)
    GPIO.output(IN2, GPIO.LOW)
    GPIO.output(IN3, GPIO.LOW)
    GPIO.output(IN4, GPIO.LOW)

def forward():
    GPIO.output(IN1, GPIO.HIGH)
    GPIO.output(IN2, GPIO.LOW)
    GPIO.output(IN3, GPIO.HIGH)
    GPIO.output(IN4, GPIO.LOW)

def backward():
    GPIO.output(IN1, GPIO.LOW)
    GPIO.output(IN2, GPIO.HIGH)
    GPIO.output(IN3, GPIO.LOW)
    GPIO.output(IN4, GPIO.HIGH)

def right():
    GPIO.output(IN1, GPIO.HIGH)
    GPIO.output(IN2, GPIO.LOW)
    GPIO.output(IN3, GPIO.LOW)
    GPIO.output(IN4, GPIO.HIGH)

def left():
    GPIO.output(IN1, GPIO.LOW)
    GPIO.output(IN2, GPIO.HIGH)
    GPIO.output(IN3, GPIO.HIGH)
    GPIO.output(IN4, GPIO.LOW)

def get_distance():
    GPIO.output(TRIG, GPIO.LOW)
    time.sleep(0.000002)
    GPIO.output(TRIG, GPIO.HIGH)
    time.sleep(0.00001)
    GPIO.output(TRIG, GPIO.LOW)

    start = time.time()
    while GPIO.input(ECHO) == 0:
        if time.time() - start > 0.04:
            return 0

    start = time.time()
    while GPIO.input(ECHO) == 1:
        if time.time() - start > 0.04:
            return 0

    duration = time.time() - start
    return duration * 34000 / 2

def scan():
    stop()
    servo.ChangeDutyCycle(5)
    time.sleep(1)
    right_distance = get_distance()
    servo.ChangeDutyCycle(10)
    time.sleep(1)
    left_distance = get_distance()
    servo.ChangeDutyCycle(7.5)
    time.sleep(1)
    return right_distance, left_distance

# Default: sensor/decision display only. Motion requires a separate,
# supervised test after the wiring and wheel directions are verified.
MOTION_ENABLED = False

try:
    stop()
    for test in range(3):
        distance = get_distance()
        print("Distance:", distance, "cm")
        if distance == 0:
            print("Invalid reading - stop")
            stop()
        elif distance > 20:
            print("Path clear")
            if MOTION_ENABLED:
                forward()
                time.sleep(0.2)
                stop()
        else:
            print("Obstacle - scan")
            r, l = scan()
            if r > l and r > 20:
                print("Turn right")
                if MOTION_ENABLED:
                    right()
                    time.sleep(0.2)
            elif l > 20:
                print("Turn left")
                if MOTION_ENABLED:
                    left()
                    time.sleep(0.2)
            else:
                print("No confirmed clear path")
            stop()
        time.sleep(0.2)

except KeyboardInterrupt:
    print("Test stopped")
finally:
    stop()
    servo.stop()
    GPIO.cleanup()
