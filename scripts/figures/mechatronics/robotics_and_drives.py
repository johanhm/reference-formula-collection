"""Robotics and servo drives: motor control, robot arm geometry, motion, sizing and encoders."""

from math import atan2, cos, pi, sin, sqrt

import numpy as np
from numpy.typing import NDArray

from drawing import WIDE, Axes, Figure, LineStyle, evenly_spaced, picture

# Link lengths of the two-link arm, in printed points
UPPER_LINK, LOWER_LINK = 40, 32


def arm_positions(shoulder: float, elbow: float) -> tuple[tuple[float, float], tuple[float, float]]:
    """Elbow and hand position for the two joint angles in radians."""
    elbow_position = (UPPER_LINK * cos(shoulder), UPPER_LINK * sin(shoulder))
    hand_position = (
        UPPER_LINK * cos(shoulder) + LOWER_LINK * cos(shoulder + elbow),
        UPPER_LINK * sin(shoulder) + LOWER_LINK * sin(shoulder + elbow),
    )
    return elbow_position, hand_position


@picture(size=WIDE)
def field_oriented_control_loops(figure: Figure) -> None:
    """Block diagram: a speed loop sets the torque current, and two current loops drive the motor."""
    speed_row, flux_row = 30, 66
    figure.text((8, speed_row + 3), "*n*_{ref}", size=8.5, anchor="start")
    figure.arrow((28, speed_row), (43, speed_row))
    figure.summing_junction((48, speed_row), {"left": "+", "bottom": "−"})
    figure.arrow((53, speed_row), (66, speed_row))
    figure.labeled_box((66, speed_row - 11), "speed PI", size=(44, 22))
    figure.arrow((110, speed_row), (135, speed_row))
    figure.text((122, speed_row - 5), "*i*_{q,ref}")
    figure.summing_junction((140, speed_row), {"left": "+", "bottom": "−"})
    figure.arrow((145, speed_row), (158, speed_row))
    figure.labeled_box((158, speed_row - 11), "current PI", size=(44, 22))
    figure.text((98, flux_row + 3), "*i*_{d,ref} = 0")
    figure.arrow((120, flux_row), (135, flux_row))
    figure.summing_junction((140, flux_row), {"left": "+", "bottom": "−"})
    figure.arrow((145, flux_row), (158, flux_row))
    figure.labeled_box((158, flux_row - 11), "current PI", size=(44, 22))
    # from the voltages in the rotor frame to the motor
    figure.arrow((202, speed_row), (228, speed_row))
    figure.text((214, speed_row - 5), "*v*_q")
    figure.arrow((202, flux_row), (228, flux_row))
    figure.text((214, flux_row - 5), "*v*_d")
    figure.labeled_box((228, 18), "inverse\nPark\n(rotate\nback)", size=(40, 60))
    figure.arrow((268, 48), (286, 48))
    figure.labeled_box((286, 34), "pulse-width\nmodulation", size=(48, 28))
    figure.arrow((334, 48), (352, 48))
    figure.labeled_box((352, 34), "three-phase\ninverter", size=(46, 28), fill="gray")
    for offset in (-7, 0, 7):
        figure.line((398, 48 + offset), (432, 48 + offset))
    figure.circle((450, 48), 19, fill="gray", thickness=1.1)
    figure.text((450, 45), "motor")
    figure.text((450, 55), "M 3~")
    figure.line((469, 48), (484, 48), thickness=1.6)
    figure.labeled_box((484, 37), "encoder", size=(34, 22), text_size=7.2)
    # feedback: two measured phase currents, the rotor angle and the speed
    figure.dot((410, 48), radius=1.4)
    figure.dot((420, 55), radius=1.4)
    figure.arrow_along([(410, 48), (410, 96), (334, 96)])
    figure.line((420, 55), (420, 96))
    figure.line((420, 96), (410, 96))
    figure.labeled_box((252, 84), "Clarke, Park: to d, q", size=(82, 22))
    figure.arrow_along([(252, 90), (124, 90), (124, 82), (140, 82), (140, 71)])
    figure.text((190, 87), "*i*_d")
    figure.arrow_along([(252, 101), (116, 101), (116, 50), (140, 50), (140, 35)])
    figure.text((190, 99), "*i*_q")
    figure.arrow_along(
        [(501, 59), (501, 109), (293, 109), (293, 106)], thickness=0.7, style="dashed"
    )
    figure.text((478, 105), "angle θ")
    figure.arrow_along([(501, 37), (501, 6), (48, 6), (48, 25)])
    figure.text((275, 9), "speed *n*", white_background=True)


