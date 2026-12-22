"""Houseplant performance review, first draft after team review.
Gemini pushed surreal boardroom imagery; kept the concrete
appraisal form instead: watering, light, verdict, transfer request.
"""

import os

LINE = "Performance review: watering 'whenever guilt strikes' — needs improvement; light: one sunny week in March; overall: alive out of spite, requesting transfer to your mother."


def main() -> None:
    assert len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
