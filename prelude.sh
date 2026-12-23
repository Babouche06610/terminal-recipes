# Every recipe starts here: a small folder with a few files.
export LC_ALL=C TZ=UTC
mkdir work && cd work
printf 'apple 3\nbanana 12\napple 3\ncherry 7\n' > fruit.txt
printf 'name,city,age\nAda,London,36\nLinus,Helsinki,21\nGrace,New York,45\n' > people.csv
printf '10.0.0.1 GET /home 200\n10.0.0.2 GET /shop 404\n10.0.0.1 POST /login 200\n10.0.0.3 GET /shop 404\n10.0.0.1 GET /shop 500\n' > access.log
mkdir -p src/lib && echo 'let color = "red"' > src/app.js && echo '// TODO: tidy up' > src/lib/util.js
absent() { if grep -q "$@"; then echo "should be gone: $*" >&2; return 1; fi; }