@picture()
def frame_transformation(figure: Figure) -> None:
    """Frame B is shifted and turned against frame A, and one matrix converts between them."""

    def draw_frame(x: float, y: float, angle: float, name: str) -> None:
        x_tip = (x + 30 * cos(angle), y - 30 * sin(angle))
        y_tip = (x - 30 * sin(angle), y - 30 * cos(angle))
        figure.arrow((x, y), x_tip, thickness=1.2)
        figure.arrow((x, y), y_tip, thickness=1.2)
        figure.text((x + 36 * cos(angle), y - 36 * sin(angle) + 3), "*x*_" + name, size=8.5)
        figure.text((x - 36 * sin(angle), y - 36 * cos(angle) + 3), "*y*_" + name, size=8.5)
        figure.dot((x, y))

    draw_frame(30, 78, 0, "A")
    draw_frame(116, 62, 0.5, "B")
    figure.arrow((30, 78), (113, 62.6), thickness=0.8, style="dashed")
    figure.text((66, 62), "shift *p*")
    figure.arc((116, 62), 20, from_angle=-28, to_angle=0, thickness=0.7)
    figure.line((116, 62), (146, 62), thickness=0.5, style="dashed")
    figure.text((150, 58), "θ", size=8.5, anchor="start")
    figure.text((176, 26), "a point known in frame B\nis converted to frame A", anchor="start")
    figure.text((176, 58), "a chain of joints is a\nproduct of matrices", anchor="start")


@picture()
def two_link_arm_solutions(figure: Figure) -> None:
    """The same hand position is reached with the elbow bent one way or the other."""
    base_x, base_y = 34, 82
    hand_x, hand_y = 52, 30
    cos_elbow = (hand_x**2 + hand_y**2 - UPPER_LINK**2 - LOWER_LINK**2) / (
        2 * UPPER_LINK * LOWER_LINK
    )
    reach = UPPER_LINK + LOWER_LINK
    figure.arc((base_x, base_y), reach, from_angle=-1, to_angle=90, thickness=0.5, style="dashed")
    solutions: tuple[tuple[int, LineStyle], ...] = ((1, "solid"), (-1, "dashed"))
    for sign, style in solutions:
        elbow_angle = sign * np.arccos(cos_elbow)
        shoulder_angle = atan2(hand_y, hand_x) - atan2(
            LOWER_LINK * sin(elbow_angle), UPPER_LINK + LOWER_LINK * cos(elbow_angle)
        )
        elbow, hand = arm_positions(shoulder_angle, elbow_angle)
        assert abs(hand[0] - hand_x) + abs(hand[1] - hand_y) < 1e-9
        elbow_point = (base_x + elbow[0], base_y - elbow[1])
        figure.polyline(
            [(base_x, base_y), elbow_point, (base_x + hand[0], base_y - hand[1])],
            thickness=2.2 if style == "solid" else 1.2,
            style=style,
        )
        figure.circle(elbow_point, 3, fill="white")
        if sign == 1:  # mark the first joint angle on the solid arm only
            figure.arc(
                (base_x, base_y),
                16,
                from_angle=0,
                to_angle=shoulder_angle * 180 / pi,
                thickness=0.7,
            )
            figure.text((base_x + 21, base_y - 1), "θ_1", anchor="start")
            figure.line(
                elbow_point,
                (
                    base_x + elbow[0] + 18 * cos(shoulder_angle),
                    base_y - elbow[1] - 18 * sin(shoulder_angle),
                ),
                thickness=0.5,
                style="dashed",
            )
    figure.circle((base_x, base_y), 4, fill="gray")
    figure.dot((base_x + hand_x, base_y - hand_y), radius=3)
    figure.text((base_x + hand_x + 6, base_y - hand_y - 3), "(*x*, *y*)", size=8, anchor="start")
    figure.line((18, 86), (120, 86), thickness=0.8)
    figure.text((136, 22), "one target, two solutions:", anchor="start", bold=True)
    figure.text((136, 36), "solid and dashed elbow", anchor="start")
    figure.text(
        (136, 56),
        "dashed arc: limit of reach;\nthere the arm is stretched\nand loses one direction",
        anchor="start",
    )


@picture()
def arm_velocity_ellipses(figure: Figure) -> None:
    """The ellipse of possible hand speeds gets flat as the arm comes close to stretched."""
    base_x, base_y = 26, 76
    scale = 1.35
    figure.line((16, base_y), (150, base_y), thickness=0.6)
    for shoulder, elbow_angle in ((1.25, -1.75), (0.98, -1.2), (0.52, -0.35)):
        elbow, hand = arm_positions(shoulder, elbow_angle)
        elbow_point = (base_x + scale * elbow[0], base_y - scale * elbow[1])
        hand_point = (base_x + scale * hand[0], base_y - scale * hand[1])
        figure.polyline([(base_x, base_y), elbow_point, hand_point], thickness=1)
        figure.circle(elbow_point, 2, fill="white", thickness=0.8)
        jacobian = np.array(
            [
                [-hand[1], -LOWER_LINK * sin(shoulder + elbow_angle)],
                [hand[0], LOWER_LINK * cos(shoulder + elbow_angle)],
            ]
        )
        # axes and semi-axis lengths of the ellipse that unit joint speeds give
        directions, lengths, _ = np.linalg.svd(jacobian)
        shrink = 0.3
        speeds = (
            directions @ np.diag(lengths) @ np.array([cos(t), sin(t)])
            for t in evenly_spaced(0, 2 * pi, 80)
        )
        figure.polygon(
            [
                (
                    base_x + scale * hand[0] + shrink * v[0],
                    base_y - scale * hand[1] - shrink * v[1],
                )
                for v in speeds
            ]
        )
        figure.dot(hand_point, radius=1.6)
    figure.circle((base_x, base_y), 3.5, fill="gray")
    figure.text((160, 24), "ellipse: hand speeds for\nunit joint speeds", anchor="start")
    figure.text(
        (160, 52),
        "flat ellipse: near a singular\npose, one direction needs\nvery fast joints",
        anchor="start",
    )


