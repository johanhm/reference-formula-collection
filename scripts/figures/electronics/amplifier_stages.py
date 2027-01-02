"""Basic transistor stages: common source, follower, current mirror and differential pair."""

from math import pi, sin

from drawing import Figure, evenly_spaced, picture
from drawing.circuits import Circuit
from drawing.waveforms import Waveform


@picture()
def common_source_amplifier(figure: Figure) -> None:
    """A small input sine comes out twenty times larger and inverted."""
    circuit = Circuit(figure)
    transistor = circuit.field_effect_transistor((84, 54))
    circuit.terminal((84, 5), "*V*_{DD}")
    circuit.wire((84, 7), (84, 11))
    circuit.part("resistor", (84, 11), (84, 36), "*R*_D")
    circuit.wire((84, 36), transistor.drain)
    circuit.wire(transistor.source, (84, 78))
    circuit.ground((84, 78))
    circuit.wire((84, 39), (106, 39))
    circuit.connect((84, 39))
    circuit.terminal((108, 39), "*v*_o", label_side="below")
    gate_y = transistor.gate[1]
    circuit.wire(transistor.gate, (46, gate_y))
    circuit.part("capacitor", (14, gate_y), (46, gate_y))
    circuit.terminal((12, gate_y), "*v*_i", label_side="below")
    circuit.part("resistor", (46, 24), (46, gate_y))
    circuit.part("resistor", (46, gate_y), (46, 86))
    circuit.connect((46, gate_y))
    circuit.wire((46, 24), (46, 11), (84, 11))
    circuit.connect((84, 11))
    circuit.ground((46, 86))
    times = evenly_spaced(0, 4 * pi, 160)
    input_wave = Waveform(
        figure, corner=(152, 8), size=(96, 22), x_range=(0, 4 * pi), y_range=(-1.1, 1.1)
    )
    input_wave.polyline([(time, 0.05 * sin(time)) for time in times])
    figure.text((148, 14), "*v*_i", anchor="end")
    figure.text((204, 14), "20 mV peak", size=7)
    output_wave = Waveform(
        figure, corner=(152, 38), size=(96, 44), x_range=(0, 4 * pi), y_range=(-1.15, 1.15)
    )
    output_wave.polyline([(time, -sin(time)) for time in times])
    figure.text((148, 63), "*v*_o", anchor="end")
    figure.text((204, 91), "0.4 V peak, inverted", size=7)
    assert abs(4e-3 * 5e3 - 20) < 1e-9


@picture()
def follower_mirror_and_differential_pair(figure: Figure) -> None:
    """Three building blocks: a source follower, a current mirror and a differential pair."""
    circuit = Circuit(figure)
    follower = circuit.field_effect_transistor((34, 32))
    circuit.wire(follower.drain, (34, 14))
    circuit.terminal((34, 12), "*V*_{DD}", label_side="above")
    circuit.terminal((10, follower.gate[1]), "in", label_side="below")
    circuit.wire(follower.gate, (12, follower.gate[1]))
    circuit.part("current-source", (34, 52), (34, 80))
    circuit.wire(follower.source, (34, 52))
    circuit.connect((34, 48))
    circuit.wire((34, 48), (54, 48))
    circuit.terminal((56, 48), "out", label_side="below")
    circuit.ground((34, 80))
    figure.text((60, 82), "follower", bold=True)
    reference = circuit.bipolar_transistor((104, 56), flip_left_right=True)
    copy = circuit.bipolar_transistor((144, 56))
    circuit.wire((reference.base[0], 56), (copy.base[0], 56))
    circuit.wire((104, 14), (104, 44))
    circuit.wire((144, 14), (144, 44))
    circuit.wire((104, 36), (124, 36), (124, 56))
    circuit.connect((104, 36), (124, 56))
    circuit.wire((104, 68), (104, 78), (144, 78), (144, 68))
    circuit.ground((124, 78))
    circuit.current((104, 18), (104, 30), "*I*_{ref}", label_offset=(-4, 3), label_anchor="end")
    circuit.current((144, 18), (144, 30), "*I*_{out}", label_offset=(-4, 3), label_anchor="end")
    figure.text((124, 91), "current mirror", bold=True)
    circuit.bipolar_transistor((194, 46))
    circuit.bipolar_transistor((232, 46), flip_left_right=True)
    circuit.part("resistor", (194, 8), (194, 32))
    circuit.part("resistor", (232, 8), (232, 32))
    circuit.wire((194, 32), (194, 34))
    circuit.wire((232, 32), (232, 34))
    circuit.wire((194, 8), (232, 8))
    figure.text((213, 18), "*R*_C")
    circuit.wire((194, 58), (194, 62), (232, 62), (232, 58))
    circuit.part("current-source", (213, 62), (213, 86))
    circuit.ground((213, 86))
    circuit.connect((213, 62))
    circuit.wire((194, 31), (202, 31))
    circuit.wire((232, 31), (224, 31))
    figure.circle((203, 31), 1.6, fill="white")
    figure.circle((223, 31), 1.6, fill="white")
    figure.text((213, 42), "*v*_{od}")
    figure.text((170, 43), "+")
    figure.text((256, 43), "−")
    figure.text((240, 80), "diff. pair", bold=True)
