# Find

## Find a file by its name
`-iname` ignores capitals. Always put quotes around the pattern.
--- run
find . -iname "*.JS"
--- setup
find() { command find "$@" | sort; }
--- output
--- check
[ "$(find . -iname "*.JS" | wc -l)" -eq 2 ]

## Find which files contain a word
`-r` looks in every folder, `-n` gives the line number, `-i` ignores capitals.
--- run
grep -rni "todo" src
--- output

## Search only in one kind of file
--- run
grep -rn "color" --include="*.js" .
--- output

## Show the lines around a match
`-C 1` shows one line on each side. `-B` is only before, `-A` only after.
--- run
grep -C 1 "Linus" people.csv
--- output

## Find the biggest files and folders
Sizes in kilobytes, biggest last.
--- setup
head -c 300000 /dev/zero > video.mp4
--- run
du -ak . | sort -n | tail -n 3
--- check
du -ak . | sort -n | tail -n 3 | grep video.mp4

## Find files changed in the last 24 hours
`-mtime +30` finds the opposite: not touched for more than 30 days.
--- setup
touch -d "3 days ago" fruit.txt
--- run
find . -type f -mtime -1
--- check
find . -type f -mtime -1 | grep people.csv; find . -type f -mtime -1 | absent fruit.txt

## Do something with every file found
`{}` is the file. Names with spaces are safe this way.
--- setup
rm -r src; echo a > "my file.txt"; echo b > b.txt; rm fruit.txt
--- run
find . -name "*.txt" -exec cp {} {}.bak \;
--- check
[ -e "my file.txt.bak" ]; [ -e b.txt.bak ]
