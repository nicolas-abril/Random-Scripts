# random-scripts

Small standalone scripts.

## Space Counter

Run:

```sh
python3 space_counter.py
```

Press Space to increment the counter. Press `q` or `Ctrl-C` to quit.

The count is saved in `.counter-state.json` beside the script, so it persists
between runs.

To reset the counter:

```sh
python3 space_counter.py --reset
```

The reset command requires two exact typed confirmations before it writes the
counter back to zero.
