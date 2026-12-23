<div align="center">

<img src="assets/banner.svg" alt="terminal-recipes, by BOX² Studio" width="100%" />

**"How do I do that in the terminal again?" Look up the task, copy the command.**

</div>

42 everyday tasks, sorted by what you want to do, not by the name of the command. For Linux, Mac, and Windows with WSL.

**The results are real.** The commands are run in a small test folder on Ubuntu, and the output you see is what they printed. This happens again on every change. The few that need a network or a busy port are run against a stand-in.

The examples use these files: `fruit.txt` (a name and a number), `people.csv`, `access.log` (address, method, page, status) and a `src` folder. ⚠️ marks commands that can delete things.


**Find**

- [Find a file by its name](#find-a-file-by-its-name)
- [Find which files contain a word](#find-which-files-contain-a-word)
- [Search only in one kind of file](#search-only-in-one-kind-of-file)
- [Show the lines around a match](#show-the-lines-around-a-match)
- [Find the biggest files and folders](#find-the-biggest-files-and-folders)
- [Find files changed in the last 24 hours](#find-files-changed-in-the-last-24-hours)
- [Do something with every file found](#do-something-with-every-file-found)

**Work with text**

- [See the start, the end, or follow a file live](#see-the-start-the-end-or-follow-a-file-live)
- [Count lines](#count-lines)
- [Keep one column](#keep-one-column)
- [Remove duplicate lines](#remove-duplicate-lines)
- [Remove duplicates without changing the order](#remove-duplicates-without-changing-the-order)
- [Count how many times each value appears](#count-how-many-times-each-value-appears)
- [Sort by a number in the second column](#sort-by-a-number-in-the-second-column)
- [Add up a column](#add-up-a-column)
- [Keep the lines where a column has some value](#keep-the-lines-where-a-column-has-some-value)
- [Replace text in a file](#replace-text-in-a-file)
- [Print only some lines](#print-only-some-lines)
- [Compare two files](#compare-two-files)
- [Read JSON](#read-json)

**Files and folders**

- [Rename many files at once](#rename-many-files-at-once)
- [Create several folders in one go](#create-several-folders-in-one-go)
- [Pack a folder, and unpack it](#pack-a-folder-and-unpack-it)
- [Copy a folder and only send what changed](#copy-a-folder-and-only-send-what-changed)
- [Make a script runnable](#make-a-script-runnable)
- [Check that a download is intact](#check-that-a-download-is-intact)
- [See how much disk is left](#see-how-much-disk-is-left)

**Programs and network**

- [Find what is using a port](#find-what-is-using-a-port)
- [Stop a program by its number](#stop-a-program-by-its-number)
- [Keep a program running after closing the terminal](#keep-a-program-running-after-closing-the-terminal)
- [Stop a command that takes too long](#stop-a-command-that-takes-too-long)
- [See the answer of a website](#see-the-answer-of-a-website)
- [Send JSON to an API](#send-json-to-an-api)

**Write a script that does not hurt**

- [Start every Bash script like this](#start-every-bash-script-like-this)
- [Put quotes around variables](#put-quotes-around-variables)
- [Use a default value when none is given](#use-a-default-value-when-none-is-given)
- [Read a file line by line](#read-a-file-line-by-line)
- [Save the output of a command](#save-the-output-of-a-command)
- [Do something only if a command worked](#do-something-only-if-a-command-worked)
- [Send errors somewhere else](#send-errors-somewhere-else)
- [Clean up even if the script crashes](#clean-up-even-if-the-script-crashes)
- [Work on several files at the same time](#work-on-several-files-at-the-same-time)

## Find

### Find a file by its name

`-iname` ignores capitals. Always put quotes around the pattern.

```sh
find . -iname "*.JS"
```

```text
./src/app.js
./src/lib/util.js
```

### Find which files contain a word

`-r` looks in every folder, `-n` gives the line number, `-i` ignores capitals.

```sh
grep -rni "todo" src
```

```text
src/lib/util.js:1:// TODO: tidy up
```

### Search only in one kind of file



```sh
grep -rn "color" --include="*.js" .
```

```text
./src/app.js:1:let color = "red"
```

### Show the lines around a match

`-C 1` shows one line on each side. `-B` is only before, `-A` only after.

```sh
grep -C 1 "Linus" people.csv
```

```text
Ada,London,36
Linus,Helsinki,21
Grace,New York,45
```

### Find the biggest files and folders

Sizes in kilobytes, biggest last.

```sh
du -ak . | sort -n | tail -n 3
```

### Find files changed in the last 24 hours

`-mtime +30` finds the opposite: not touched for more than 30 days.

```sh
find . -type f -mtime -1
```

### Do something with every file found

`{}` is the file. Names with spaces are safe this way.

```sh
find . -name "*.txt" -exec cp {} {}.bak \;
```

## Work with text

### See the start, the end, or follow a file live

`tail -f` keeps showing new lines until you press Ctrl+C.

```sh
head -n 2 access.log
tail -n 1 access.log
```

```text
10.0.0.1 GET /home 200
10.0.0.2 GET /shop 404
10.0.0.1 GET /shop 500
```

### Count lines



```sh
wc -l < access.log
```

```text
5
```

### Keep one column

`-d` is the separator. For columns made of several spaces, use `awk '{print $2}'`.

```sh
cut -d, -f1,3 people.csv
```

```text
name,age
Ada,36
Linus,21
Grace,45
```

### Remove duplicate lines



```sh
sort -u fruit.txt
```

```text
apple 3
banana 12
cherry 7
```

### Remove duplicates without changing the order

Prints a line only the first time it is seen.

```sh
awk '!seen[$0]++' fruit.txt
```

```text
apple 3
banana 12
cherry 7
```

### Count how many times each value appears

The most useful combination of all: who calls your server the most?

```sh
cut -d' ' -f1 access.log | sort | uniq -c | sort -rn
```

```text
      3 10.0.0.1
      1 10.0.0.3
      1 10.0.0.2
```

### Sort by a number in the second column

`-r` puts the biggest first.

```sh
sort -k2 -n fruit.txt
```

```text
apple 3
apple 3
cherry 7
banana 12
```

### Add up a column



```sh
awk '{ total += $2 } END { print total }' fruit.txt
```

```text
25
```

### Keep the lines where a column has some value



```sh
awk '$4 >= 400 { print $3, $4 }' access.log
```

```text
/shop 404
/shop 404
/shop 500
```

### Replace text in a file

`-i.bak` keeps the original as `fruit.txt.bak`. Written this way, it works on Linux and on Mac.

```sh
sed -i.bak 's/apple/orange/g' fruit.txt
cat fruit.txt
```

```text
orange 3
banana 12
orange 3
cherry 7
```

### Print only some lines

Here, lines 2 to 3.

```sh
sed -n '2,3p' people.csv
```

```text
Ada,London,36
Linus,Helsinki,21
```

### Compare two files

`-` is only in the first, `+` only in the second. (Two header lines are left out here.)

```sh
diff -u fruit.txt new.txt
```

```text
@@ -1,4 +1,4 @@
 apple 3
-banana 12
+banana 15
 apple 3
 cherry 7
```

### Read JSON

Needs [jq](https://jqlang.org), the only tool on this page you may have to install.

```sh
jq -r '.users[] | select(.admin) | .name' data.json
```

```text
Ada
```

## Files and folders

### Rename many files at once

Changes the ending of every `.jpeg`. Put `echo` before `mv` the first time, to see what would happen.

```sh
for file in *.jpeg; do
  mv "$file" "${file%.jpeg}.jpg"
done
```

### Create several folders in one go



```sh
mkdir -p shop/{images,css,js}
ls shop
```

```text
css
images
js
```

### Pack a folder, and unpack it

`c` create, `x` extract, `t` look inside, `z` compressed, `f` file name.

```sh
tar -czf backup.tar.gz src
mkdir restored
tar -xzf backup.tar.gz -C restored
```

### Copy a folder and only send what changed

Run it twice: the second time is almost instant. ⚠️ Adding `--delete` also erases in `backup/` what is gone from `src/`.

```sh
rsync -a src/ backup/
```

### Make a script runnable



```sh
chmod +x hello.sh
./hello.sh
```

```text
it works
```

### Check that a download is intact

Compare the result with the one on the website. On a Mac, use `shasum -a 256`.

```sh
sha256sum people.csv
```

```text
e5d45774bd98361c62d438e04ce7f66dab1b6ea8d89f4de27308b3793c6f34bb  people.csv
```

### See how much disk is left



```sh
df -h .
```

## Programs and network

### Find what is using a port

The usual cause of "address already in use". The second column is the process number.

```sh
lsof -i :3000
```

### Stop a program by its number

Asks politely. Only if it does not answer after a few seconds, use `kill -9`.

```sh
kill <pid>
```

### Keep a program running after closing the terminal

Everything it says goes to `app.log`.

```sh
nohup sh -c 'echo started' > app.log 2>&1 &
```

### Stop a command that takes too long



```sh
timeout 10 sleep 60
```

### See the answer of a website

`-i` shows the status and headers, `-L` follows redirections, `-s` hides the progress.

```sh
curl -siL https://example.com
```

### Send JSON to an API



```sh
curl -s https://example.com/api -H "Content-Type: application/json" -d '{"name": "Ada"}'
```

## Write a script that does not hurt

### Start every Bash script like this

Stops at the first error (`-e`), at a misspelled variable (`-u`), and when a command inside a pipe fails (`pipefail`).

```sh
#!/usr/bin/env bash
set -euo pipefail
```

### Put quotes around variables

Without them, a name with a space becomes two names.

```sh
file="my photo.jpg"
touch "$file"
ls
```

### Use a default value when none is given



```sh
name="${1:-world}"
echo "Hello, $name"
```

```text
Hello, world
```

### Read a file line by line

`-r` leaves backslashes alone, `IFS=` keeps spaces at the start of lines.

```sh
while IFS= read -r line; do
  echo "> $line"
done < fruit.txt
```

```text
> apple 3
> banana 12
> apple 3
> cherry 7
```

### Save the output of a command



```sh
lines=$(wc -l < fruit.txt)
echo "There are $lines lines"
```

```text
There are 4 lines
```

### Do something only if a command worked

`&&` when it worked, `||` when it failed.

```sh
grep -q "banana" fruit.txt && echo "found"
grep -q "kiwi" fruit.txt || echo "not found"
```

```text
found
not found
```

### Send errors somewhere else

`2>` is for errors, `>` for the normal output, `2>&1` mixes them.

```sh
ls missing.txt 2> errors.txt
cat errors.txt
```

### Clean up even if the script crashes

`trap` runs the command when the script ends, whatever the reason.

```sh
folder=$(mktemp -d)
trap 'rm -rf "$folder"' EXIT
```

### Work on several files at the same time

Up to 4 at once here. `-print0` and `-0` keep names with spaces in one piece.

```sh
find . -name "*.log" -print0 | xargs -0 -P 4 -I {} gzip {}
```

## Five keys that save hours

| Key | What it does |
| :-- | :-- |
| `Tab` | Finishes the name for you |
| `Ctrl` + `R` | Searches the commands you already typed |
| `Ctrl` + `C` | Stops the current program |
| `Ctrl` + `A` / `Ctrl` + `E` | Goes to the start / the end of the line |
| `!!` | The previous command: `sudo !!` runs it again as administrator |

## Add a recipe

A task is missing? [Ask for it](https://github.com/Babouche06610/terminal-recipes/issues/new), or add it to a file in `recipes/`, then run `python3 build.py`: it tests everything and writes this page. It needs Bash, jq, rsync and Python 3.9 or newer.

If this helped you, a star helps the next person find it.

---

**The BOX² Studio team:** Babouche (founder, lead developer) · killian.maro (co-lead developer) · slimecarlate (CMO) · SirMacFrog (designer) · lilayo (administrator)

Made by [BOX² Studio](https://github.com/Babouche06610). Also: [git-rescue](https://github.com/Babouche06610/git-rescue) · [errors-explained](https://github.com/Babouche06610/errors-explained) · [Discord](https://discord.gg/krqDb83zG6) · [Support us](https://buymeacoffee.com/box2studio) · MIT license
