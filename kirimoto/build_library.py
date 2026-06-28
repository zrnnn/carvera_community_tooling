#!/usr/bin/env python3
"""Build the Makera/Carvera 1/8-inch-shank Kiri:Moto tool library."""

from __future__ import annotations

import base64
import json
import math
from pathlib import Path


OUT_DIR = Path(__file__).resolve().parent
KIRI_VERSION = "4.7.0"
CATALOG_TIME_MS = 1_782_604_800_000
SHAFT_DIAMETER_MM = 3.175
ALLOWED_KIRI_TYPES = {"ballmill", "drill", "endmill", "tapermill", "taperball"}


def fmt(value: float) -> str:
    return f"{value:g}"


def tool_name(
    family: str,
    diameter: float,
    flute_length: float,
    *,
    detail: str = "",
    flutes: int | None = None,
) -> str:
    suffix = f" | {detail}" if detail else ""
    flute_suffix = f" | {flutes}F" if flutes else ""
    return (
        f"Carvera/Makera {family} | D{fmt(diameter)} x L{fmt(flute_length)} mm"
        f"{suffix}{flute_suffix}"
    )


def taper_tool_name(
    family: str,
    included_angle: float,
    tip_diameter: float,
    *,
    flutes: int | None = None,
) -> str:
    flute_suffix = f" | {flutes}F" if flutes else ""
    return (
        f"Carvera/Makera {family}"
        f" | A{fmt(included_angle)} T{fmt(tip_diameter)} mm"
        f"{flute_suffix}"
    )


def make_tool(
    *,
    tool_id: int,
    number: int,
    name: str,
    tool_type: str,
    diameter: float,
    flute_length: float,
    overall_length: float = 38,
    taper_tip: float = 0,
    taper_angle: float = 0,
) -> dict[str, object]:
    if tool_type not in ALLOWED_KIRI_TYPES:
        raise ValueError(f"unsupported Kiri:Moto type {tool_type!r} for {name}")
    if diameter <= 0 or taper_tip < 0 or taper_tip > diameter:
        raise ValueError(f"invalid diameters for {name}")
    if flute_length <= 0 or overall_length <= flute_length:
        raise ValueError(f"invalid lengths for {name}")
    if tool_type == "tapermill" and (taper_tip >= diameter or taper_angle <= 0):
        raise ValueError(f"invalid taper geometry for {name}")
    return {
        "id": tool_id,
        "number": number,
        "name": name,
        "type": tool_type,
        "metric": True,
        "shaft_diam": SHAFT_DIAMETER_MM,
        "shaft_len": round(overall_length - flute_length, 6),
        "flute_diam": diameter,
        "flute_len": round(flute_length, 6),
        "taper_angle": taper_angle,
        "taper_tip": taper_tip,
    }


def taper_length(max_diameter: float, tip_diameter: float, half_angle: float) -> float:
    """Return the cone length expected by Kiri:Moto's taper model."""
    return (max_diameter - tip_diameter) / 2 / math.tan(math.radians(half_angle))


