# SSH Brute-Force Detector

A study project exploring a practical use of Python: automating the checking of SSH logs for suspicious IPs that try to brute-force their way in over SSH.

## What does it do?

The script reads an `auth.log` file, finds failed SSH login attempts and counts them. Then it picks out the IP addresses whose number of attempts exceeds a given limit — in short, the suspicious IPs.

## How is it run?

Edit the path to your log file and the limit at the bottom of `detector.py`, then run:

```
python detector.py
```

Or import the function and call it yourself:

```python
from detector import detect_bruteforce
print(detect_bruteforce("sample.log", 5))
```

The first argument is the path to the log file (in quotes), the second is the connection limit (a number).

## How does the script work?

The project is split into functions across several files. `detector.py` imports three of them — `get_failed`, `get_ip` and `find_suspicious_ips` — and `find_suspicious_ips` itself imports a fourth, `count_items`.

- `get_failed` reads the log file line by line and returns the failed SSH attempts, keeping the lines that contain `"Failed password"`.
- `get_ip` takes one log line and returns the IP address from it. It splits the line into words and takes the word right after `"from"`, which is the IP — so it still works when the line's length changes.
- `count_items` takes a list and returns a dictionary that counts how many times each element appears.
- `find_suspicious_ips` uses `count_items` to count the IPs and returns the ones whose count exceeds the given limit.

## Example

I used `sample.log` as the input. I ran the command above with the path to `sample.log` as the first argument and `5` as the second. `sample.log` holds logs from my home lab, where a Kali VM brute-forced an Ubuntu VM over SSH. The script returns the IP of the Kali machine. The last line of `sample.log` is an `Accepted password` entry from a different IP, added on purpose to test that the detector ignores successful logins and reacts only to failed ones.

## Restrictions

This is a study project. All testing was done legally, in my own home lab.
