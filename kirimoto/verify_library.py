#!/usr/bin/env python3
"""Verify generated Kiri:Moto files and optionally compare upstream CSV data."""

from __future__ import annotations

import argparse
import base64
import csv
import json
import math
from collections import Counter
from pathlib import Path

from build_library import (
    ALLOWED_KIRI_TYPES,
    CATALOG_TIME_MS,
    KIRI_VERSION,
    OUT_DIR,
    SHAFT_DIAMETER_MM,
    build_tools,
)


REQUIRED_KIRI_FIELDS = {
    "id",
    "number",
    "name",
    "type",
    "metric",
    "shaft_diam",
    "shaft_len",
    "flute_diam",
    "flute_len",
    "taper_angle",
    "taper_tip",
}

SOURCE_FIELDS = {
    "index": "Tool Index (tool_index)",
    "name": "Description (tool_description)",
    "type": "Type (tool_type)",
    "diameter": "Diameter (tool_diameter)",
    "shaft_diameter": "Shaft Diameter (tool_shaftDiameter)",
    "flute_length": "Flute Length (tool_fluteLength)",
    "overall_length": "Overall Length (tool_overallLength)",
    "shoulder_diameter": "Shoulder Diameter (tool_shoulderDiameter)",
    "shoulder_length": "Shoulder Length (tool_shoulderLength)",
    "taper_angle": "Taper Angle (tool_taperAngle)",
    "tip_angle": "Tip Angle (tool_tipAngle)",
    "tip_diameter": "Tip Diameter (tool_tipDiameter)",
    "flutes": "Number of Flutes (tool_numberOfFlutes)",
    "product_url": "Product Link (tool_productLink)",
}

FAMILIES = {
    "Makera Ball Endmills.csv": ("Ball", 10, 10, "ballmill"),
    "Makera Corn Bits.csv": ("Corn", 20, 20, "endmill"),
    "Makera Drill Bits.csv": ("Drill", 30, 30, "drill"),
    "Makera Engraving Bits.csv": ("V-Bit", 10, 10, "tapermill"),
    "Makera O Flute Bits.csv": ("O-Flute", 12, 13, "endmill"),
    "Makera Other Tools.csv": ("Chamfer", 1, 1, "tapermill"),
    "Makera Thread Mills.csv": ("Thread", 6, 6, "endmill"),
}


def load_payloads() -> dict[str, object]:
    km_path = OUT_DIR / "makera-carvera-3.175mm.km"
    json_path = OUT_DIR / "makera-carvera-3.175mm.json"
    encoded = km_path.read_text(encoding="ascii")
    km_payload = json.loads(base64.b64decode(encoded, validate=True).decode("utf-8"))
    json_payload = json.loads(json_path.read_text(encoding="utf-8"))
    if km_payload != json_payload:
        raise AssertionError(".km payload differs from the JSON control copy")
    return km_payload


