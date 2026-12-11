# Restart Required to Update: The Honest One-Line Popup

Entry for the make.fun bounty
[u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7).

`main.py` (pure Python standard library, no dependencies) writes a single
brutally honest "Restart Required to Install Updates" popup line to
`/output/entry.txt`.

The line (182 characters):

> Restart required. Your 40 unsaved tabs, the report due in an hour, and
> your faith in autosave are about to die together. 'Remind me later' just
> reschedules the funeral by 10 minutes.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Output is byte-identical on every run.
