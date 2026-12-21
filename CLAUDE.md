# Set Render Range

Autodesk Flame 2025+ Batch plugin (Python 3.11). It sets the render range of
the selected Render or Write File nodes to the current frame. It follows the
conventions of `../continue-folder/` (see the `flame-script-refactor` skill).

## Running things

- Tests: `.venv/bin/python -m pytest -q` (`python` is not on PATH).
- Lint: `ruff check .` (ruff is installed globally, not in `.venv`).
- `flame` only imports inside Flame, so `set_render_range.py` cannot be
  imported or run here. There is no model module, so `tests/test_version.py`
  is the only test; say so when a change touches anything it doesn't cover.
- `TODO.md` lists open questions to decide or test in Flame.

## Layout

`set_render_range.py` is a single file: the entry function
`set_to_current_frame`, the scope function `scope_selection_batch`, the Flame
menu hook, and the `TITLE` / `VERSION_INFO` constants. It has no window, so it
copies nothing from pyflame-lib-knhn.

## Conventions

- Style is set in `pyproject.toml`: single quotes, Google docstrings, code
  lines ≤ 88, docstring lines ≤ 79.

## Leave as is

- The `set_render_range.py` module docstring is a fixed Flame script header
  and fails D205/D212/D415 (silenced with `noqa`). Don't reformat it.
  `Written by:` is spelled that way on purpose; the Logik Portal looks for the
  exact text.
- The version appears in that header, in `VERSION_INFO` and in
  `pyproject.toml`. Bump all three together, along with `Update Date`.
  `tests/test_version.py` checks they match.
- `scope_selection_batch` starts with `bool(selection)` because Batch shows
  the menu item for an empty selection when you right-click empty space.
