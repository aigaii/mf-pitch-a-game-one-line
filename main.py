import os

GAME_PITCH_LINE = (
    "BAD SKETCH: A co-op mystery where your partner's 15-second police "
    "drawing of the suspect literally spawns in the alley as the next boss."
)


def emit_game_pitch() -> None:
    assert 1 <= len(GAME_PITCH_LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(GAME_PITCH_LINE)


if __name__ == "__main__":
    emit_game_pitch()
