import RPi.GPIO as GPIO
import time

def unlock_door():
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(18, GPIO.OUT)  # پین ۱۸ رزبری پای
    GPIO.output(18, GPIO.HIGH)  # فعال‌سازی رله
    time.sleep(3)              # ۳ ثانیه باز بودن در
    GPIO.output(18, GPIO.LOW)  # غیر فعال کردن رله
    GPIO.cleanup()
