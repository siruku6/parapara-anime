# parapara-anime

[![Lint and Pytest](https://github.com/siruku6/parapara-anime/actions/workflows/lint_and_test.yml/badge.svg)](https://github.com/siruku6/parapara-anime/actions/workflows/lint_and_test.yml)

This is a helper for creating a movie of a series of images... Like this!

<!-- The sample image for a behavior of this tool -->
<img src="docs/images/240630_parapara_anime_demo.gif" width="50%" alt="This image show how this tool works!">

## Install

- You can install this package by:
    ```bash
    $ pip install parapara-anime
    ```


## Dependency

- `Xvfb`  
The package `xvfb` is required to use this tool. So please install it like this.
    ```bash
    # Ubuntu
    $ apt -y install --no-install-recommends xvfb
    ```
    Otherwise, you will see the following error...
    ```python
    >>> import parapara
    Traceback (most recent call last):

    ...

    FileNotFoundError: [Errno 2] No such file or directory: 'Xvfb'
    ```
- `ffmpeg` (Optional)
If you want to save a movie as `mp4`, you need to install `ffmpeg` as well.
    ```bash
    # Ubuntu
    $ apt -y install --no-install-recommends ffmpeg
    ```
    Otherwise, you will see the following error...
    ```python
    >>> import parapara
    Traceback (most recent call last):

    ...

    FileNotFoundError: [Errno 2] No such file or directory: 'ffmpeg'
    ```

## Usage

`play_anim`, `save_as_gif` and `save_as_mp4` accept local image paths
(strings or `pathlib.Path` objects) as well as NumPy arrays. Images are read
as their frames are rendered, so the input files must remain available.

```python
from pathlib import Path
from parapara.generator import save_as_gif

frames = sorted(Path("images").glob("*.png"))
save_as_gif(frames, "preview")
```

- Please, refer to the sample codes in [these notebooks](/notebooks).


## Contributing

### How to contribute

1. Initialize your development environment by following [the instructions](/docs/DEV_ENVIRONMENT.md).
