# Work with text

## See the start, the end, or follow a file live
`tail -f` keeps showing new lines until you press Ctrl+C.
--- run
head -n 2 access.log
tail -n 1 access.log
--- output

## Count lines
--- run
wc -l < access.log
--- output

## Keep one column
`-d` is the separator. For columns made of several spaces, use `awk '{print $2}'`.
--- run
cut -d, -f1,3 people.csv
--- output

## Remove duplicate lines
--- run
sort -u fruit.txt
--- output

## Remove duplicates without changing the order
Prints a line only the first time it is seen.
--- run
awk '!seen[$0]++' fruit.txt
--- output

## Count how many times each value appears
The most useful combination of all: who calls your server the most?
--- run
cut -d' ' -f1 access.log | sort | uniq -c | sort -rn
--- output

## Sort by a number in the second column
`-r` puts the biggest first.
--- run
sort -k2 -n fruit.txt
--- output

## Add up a column
--- run
awk '{ total += $2 } END { print total }' fruit.txt
--- output

## Keep the lines where a column has some value
--- run
awk '$4 >= 400 { print $3, $4 }' access.log
--- output

## Replace text in a file
`-i.bak` keeps the original as `fruit.txt.bak`. Written this way, it works on Linux and on Mac.
--- run
sed -i.bak 's/apple/orange/g' fruit.txt
cat fruit.txt
--- output
--- check
grep apple fruit.txt.bak

## Print only some lines
Here, lines 2 to 3.
--- run
sed -n '2,3p' people.csv
--- output

## Compare two files
`-` is only in the first, `+` only in the second. (Two header lines are left out here.)
--- setup
sed 's/banana 12/banana 15/' fruit.txt > new.txt; diff() { command diff "$@" | tail -n +3 || true; }
--- run
diff -u fruit.txt new.txt
--- output

## Read JSON
Needs [jq](https://jqlang.org), the only tool on this page you may have to install.
--- setup
echo '{"users":[{"name":"Ada","admin":true},{"name":"Linus","admin":false}]}' > data.json
--- run
jq -r '.users[] | select(.admin) | .name' data.json
--- output
