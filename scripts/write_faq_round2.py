#!/usr/bin/env python3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from write_faq_questions_sherbrooke import ROOT, render
from faq_questions_round2 import PAGES


def main() -> None:
    for page in PAGES:
        path = ROOT / page["slug"]
        path.write_text(render(page), encoding="utf-8")
        print("wrote", path.name)


if __name__ == "__main__":
    main()
