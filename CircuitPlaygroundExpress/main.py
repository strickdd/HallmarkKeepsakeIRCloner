import board
import digitalio
import pulseio
import time
import array
import neopixel

# -------------------------
# SETUP & CONFIGURATION
# -------------------------

pixels = neopixel.NeoPixel(board.NEOPIXEL, 10, brightness=0.2, auto_write=True)

button_a = digitalio.DigitalInOut(board.BUTTON_A)
button_a.switch_to_input(pull=digitalio.Pull.DOWN)

button_b = digitalio.DigitalInOut(board.BUTTON_B)
button_b.switch_to_input(pull=digitalio.Pull.DOWN)

ir_rx_pin = board.IR_RX
pulse_in = pulseio.PulseIn(ir_rx_pin, maxlen=120, idle_state=True)
pulse_in.pause()

ir_tx_pin = board.IR_TX
try:
    pulse_out = pulseio.PulseOut(ir_tx_pin, frequency=38000, duty_cycle=2**15)
except Exception as e:
    print(f"Error initializing IR TX: {e}")
    pulse_out = None

# -------------------------
# PRE-LOADED CODES
# The only code left is confirmed to work with the "A New Hope" Deathstar tree topper. Other storytelling remotes may vary.
# -------------------------
stored_codes = [
    [6066, 1459, 616, 1455, 641, 1456, 639, 473, 1644, 477, 1658, 462, 1674, 471, 1675, 1456, 589, 16876, 6070, 1455, 629, 1441, 634, 1463, 662, 450, 1666, 455, 1671, 449, 1687, 459, 1646, 1484, 581, 16779, 6043, 1483, 633, 1465, 631, 1440, 666, 446, 1670, 450, 1676, 471, 1665, 455, 1691, 1439, 606]
]

current_code_index = -1

def clear_pixels():
    pixels.fill((0, 0, 0))

def blink_color(color, times=1, delay=0.1):
    for _ in range(times):
        pixels.fill(color)
        time.sleep(delay)
        clear_pixels()
        time.sleep(delay)

def capture_ir_codes(duration=3.0):
    print(f"\n--- ENTERING CAPTURE MODE ({duration}s) ---")
    blink_color((50, 50, 50), times=1, delay=0.05)

    pulse_in.clear()
    pulse_in.resume()

    start_time = time.monotonic()

    while (time.monotonic() - start_time) < duration:
        length = len(pulse_in)
        if length > 0:
            time.sleep(0.1)
            pulse_in.pause()

            length = len(pulse_in)

            captured_code = []
            for i in range(length):
                captured_code.append(pulse_in[i])

            if captured_code not in stored_codes:
                stored_codes.append(captured_code)
                print(f"Captured Code #{len(stored_codes)-1} (Length: {length})")
                print(f"Data: {captured_code}")
                blink_color((255, 200, 0), times=1, delay=0.1)
            else:
                print("Duplicate code detected, ignoring.")

            pulse_in.clear()
            pulse_in.resume()

    pulse_in.pause()
    print("--- CAPTURE WINDOW CLOSED ---")
    blink_color((128, 0, 128), times=2, delay=0.2)

def transmit_next_code():
    global current_code_index

    if not pulse_out:
        print("TX Error: PulseOut not initialized correctly.")
        blink_color((255, 0, 0), times=2)
        return

    if not stored_codes:
        print("No codes stored! Press A to capture first.")
        blink_color((255, 0, 0), times=3)
        return

    current_code_index += 1
    if current_code_index >= len(stored_codes):
        current_code_index = 0
        print("List wrapped to start.")

    clear_pixels()
    pixel_pos = current_code_index % 10
    pixels[pixel_pos] = (0, 255, 0)

    print(f"Transmitting Code #{current_code_index} (Pixel {pixel_pos}, Len {len(stored_codes[current_code_index])})...")

    try:
        code_to_send = array.array('H', stored_codes[current_code_index])
        pulse_out.send(code_to_send)
    except Exception as e:
        print(f"TX Error: {e}")

print("System Ready: Hallmark IR Replicator")
print("Press A to Capture (3s window)")
print("Press B to Transmit/Cycle")

blink_color((0, 0, 50), times=1)

while True:
    if button_a.value:
        capture_ir_codes()
        while button_a.value:
            time.sleep(0.01)

    if button_b.value:
        transmit_next_code()
        while button_b.value:
            time.sleep(0.01)

    time.sleep(0.01)
