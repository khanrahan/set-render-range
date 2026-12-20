"""
Script Name: Set Render Range
Written by: Kieran Hanrahan

Script Version: 3.0.0
Flame Version: 2025

URL: http://github.com/khanrahan/set-render-range

Creation Date: 02.05.24
Update Date: 12.20.26

Description:

    Set render range of selected Render or Write File nodes to the current
    frame.

Menus:

    Right-click selected nodes in the Batch schematic > Edit... >
        Set Render Range to Current Frame

To Install:

    For all users, copy this file to:
    /opt/Autodesk/shared/python/

    For a specific user on Linux, copy this file to:
    /home/<user_name>/flame/python/

    For a specific user on Mac, copy this file to:
    /Users/<user_name>/Library/Preferences/Autodesk/flame/python/
"""  # noqa: D205, D212, D415

from typing import Any

import flame

TITLE = 'Set Render Range'
VERSION_INFO = (3, 0, 0)
VERSION = '.'.join(str(num) for num in VERSION_INFO)
TITLE_VERSION = f'{TITLE} v{VERSION}'
MESSAGE_PREFIX = '[PYTHON]'


def message(string: str) -> None:
    """Print message to shell window, prefixed with MESSAGE_PREFIX.

    Args:
        string: Message string to print.
    """
    print(MESSAGE_PREFIX, string)


def set_to_current_frame(selection: tuple[object, ...]) -> None:
    """Set From & To values of the Render Range to be the current frame.

    Args:
        selection: Tuple of the selected Render or Write File nodes.
    """
    message(TITLE_VERSION)
    message(f'Script called from {__file__}')

    frame = flame.batch.current_frame

    for node in selection:
        node.range_start = frame
        node.range_end = frame
        message(f'{node.name.get_value()} set to only render frame {frame}')

    message('Done!')


def scope_selection_batch(selection: tuple[object, ...]) -> bool:
    """Determine if selection is only Render or Write File nodes.

    Args:
        selection: Tuple of selected Flame objects to validate.

    Returns:
        True if the selection is not empty and all items are PyRenderNode or
        PyWriteFileNode objects.
    """
    valid_objects = (
        flame.PyRenderNode,
        flame.PyWriteFileNode,
    )

    return bool(selection) and all(
        isinstance(item, valid_objects) for item in selection
    )


def get_batch_custom_ui_actions() -> list[dict[str, Any]]:
    """Add menu item to Batch right click menu."""
    menu_name = 'Edit...'
    action = {
        'name': 'Set Render Range to Current Frame',
        'isVisible': scope_selection_batch,
        'execute': set_to_current_frame,
        'minimumVersion': '2025.0.0.0'
    }
    menu = {'name': menu_name, 'actions': [action]}
    return [menu]
