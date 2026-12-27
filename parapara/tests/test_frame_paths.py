from pathlib import Path
from unittest.mock import patch

import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

from parapara.generator import play_anim, save_as_gif


def test_save_gif_from_paths_and_arrays(tmp_path: Path) -> None:
    """Path, string and array frames should keep their order and colors."""
    red = tmp_path / "red frame.png"
    blue = tmp_path / "blue.png"
    Image.new("RGB", (40, 40), "red").save(red)
    Image.new("RGB", (40, 40), "blue").save(blue)
    green = np.full((40, 40, 3), [0, 255, 0], dtype=np.uint8)

    with patch.object(plt, "imread", wraps=plt.imread) as read:
        save_as_gif([red, green, str(blue)], "colors", save_dir=str(tmp_path))
    assert read.call_count == 2

    with Image.open(tmp_path / "colors.gif") as gif:
        assert gif.n_frames == 3
        for i, color in enumerate(((255, 0, 0), (0, 255, 0), (0, 0, 255))):
            gif.seek(i)
            assert gif.convert("RGB").getpixel((20, 20)) == color


def test_play_anim_from_paths(tmp_path: Path) -> None:
    """A list of image paths should also work for notebook playback."""
    frames = [tmp_path / "first.png", tmp_path / "second.png"]
    for path, color in zip(frames, ("red", "blue")):
        Image.new("RGB", (40, 40), color).save(path)

    assert "data:image/png;base64" in play_anim(frames).data