def verify_payload() -> None:
    payload = load_payloads()
    expected = {
        "version": KIRI_VERSION,
        "tools": build_tools(),
        "time": CATALOG_TIME_MS,
    }
    if payload != expected:
        raise AssertionError("generated payload differs from build_library.py")

    tools = payload["tools"]
    if len(tools) != 91:
        raise AssertionError(f"expected 91 tools, got {len(tools)}")
    if Counter(tool["type"] for tool in tools) != {
        "ballmill": 10,
        "drill": 30,
        "endmill": 39,
        "tapermill": 12,
    }:
        raise AssertionError("unexpected Kiri:Moto type totals")
    if any(set(tool) != REQUIRED_KIRI_FIELDS for tool in tools):
        raise AssertionError("unexpected or missing Kiri:Moto tool fields")
    if any(tool["type"] not in ALLOWED_KIRI_TYPES for tool in tools):
        raise AssertionError("unsupported Kiri:Moto tool type")
    if any(tool["metric"] is not True for tool in tools):
        raise AssertionError("all tools must use metric units")
    if any(tool["shaft_diam"] != SHAFT_DIAMETER_MM for tool in tools):
        raise AssertionError("all shaft diameters must be 3.175 mm")
    if sorted(tool["number"] for tool in tools) != list(range(101, 192)):
        raise AssertionError("tool numbers must be unique and cover 101-191")
    for field in ("id", "number", "name"):
        if len({tool[field] for tool in tools}) != 91:
            raise AssertionError(f"tool {field} values are not unique")

    for tool in tools:
        if tool["type"] == "tapermill":
            radius_delta = (tool["flute_diam"] - tool["taper_tip"]) / 2
            angle = math.degrees(math.atan2(radius_delta, tool["flute_len"]))
            if not math.isclose(angle, tool["taper_angle"], abs_tol=1e-5):
                raise AssertionError(f"inconsistent taper geometry: {tool['name']}")

    official_checks = {
        "Carvera/Makera 01 Ball Metal | D1.5 x L4.5 mm | 2F": (
            "ballmill", 1.5, 4.5, 38
        ),
        "Carvera/Makera 41 O-Flute General | D2.5 x L15 mm | 1F": (
            "endmill", 2.5, 15, 38
        ),
        "Carvera/Makera 51 UV Mask APPROX | A30 T0.3 mm | OAL50 mm": (
            "tapermill", 3.175, None, 50
        ),
    }
    by_name = {tool["name"]: tool for tool in tools}
    for name, (tool_type, diameter, length, overall) in official_checks.items():
        tool = by_name.get(name)
        if not tool:
            raise AssertionError(f"missing official catalog tool: {name}")
        if tool["type"] != tool_type or tool["flute_diam"] != diameter:
            raise AssertionError(f"wrong official catalog geometry: {name}")
        if length is not None and tool["flute_len"] != length:
            raise AssertionError(f"wrong official catalog length: {name}")
        if not math.isclose(
            tool["shaft_len"] + tool["flute_len"], overall, abs_tol=1e-6
        ):
            raise AssertionError(f"wrong official catalog overall length: {name}")


def optional_float(row: dict[str, str], key: str) -> float | None:
    value = row[SOURCE_FIELDS[key]]
    return float(value) if value else None


def load_source_tools(source_dir: Path) -> dict[str, list[dict[str, object]]]:
    result: dict[str, list[dict[str, object]]] = {}
    identity_fields = tuple(SOURCE_FIELDS.values())
    for filename in FAMILIES:
        path = source_dir / filename
        unique: dict[tuple[str, ...], dict[str, str]] = {}
        with path.open(newline="", encoding="utf-8-sig") as stream:
            for row in csv.DictReader(stream):
                shaft = optional_float(row, "shaft_diameter")
                if shaft is None or not math.isclose(
                    shaft, SHAFT_DIAMETER_MM, abs_tol=1e-9
                ):
                    continue
                unique[tuple(row[field] for field in identity_fields)] = row
        result[filename] = [
            {
                "index": int(row[SOURCE_FIELDS["index"]]),
                "name": row[SOURCE_FIELDS["name"]],
                "type": row[SOURCE_FIELDS["type"]],
                "diameter": optional_float(row, "diameter"),
                "shaft_diameter": optional_float(row, "shaft_diameter"),
                "flute_length": optional_float(row, "flute_length"),
                "overall_length": optional_float(row, "overall_length"),
                "shoulder_diameter": optional_float(row, "shoulder_diameter"),
                "shoulder_length": optional_float(row, "shoulder_length"),
                "taper_angle": optional_float(row, "taper_angle"),
                "tip_angle": optional_float(row, "tip_angle"),
                "tip_diameter": optional_float(row, "tip_diameter"),
                "flutes": int(row[SOURCE_FIELDS["flutes"]]),
                "product_url": row[SOURCE_FIELDS["product_url"]],
            }
            for row in unique.values()
        ]
    return result


