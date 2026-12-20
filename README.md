# Set Render Range

Plugin for [Autodesk Flame software](http://www.autodesk.com/products/flame).

Set the render range on the selected Render or Write nodes to the current frame.

## Compatibility
|Script Version|Flame Version|
|---|---|
|v3.X.X|Flame 2025 and newer|
|v2.X.X|Flame 2022 up to 2024.2|

## Installation
Download the latest release from [Github](https://github.com/khanrahan/set-render-range/releases).

Extract the zip and copy the `set-render-range-#.#.#/` folder to the appropriate location below:

### Flame 2025 and newer
To make available to all users on the workstation, copy the folder to `/opt/Autodesk/shared/python/`

For specific users, copy the folder to the appropriate path below...
|Platform|Path|
|---|---|
|Linux|`/home/<user_name>/flame/python/`|
|Mac|`/Users/<user_name>/Library/Preferences/Autodesk/flame/python/`|

**Upgrading from an earlier release?** Delete the old single `set_render_range.py` from your python folder first.  Otherwise Flame loads both copies and the menu item shows up twice.

### Flame 2022 up to 2024.2
Use v2.X.X.  To make available to all users on the workstation, copy `set_render_range.py` to `/opt/Autodesk/shared/python/`

For specific users, copy `set_render_range.py` to `/opt/Autodesk/user/<user name>/python/`

### Last Step
Finally, inside of Flame, go to Flame (fish) menu `>` Python `>` Rescan Python Hooks

## Menus
- Right-click selected nodes in the Batch schematic `>` Edit... `>` Set Render Range to Current Frame

## Acknowledgements
Many thanks to [pyflame.com](http://www.pyflame.com)
