# Hallmark Keepsake IR Cloner
I needed a way to clone the IR singal from the "A New Hope" keepsake storytelling ornaments. This was so I could trigger it from Home Assistant on-demand, on schedule, etc.

While the IR codes I read are most likely specific to the "A New Hope" collection, this process can be used to clone other storytelling lines.

## Cloning the Signal

### Background
I attempted to clone the IR remote using things like the Harmony Hub and a universal TV remote. I didn't have luck with either so I decided to play around with my [Circuit Playground Express](#using-the-circuit-playground-express).

### Using the Circuit Playground Express
Playing with the Circuit Playground Express (CPX), I found that a lot of the code samples and "how tos" were heavily dependent on the firmare version and library version. For this reason, I'm listing the versions I used to head off any complaints.

__UF2 Version__: 10.0.3
__Circuit Python Libraries__: adafruit-circuitpython-bundle-10.x-mpy-20251210.zip

### Methodology
I worked with Gemini (Google's AI) to help create a new [`main.py`](/CircuitPlaygroundExpress/main.py) file that would allow me to use the "A" and "B" buttons on the CPX to detect and transmit IR signals, respectively. Once uploaded to the CPX, you can press the "A" button and then the button on your keepsake's IR remote to start reading the transmitted codes. These will be printed to the serial terminal and can then be added to the `main.py` sketch in the `stored_codes` array.

Once the codes have been detected, point the IR transmitter towards the tree topper and press the "B" button. Each time it is pressed, the next code in the array will be tried and the neopixel of the array index will light up green. Once the storytelling activates, note the number of the green neopixel and delete all other `stored_codes` values. This will leave just the working one and you now have a clone remote!

All code and libraries can be found in the [`/CircuitPlaygroundExpress`](/CircuitPlaygroundExpress/) folder. You should just need to copy them to your CPX and go. This is not a tutorial for how to use the CPX, you can find that on [ADAFruit's website](https://learn.adafruit.com/adafruit-circuit-playground-express/overview).

## Home Assistant Integrations
I have a full smart home run by Home Assistant. This includes the lights on my Christmas tree. I have an automation that will turn the lights on and off at specific times of day as well as a voice command to activate it on-demand.

I thought it would be fun to take this a step further and allow me to trigger the storytelling from my phone or via a voice command. I don't think I'll put it on a schedule, but that is totally doable.

### ESPHome
My goal is to use ESPHome to send the IR signal I obtained by [cloning the signal](#cloning-the-signal) from the light saber IR remote. This will allow me to directly integrate with Home Assistant to achieve my goals.

Once I have this working, I'll update this repo and include the ESPHome config as well as any automations I've created.

## Additional Notes
While this is heavily dependent on my choices, you can expand it and change it as needed. The biggest thing you need is the IR signals. If you have a storyteller line and clone the IR signal, feel free to submit a PR to update the list.

### Known IR Signals

|Storyteller Line|IR Code|
|----------------|----|
|Star Wars: A New Hope| `[6066, 1459, 616, 1455, 641, 1456, 639, 473, 1644, 477, 1658, 462, 1674, 471, 1675, 1456, 589, 16876, 6070, 1455, 629, 1441, 634, 1463, 662, 450, 1666, 455, 1671, 449, 1687, 459, 1646, 1484, 581, 16779, 6043, 1483, 633, 1465, 631, 1440, 666, 446, 1670, 450, 1676, 471, 1665, 455, 1691, 1439, 606]` |

## Future Ideas
Hallmark has created an impressive technology with their Keepsake Storytellers. Each ornament is stand-alone and can work with any combination of other ornaments in the set. The tree topper is optional, but is the coordinator if it is. Without it, the protocol handles orchestration through the ornaments.

Hallmark created a proprietary protocol to handle the interactions, timings, etc. From my research, this runs in the 2.4GHz spectrum. Theoretically, you should be able to perform a similar method to the [IR Signal Cloning](#cloning-the-signal), but would need some sort of SDR or compatible radio to eavesdrop on the communication. If you can do this, all you need is the "trigger" packet that an ornament sends to start the show. It should be the same packet each time and probably the same code send by each ornament, but one would be sufficient.

If you have done this or know someone who has, let's talk. I'd love to create a trigger using this rather than an IR transmitter.