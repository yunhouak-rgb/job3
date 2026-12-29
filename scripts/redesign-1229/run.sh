set -e
cd /home/claude/work; rm -rf tmpsite; cp -r job3-site tmpsite
python3 re/build.py $PWD/tmpsite; python3 re/pages.py $PWD/tmpsite
cd tmpsite; python3 scripts/jscheck.py | tail -2
python3 $(ls -d /root/.claude/skills/synced/*/jobok-ops | head -1)/scripts/audit.py 2>&1 | sed -n 2,30p | cut -c1-420