def verify_source(source_dir: Path) -> None:
    source = load_source_tools(source_dir)
    generated = build_tools()

    for filename, (
        name_token,
        expected_source_count,
        expected_generated_count,
        kiri_type,
    ) in FAMILIES.items():
        source_tools = source[filename]
        kiri_tools = [tool for tool in generated if f" {name_token}" in tool["name"]]
        if len(source_tools) != expected_source_count:
            raise AssertionError(
                f"{filename}: expected {expected_source_count} source tools, "
                f"got {len(source_tools)}"
            )
        if len(kiri_tools) != expected_generated_count:
            raise AssertionError(
                f"{filename}: expected {expected_generated_count} generated tools, "
                f"got {len(kiri_tools)}"
            )
        if any(tool["type"] != kiri_type for tool in kiri_tools):
            raise AssertionError(f"{filename}: unexpected Kiri:Moto type")
        if any(tool["shaft_diam"] != SHAFT_DIAMETER_MM for tool in kiri_tools):
            raise AssertionError(f"{filename}: unexpected shaft diameter")
        if any(not tool["product_url"].startswith("https://www.makera.com/") for tool in source_tools):
            raise AssertionError(f"{filename}: source tool without Makera product URL")

        source_geometry = Counter(
            (
                tool["diameter"],
                tool["flute_length"],
                tool["overall_length"],
            )
            for tool in source_tools
        )
        if name_token not in {"V-Bit", "Chamfer"}:
            # Makera's current official catalog overrides the older community
            # Fusion geometry in these known cases.
            if filename == "Makera Ball Endmills.csv":
                source_geometry[(1.5, 4.0, 38.0)] -= 1
                source_geometry[(1.5, 4.5, 38.0)] += 1
            elif filename == "Makera O Flute Bits.csv":
                source_geometry[(2.5, 15.0, 38.0)] += 1
            elif filename == "Makera Thread Mills.csv":
                source_geometry = Counter({
                    (0.7, 3.0, 38.0): 1,
                    (1.5, 6.0, 38.0): 1,
                    (1.95, 7.5, 38.0): 1,
                    (2.4, 9.0, 38.0): 1,
                    (3.15, 12.0, 38.0): 1,
                    (4.0, 15.0, 38.0): 1,
                })
            kiri_geometry = Counter(
                (
                    tool["flute_diam"],
                    tool["flute_len"],
                    tool["shaft_len"] + tool["flute_len"],
                )
                for tool in kiri_tools
            )
            if source_geometry != kiri_geometry:
                raise AssertionError(f"{filename}: source/Kiri geometry mismatch")

    taper_source = source["Makera Engraving Bits.csv"] + source["Makera Other Tools.csv"]
    taper_generated = [
        tool for tool in generated
        if tool["type"] == "tapermill" and "UV Mask" not in tool["name"]
    ]
    expected_tapers = Counter(
        (
            tool["diameter"],
            tool["tip_diameter"],
            tool["taper_angle"],
            tool["overall_length"],
        )
        for tool in taper_source
    )
    actual_tapers = Counter()
    for tool in taper_generated:
        half_angle = math.degrees(
            math.atan2(
                (tool["flute_diam"] - tool["taper_tip"]) / 2,
                tool["flute_len"],
            )
        )
        actual_tapers[
            (
                tool["flute_diam"],
                tool["taper_tip"],
                round(half_angle, 4),
                tool["shaft_len"] + tool["flute_len"],
            )
        ] += 1
    normalized_expected = Counter(
        (diameter, tip, round(angle, 4), overall)
        for (diameter, tip, angle, overall), count in expected_tapers.items()
        for _ in range(count)
    )
    if normalized_expected != actual_tapers:
        raise AssertionError("taper source/Kiri geometry mismatch")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--source-dir",
        type=Path,
        help="path to the upstream 'Tool Files/csv' directory",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    verify_payload()
    print("generated payload: OK (91 tools)")
    if args.source_dir:
        verify_source(args.source_dir)
        print("community CSV comparison: OK (89 source tools + 2 official additions)")


if __name__ == "__main__":
    main()
