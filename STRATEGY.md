# Strategy

Oracle first: split on \n only (CR preserved), drop the artificial final
empty segment from a trailing newline, reverse, join, one final newline;
empty input prints nothing. Golf tricks: implicit Buffer-to-string with
''+, tagged-template newline for split/join, a.at(-1)||a.pop() guard,
console.log for the final newline. 122 bytes, tests in test/run.py.
