# Programs and network

## Find what is using a port
The usual cause of "address already in use". The second column is the process number.
--- setup
lsof() { echo; }
--- run
lsof -i :3000

## Stop a program by its number
Asks politely. Only if it does not answer after a few seconds, use `kill -9`.
--- setup
sleep 50 & pid=$!
--- run
kill <pid>
--- check
wait "$pid" || [ $? -eq 143 ]

## Keep a program running after closing the terminal
Everything it says goes to `app.log`.
--- run
nohup sh -c 'echo started' > app.log 2>&1 &
--- check
wait; grep started app.log

## Stop a command that takes too long
--- setup
timeout() { command timeout 0.2 "${@:2}" || [ $? -eq 124 ]; }
--- run
timeout 10 sleep 60

## See the answer of a website
`-i` shows the status and headers, `-L` follows redirections, `-s` hides the progress.
--- setup
curl() { echo "$@" | grep -q example.com; }
--- run
curl -siL https://example.com

## Send JSON to an API
--- setup
curl() { [ "$1" = -s ] && [ "$#" -eq 6 ]; }
--- run
curl -s https://example.com/api -H "Content-Type: application/json" -d '{"name": "Ada"}'