def build_tools() -> list[dict[str, object]]:
    specs: list[dict[str, object]] = []

    def add(**spec: object) -> None:
        specs.append(spec)

    ball_metal = [(1, 3), (1.5, 4.5), (2, 6), (2.5, 7.5), (3.175, 10)]
    ball_general = [(1, 4), (1.5, 8), (2, 12), (2.5, 15), (3.175, 22)]
    for index, (diameter, length) in enumerate(ball_metal, 1):
        add(
            tool_id=3_175_100 + index,
            name=tool_name("01 Ball Metal", diameter, length, flutes=2),
            tool_type="ballmill",
            diameter=diameter,
            flute_length=length,
        )
    for index, (diameter, length) in enumerate(ball_general, 1):
        add(
            tool_id=3_175_110 + index,
            name=tool_name("02 Ball General", diameter, length, flutes=2),
            tool_type="ballmill",
            diameter=diameter,
            flute_length=length,
        )

    corn = [
        (0.6, 3), (0.7, 4), (0.8, 5.5), (0.9, 6), (1, 7),
        (1.1, 7), (1.2, 7), (1.3, 7.5), (1.4, 7.5), (1.5, 8.5),
        (1.6, 8.5), (1.7, 9.5), (1.8, 9.5), (1.9, 9.5), (2, 10.5),
        (2.1, 10.5), (2.4, 10.5), (2.5, 10.5), (3, 12), (3.175, 12),
    ]
    for index, (diameter, length) in enumerate(corn, 1):
        add(
            tool_id=3_175_200 + index,
            name=tool_name("10 Corn TiN", diameter, length),
            tool_type="endmill",
            diameter=diameter,
            flute_length=length,
        )

    drills = [
        (0.2, 3.5), (0.3, 5.5), (0.4, 7), (0.5, 8.5), (0.6, 9.5),
        (0.7, 10), (0.8, 10), (0.9, 10), (1, 10), (1.1, 10),
        (1.2, 10), (1.3, 12), (1.4, 12), (1.5, 12), (1.6, 12),
        (1.7, 12), (1.8, 12), (1.9, 12), (2, 12), (2.1, 12),
        (2.2, 12), (2.3, 12), (2.4, 12), (2.5, 12), (2.6, 12),
        (2.7, 12), (2.8, 12), (2.9, 12), (3, 12), (3.175, 12),
    ]
    for index, (diameter, length) in enumerate(drills, 1):
        add(
            tool_id=3_175_300 + index,
            name=tool_name("20 Drill TiN", diameter, length),
            tool_type="drill",
            diameter=diameter,
            flute_length=length,
        )

    engraving = [
        ("30 V-Bit Metal", 60, 0.1),
        ("30 V-Bit Metal", 30, 0.2),
        ("30 V-Bit Metal", 30, 0.3),
        ("30 V-Bit Metal", 30, 0.4),
        ("30 V-Bit Metal", 30, 0.5),
        ("31 V-Bit General", 30, 0.1),
        ("31 V-Bit General", 30, 0.2),
        ("31 V-Bit General", 30, 0.3),
        ("31 V-Bit General", 30, 0.4),
        ("31 V-Bit General", 30, 0.5),
    ]
    for index, (family, included_angle, tip) in enumerate(engraving, 1):
        half_angle = included_angle / 2
        modeled_length = taper_length(SHAFT_DIAMETER_MM, tip, half_angle)
        add(
            tool_id=3_175_400 + index,
            name=taper_tool_name(
                family,
                included_angle,
                tip,
                flutes=1,
            ),
            tool_type="tapermill",
            diameter=SHAFT_DIAMETER_MM,
            flute_length=modeled_length,
            taper_tip=tip,
            taper_angle=half_angle,
        )

    o_flute = [
        ("40 O-Flute Metal", 3.175, 12, 38),
        ("41 O-Flute General", 3.175, 17, 38),
        ("41 O-Flute General", 3.175, 25, 42),
        ("41 O-Flute General", 3.175, 32, 45),
        ("41 O-Flute General", 3.175, 42, 60),
        ("40 O-Flute Metal", 2.5, 12, 38),
        ("40 O-Flute Metal", 2, 8, 38),
        ("41 O-Flute General", 2, 12, 38),
        ("40 O-Flute Metal", 1.5, 6, 38),
        ("41 O-Flute General", 1.5, 8, 38),
        ("40 O-Flute Metal", 1, 3, 38),
        ("41 O-Flute General", 1, 3, 38),
    ]
    for index, (family, diameter, length, overall) in enumerate(o_flute, 1):
        add(
            tool_id=3_175_500 + index,
            name=tool_name(family, diameter, length, flutes=1),
            tool_type="endmill",
            diameter=diameter,
            flute_length=length,
            overall_length=overall,
        )

    chamfer_angle = 90
    chamfer_tip = 0.1
    add(
        tool_id=3_175_601,
        name="Carvera/Makera 50 Chamfer | A90 T0.1 mm",
        tool_type="tapermill",
        diameter=SHAFT_DIAMETER_MM,
        flute_length=taper_length(
            SHAFT_DIAMETER_MM, chamfer_tip, chamfer_angle / 2
        ),
        taper_tip=chamfer_tip,
        taper_angle=chamfer_angle / 2,
    )

    thread_mills = [
        ("M1", 0.7, 3), ("M2", 1.5, 6), ("M2.5", 1.95, 7.5),
        ("M3", 2.4, 9), ("M4", 3.15, 12), ("M5", 4, 15),
    ]
    for index, (thread, diameter, thread_length) in enumerate(thread_mills, 1):
        add(
            tool_id=3_175_700 + index,
            name=tool_name(
                "60 Thread APPROX",
                diameter,
                thread_length,
                detail=f"{thread} A60",
            ),
            tool_type="endmill",
            diameter=diameter,
            flute_length=thread_length,
        )

    # Current official Makera catalog additions not present in the community
    # Fusion libraries used by the website.
    add(
        tool_id=3_175_513,
        name=tool_name("41 O-Flute General", 2.5, 15, flutes=1),
        tool_type="endmill",
        diameter=2.5,
        flute_length=15,
    )

    uv_angle = 30
    uv_tip = 0.3
    add(
        tool_id=3_175_801,
        name=(
            "Carvera/Makera 51 UV Mask APPROX"
            " | A30 T0.3 mm | OAL50 mm"
        ),
        tool_type="tapermill",
        diameter=SHAFT_DIAMETER_MM,
        flute_length=taper_length(
            SHAFT_DIAMETER_MM, uv_tip, uv_angle / 2
        ),
        overall_length=50,
        taper_tip=uv_tip,
        taper_angle=uv_angle / 2,
    )

    tools = [
        make_tool(number=100 + index, **spec)
        for index, spec in enumerate(specs, 1)
    ]
    if len(tools) != 91:
        raise AssertionError(f"expected 91 tools, got {len(tools)}")
    if len({tool["id"] for tool in tools}) != len(tools):
        raise AssertionError("tool IDs are not unique")
    if len({tool["number"] for tool in tools}) != len(tools):
        raise AssertionError("tool numbers are not unique")
    if len({tool["name"] for tool in tools}) != len(tools):
        raise AssertionError("tool names are not unique")
    if any(tool["shaft_diam"] != SHAFT_DIAMETER_MM for tool in tools):
        raise AssertionError("unexpected shaft diameter")
    if any(tool["metric"] is not True for tool in tools):
        raise AssertionError("all tools must use metric units")
    return sorted(tools, key=lambda tool: str(tool["name"]))


def main() -> None:
    record = {
        "version": KIRI_VERSION,
        "tools": build_tools(),
        "time": CATALOG_TIME_MS,
    }
    compact = json.dumps(record, ensure_ascii=False, separators=(",", ":"))
    readable = json.dumps(record, ensure_ascii=False, indent=2) + "\n"

    (OUT_DIR / "makera-carvera-3.175mm.json").write_text(
        readable, encoding="utf-8"
    )
    (OUT_DIR / "makera-carvera-3.175mm.km").write_text(
        base64.b64encode(compact.encode("utf-8")).decode("ascii"),
        encoding="ascii",
    )
    print(f"wrote {len(record['tools'])} tools")


if __name__ == "__main__":
    main()
