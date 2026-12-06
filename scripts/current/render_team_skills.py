#!/usr/bin/env python3
"""Render the canonical catalog as a standalone PNG; no services or data access."""
from pathlib import Path
import re
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parents[2]
CATALOG = ROOT / "docs/skills.md"
OUTPUT = ROOT / "docs/diagrams/team-skills.png"


def entries(section):
    return re.findall(
        r"^\| \[([^\]]+)\]\(\.\./\.agents/skills/[^/]+/SKILL\.md\) \| ([^|]+)\|",
        section, re.M,
    )


def card_positions(count: int, columns: int = 4) -> list[tuple[float, float]]:
    """Lower-left corners of advisory cards in row order, later rows lower."""
    return [(4 + (i % columns) * 23.5, 58 - (i // columns) * 15) for i in range(count)]


def main():
    content = CATALOG.read_text()
    sections = re.split(r"^## ", content, flags=re.M)
    sections = {part.split("\n", 1)[0]: part for part in sections[1:]}
    roles = entries(sections["Available advisory skills"])
    platform = entries(sections["Available project skills"])
    research = entries(sections["Available research workflows"])
    directors = [role for role in roles if role[0] == "/ask-director"]
    specialists = [role for role in roles if role not in directors]
    if len(directors) != 1:
        raise ValueError("Review the diagram layout for the changed team hierarchy.")

    columns = 4
    cards = card_positions(len(specialists), columns)
    # Everything below the cards moves down with the last row.
    base = min(y for _, y in cards)
    drop = base - 43
    bottom = min(0, drop)
    fig, ax = plt.subplots(figsize=(18, 14 * (100 - bottom) / 100), dpi=160)
    fig.patch.set_facecolor("#f4f6f8")
    ax.set(xlim=(0, 100), ylim=(bottom, 100))
    ax.axis("off")
    navy, muted = "#142d43", "#516476"

    def text(x, y, value, size=11, color=navy, **kwargs):
        ax.text(x, y, value, fontsize=size, color=color, va="top", **kwargs)

    def box(x, y, width, height, fill="white", edge="#d4dfe7"):
        ax.add_patch(FancyBboxPatch(
            (x, y), width, height, boxstyle="round,pad=0.5,rounding_size=1",
            facecolor=fill, edgecolor=edge, linewidth=1,
        ))

    text(4, 98, "QUANT RESEARCH LAB", size=24, weight="bold")
    text(4, 93.5, f"{len(roles)} advisory roles  /  {len(platform) + len(research)} shared workflow skills", size=14)
    text(96, 97, "Team structure + skill map", size=12, ha="right", color=muted)
    box(28, 84, 44, 6, fill="#142d43", edge="#142d43")
    text(50, 88.3, "YOU  ·  objectives, constraints and authorization", size=12, color="white", ha="center")
    ax.annotate("", xy=(50, 81.7), xytext=(50, 83.5), arrowprops=dict(arrowstyle="->", color=muted))
    box(28, 75, 44, 6, fill="#dcebf4", edge="#a8c6da")
    text(50, 79.5, directors[0][0], size=13, weight="bold", ha="center")
    text(50, 77.1, "Priorities, evidence and coordination", size=10, ha="center")

    card_width = 21
    # A trunk in the left gutter feeds a branch above every row.
    for row_y in sorted({y for _, y in cards}, reverse=True):
        row = [x for x, y in cards if y == row_y]
        branch = row_y + 13.2
        ax.plot([2, row[-1] + card_width / 2], [branch, branch], color="#94abbc", lw=1)
        for x in row:
            center = x + card_width / 2
            ax.annotate("", xy=(center, row_y + 12.4), xytext=(center, branch), arrowprops=dict(arrowstyle="->", color="#94abbc", lw=1))
    ax.plot([50, 50], [74.5, 71.2], color="#94abbc", lw=1)
    ax.plot([2, 2], [base + 13.2, 71.2], color="#94abbc", lw=1)
    for (name, question), (x, y) in zip(specialists, cards):
        box(x, y, card_width, 12)
        text(x + 1.6, y + 10.7, name, size=13, weight="bold")
        text(x + 1.6, y + 7.3, textwrap.fill(question.strip(), width=28), size=10, linespacing=1.35, color=muted)
    text(4, 40.8 + drop, "Roles collaborate and cross-review; workflows below are shared, not exclusive assignments.", size=11, color=muted)

    box(4, 8 + drop, 37, 28)
    box(44, 8 + drop, 52, 28)
    text(6, 34.2 + drop, "PROJECT WORKFLOWS", size=13, weight="bold")
    text(46, 34.2 + drop, "BOUNDED RESEARCH WORKFLOWS", size=13, weight="bold")
    platform_spacing = min(4.1, 18.5 / max(1, len(platform) - 1))
    for i, (name, _) in enumerate(platform):
        text(6, 29.7 + drop - i * platform_spacing, name, size=11.5, family="monospace")
    research_spacing = min(2.05, 18.5 / max(1, len(research) - 1))
    for i, (name, _) in enumerate(research):
        text(46, 29.7 + drop - i * research_spacing, name, size=10.8, family="monospace")
    text(4, 5.7 + drop, "Instruction availability is separate from tested runtime or broker readiness. Roles are invoked on demand.", size=11, weight="bold")
    text(4, 3 + drop, "Source: docs/skills.md  ·  Role contracts: docs/advisory-team.md  ·  SOP owners: docs/README.md", size=10, color=muted)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUTPUT, facecolor=fig.get_facecolor(), bbox_inches="tight", pad_inches=.3)
    plt.close(fig)
    print(OUTPUT)


if __name__ == "__main__":
    main()
