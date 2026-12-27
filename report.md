# Report: detecting SSH brute-force

## Goal

To detect SSH brute-force attempts from log files.

## Home lab

Kali — attacker, Ubuntu — victim. Private, host-only network, with no internet access for any machine.

## What I did

Ran Hydra with a password file to attempt an SSH brute-force against the Ubuntu machine, then collected the relevant log lines into a file and used my script to see whether it could detect the Kali VM's IP address.

*Note: the usernames in the sample log and in the commands below are anonymized.*

Commands I ran:

1. `hydra -l admin -P challenge.txt -t 4 ssh://192.168.122.115`
   (I didn't use `rockyou.txt` — I used a shorter wordlist I had made earlier.)
2. `sudo grep "Failed password" /var/log/auth.log | tail -n 20`
3. `python detector.py`

Hydra did not crack the password (0 valid passwords found), and the SSH server began dropping its connections because of too many attempts — a first line of defense I got to see in action. The failed attempts still ended up in the log, which is what the detector needs.

## Result

The script returns `['192.168.122.226']`, which is the IP address of the Kali VM.

## How to defend against brute-force

1. `fail2ban`
2. Limiting login attempts in `sshd` (e.g. `MaxAuthTries`)
3. Using SSH keys instead of passwords makes brute-force useless.

## What I learned

1. Reading logs.
2. Anchoring on the word after `"from"` instead of a fixed position is much more robust, so the script works on these SSH logs even when the line length changes.
