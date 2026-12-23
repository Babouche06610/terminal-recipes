# Files and folders

## Rename many files at once
Changes the ending of every `.jpeg`. Put `echo` before `mv` the first time, to see what would happen.
--- setup
touch "a.jpeg" "my cat.jpeg"
--- run
for file in *.jpeg; do
  mv "$file" "${file%.jpeg}.jpg"
done
--- check
[ -e "my cat.jpg" ]; [ -e a.jpg ]; [ ! -e a.jpeg ]

## Create several folders in one go
--- run
mkdir -p shop/{images,css,js}
ls shop
--- output

## Pack a folder, and unpack it
`c` create, `x` extract, `t` look inside, `z` compressed, `f` file name.
--- run
tar -czf backup.tar.gz src
mkdir restored
tar -xzf backup.tar.gz -C restored
--- check
[ -e restored/src/app.js ]

## Copy a folder and only send what changed
Run it twice: the second time is almost instant. ⚠️ Adding `--delete` also erases in `backup/` what is gone from `src/`.
--- run
rsync -a src/ backup/
--- check
[ -e backup/lib/util.js ]

## Make a script runnable
--- setup
printf '#!/bin/sh\necho "it works"\n' > hello.sh
--- run
chmod +x hello.sh
./hello.sh
--- output

## Check that a download is intact
Compare the result with the one on the website. On a Mac, use `shasum -a 256`.
--- run
sha256sum people.csv
--- output

## See how much disk is left
--- run
df -h .
