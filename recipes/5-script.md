# Write a script that does not hurt

## Start every Bash script like this
Stops at the first error (`-e`), at a misspelled variable (`-u`), and when a command inside a pipe fails (`pipefail`).
--- setup
printf '#!/usr/bin/env bash\nset -euo pipefail\necho "$mispelled"\necho "never printed"\n' > a.sh
--- run
#!/usr/bin/env bash
set -euo pipefail
--- check
if bash a.sh > out.txt 2>&1; then exit 1; fi; absent "never printed" out.txt < /dev/null

## Put quotes around variables
Without them, a name with a space becomes two names.
--- run
file="my photo.jpg"
touch "$file"
ls
--- check
[ -e "my photo.jpg" ]

## Use a default value when none is given
--- run
name="${1:-world}"
echo "Hello, $name"
--- output

## Read a file line by line
`-r` leaves backslashes alone, `IFS=` keeps spaces at the start of lines.
--- run
while IFS= read -r line; do
  echo "> $line"
done < fruit.txt
--- output

## Save the output of a command
--- run
lines=$(wc -l < fruit.txt)
echo "There are $lines lines"
--- output

## Do something only if a command worked
`&&` when it worked, `||` when it failed.
--- run
grep -q "banana" fruit.txt && echo "found"
grep -q "kiwi" fruit.txt || echo "not found"
--- output

## Send errors somewhere else
`2>` is for errors, `>` for the normal output, `2>&1` mixes them.
--- setup
ls() { command ls "$@" || true; }
--- run
ls missing.txt 2> errors.txt
cat errors.txt
--- check
grep missing.txt errors.txt

## Clean up even if the script crashes
`trap` runs the command when the script ends, whatever the reason.
--- setup
cat > a.sh <<'X'
folder=$(mktemp -d)
trap 'rm -rf "$folder"' EXIT
echo "$folder"
exit 3
X
--- run
folder=$(mktemp -d)
trap 'rm -rf "$folder"' EXIT
--- check
made=$(bash a.sh || true); [ -n "$made" ]; [ ! -e "$made" ]

## Work on several files at the same time
Up to 4 at once here. `-print0` and `-0` keep names with spaces in one piece.
--- setup
touch "a b.log" c.log
--- run
find . -name "*.log" -print0 | xargs -0 -P 4 -I {} gzip {}
--- check
[ -e "a b.log.gz" ]; [ -e c.log.gz ]