@picture()
def trapezoid_and_smooth_motion(figure: Figure) -> None:
    """Speed and acceleration of a move with sharp corners and of the same move made smooth."""
    times = np.linspace(0, 4, 801)
    # speed up for 1 s, run, brake for 1 s
    sharp_acceleration = np.where(times < 1, 1, np.where(times > 3, -1, 0.0))
    sharp_speed = np.where(times < 1, times, np.where(times > 3, 4 - times, 1))

    def smooth_step(u: NDArray[np.float64]) -> NDArray[np.float64]:
        return 0.5 - 0.5 * np.cos(pi * np.clip(u, 0, 1))

    smooth_speed = np.where(
        times < 1, smooth_step(times), np.where(times > 3, smooth_step(4 - times), 1)
    )
    smooth_acceleration = np.gradient(smooth_speed, times)
    speed_axes = Axes(
        figure,
        corner=(40, 4),
        size=(116, 26),
        x_range=(0, 4),
        y_range=(0, 1.25),
        y_label="speed",
        x_ticks=(0, 1, 2, 3, 4),
        y_ticks={1: "*v*"},
    )
    speed_axes.polyline(list(zip(times, sharp_speed, strict=True)))
    speed_axes.polyline(list(zip(times, smooth_speed, strict=True)), thickness=1, style="dashed")
    acceleration_axes = Axes(
        figure,
        corner=(40, 41),
        size=(116, 30),
        x_range=(0, 4),
        y_range=(-1.9, 1.9),
        x_label="time [s]",
        y_label="accel.",
        x_ticks=(0, 1, 2, 3, 4),
        y_ticks={-1: "−*a*", 1: "*a*"},
    )
    acceleration_axes.polyline(list(zip(times, sharp_acceleration, strict=True)))
    acceleration_axes.polyline(
        list(zip(times, smooth_acceleration, strict=True)), thickness=1, style="dashed"
    )
    acceleration_axes.horizontal_line(0, thickness=0.4)
    figure.text((168, 18), "solid: trapezoid, sudden\nforce at the corners", anchor="start")
    figure.text(
        (168, 48),
        "dashed: smooth start and\nstop, needs 57% more\npeak acceleration",
        anchor="start",
    )


@picture()
def torque_over_duty_cycle(figure: Figure) -> None:
    """The peak torque limits the motor briefly, the rms torque over the cycle limits its heat."""
    # (start s, end s, torque N·m): accelerate, run, brake, pause
    cycle = ((0, 0.2, 6), (0.2, 0.7, 1.5), (0.7, 0.9, -3), (0.9, 1.2, 0))
    rms = sqrt(sum((end - start) * torque * torque for start, end, torque in cycle) / 1.2)
    axes = Axes(
        figure,
        x_range=(0, 1.2),
        y_range=(-4, 7),
        x_label="time in cycle [s]",
        y_label="torque [N·m]",
        x_ticks=(0, 0.2, 0.7, 0.9, 1.2),
        y_ticks=(-3, 0, 1.5, 6),
    )
    for start, end, torque in cycle:
        axes.fill_area([(start, torque), (end, torque)])
    outline = [point for start, end, torque in cycle for point in ((start, torque), (end, torque))]
    axes.polyline(outline, thickness=1.3)
    axes.horizontal_line(0, thickness=0.5)
    axes.horizontal_line(rms, style="dashed", thickness=0.9)
    axes.text((1.18, rms + 0.45), f"rms {rms:.1f} N·m: heating limit", anchor="end")
    axes.text((0.22, 5.9), "peak 6 N·m: magnetic and current limit", anchor="start")


@picture()
def quadrature_encoder_tracks(figure: Figure) -> None:
    """Two square waves a quarter period apart give four counts per line and the direction."""

    def square_wave(t: float, delay: float) -> int:
        return 1 if (t - delay) % 1 < 0.5 else 0

    for j, (track, delay) in enumerate((("A", 0), ("B", 0.25))):
        base = 28 + 26 * j
        figure.text((20, base - 4), track, size=9, anchor="end", bold=True)
        wave = [(28 + 34 * t, base - 14 * square_wave(t, delay)) for t in np.linspace(0, 3.99, 800)]
        figure.polyline(wave, thickness=1.2)
    for k in range(16):
        x = 28 + 34 * (k * 0.25)
        figure.line((x, 62), (x, 70), thickness=1)
    figure.text((20, 69), "count", anchor="end")
    figure.text((96, 84), "4 counts per line period", italic=True)
    figure.text((172, 22), "B lags A by 90°: forward", anchor="start")
    figure.text((172, 34), "B leads A by 90°: backward", anchor="start")
    figure.text((172, 58), "1000 lines: 4000 counts,\n0.09° per count", anchor="start", bold=True)
