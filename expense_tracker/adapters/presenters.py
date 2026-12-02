import json
from dataclasses import asdict, is_dataclass
from datetime import date
from decimal import Decimal


def normalize(value):
    if is_dataclass(value):
        return normalize(asdict(value))

    if isinstance(value, dict):
        return {key: normalize(item) for key, item in value.items()}

    if isinstance(value, list):
        return [normalize(item) for item in value]

    if isinstance(value, Decimal):
        return str(value)

    if isinstance(value, date):
        return value.isoformat()

    return value


def format_text(value, indentation=0):
    space = " " * indentation

    if isinstance(value, dict):
        lines = []

        for key, item in value.items():
            label = key.replace("_", " ").capitalize()

            if isinstance(item, (dict, list)):
                lines.append(f"{space}{label}:")
                lines.append(format_text(item, indentation + 2))
            else:
                displayed = "No aplica" if item is None else item

                lines.append(f"{space}{label}: {displayed}")

        return "\n".join(lines)

    if isinstance(value, list):
        if not value:
            return f"{space}No existen registros."

        return f"\n{space}{'-' * 35}\n".join(
            format_text(item, indentation) for item in value
        )

    return f"{space}{value}"


class Presenter:
    def __init__(self, output_format: str):
        self.output_format = output_format

    def render(self, data) -> str:
        normalized = normalize(data)

        if self.output_format == "json":
            return json.dumps(
                normalized,
                ensure_ascii=False,
                indent=4,
            )

        return format_text(normalized)

    def render_error(self, message: str) -> str:
        if self.output_format == "json":
            return self.render({"error": message})

        return f"ERROR: {message}"
