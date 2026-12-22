# Roster Diff

List names from the first comma-separated line missing from the second. Matching is case sensitive.

## Run locally

Use Python 3.10 or newer. No packages to install.

```sh
python main.py --demo
```

For your own data, save the input as `input.txt` and run `python main.py < input.txt` in Bash or Windows Command Prompt.

### Sample input

```text
Ali,Ria,Sam
Ria,Sam
```

### Output

```text
['Ali']
```
