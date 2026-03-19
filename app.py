from events.input import BUTTON_TYPES, Buttons
from system.eventbus import eventbus
from system.patterndisplay.events import PatternDisable
from tildagonos import tildagonos

import app

from .common.led_manager import LEDManager
from .common.rgb_from_hue import rgb_from_hue
from .lib.background import Background
from .lib.beam import Beam
from .lib.conf import conf
from .lib.dot import Dot
from .lib.gamma import gamma_corrections


class Radar(app.App):
    """Radar."""

    def __init__(self):
        """Construct."""
        eventbus.emit(PatternDisable())
        self.button_states = Buttons(self)
        self.rotation = 0
        self.hue = 1 / 3

        self.angle = 0
        self.led_man = LEDManager()

        self.direction = conf["rotation"]["direction"]
        self.rotation_rate = conf["rotation"]["rate"]

        self.has_dot = False
        self.draw_dot = False

    def update(self, _):
        """Update."""
        if self.direction.startswith("anti"):
            self.angle = (self.angle + self.rotation_rate) % 360
        else:
            self.angle = (self.angle - self.rotation_rate) % 360

        self.rgb = rgb_from_hue(self.hue)
        self.hue += conf["hue-increment"]

        self.light_leds()
        self.scan_buttons()

        if not self.has_dot:
            self.dot = Dot(
                self.rotation_rate,
                conf["scanner"]["length"],
                conf["scanner"]["width"],
                conf["dot-fade-rate"],
            )
            self.has_dot = True

        if self.has_dot:
            if self.dot.angle == abs(self.angle):
                # self.draw_dot = True
                self.dot.drawable = True
            self.dot.colour = rgb_from_hue(self.hue + 0.5)
            self.dot.fade()
            if self.dot.expired:
                self.has_dot = False

    def draw(self, ctx):
        """Draw."""
        self.overlays = []
        self.overlays.append(
            Background(colour=(0, 0, 0), opacity=conf["background-opacity"])
        )

        self.overlays.append(
            Beam(
                colour=self.rgb,
                opacity=1.0,
                rotation=-self.angle,
                width=conf["scanner"]["width"],
                length=conf["scanner"]["length"],
            )
        )

        self.overlays.append(self.dot)
        self.draw_overlays(ctx)

    def scan_buttons(self):
        """Buttons."""
        if self.button_states.get(BUTTON_TYPES["CANCEL"]):
            self.button_states.clear()
            self.minimise()

        if self.button_states.get(BUTTON_TYPES["CONFIRM"]):
            self.button_states.clear()
            if self.direction == "clockwise":
                self.direction = "anticlockwise"
            else:
                self.direction = "clockwise"

        if self.button_states.get(BUTTON_TYPES["UP"]):
            self.button_states.clear()
            if self.rotation_rate < 360:
                self.rotation_rate += 1

        if self.button_states.get(BUTTON_TYPES["DOWN"]):
            self.button_states.clear()
            if self.rotation_rate > 1:
                self.rotation_rate -= 1

    def light_leds(self):
        """Lights."""
        for i in range(18):
            tildagonos.leds[i + 1] = (0, 0, 0)

        order = self.led_man.ordered_set(
            conf["led"]["surface"],
            self.angle % 360,
            self.direction,
            "linear",
            conf["led"]["brightness"],
        )

        for index, intensity in order:
            tildagonos.leds[index] = [
                gamma_corrections[int(i * 255 * intensity)] for i in self.rgb
            ]

        tildagonos.leds.write()


__app_export__ = Radar
