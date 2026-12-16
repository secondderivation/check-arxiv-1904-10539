# Offline replay of selected calculations on saved numerical evidence.
import json, hashlib, math
from decimal import Decimal
from pathlib import Path

def check(ok, label):
    if not ok:
        raise ValueError(label)

raw = Path(__file__).with_name('values.json').read_bytes()
check(hashlib.sha256(raw).hexdigest() == '2b089f9a57362348e7fed5ff8237ce2bb7d0ff872ca85a8e5fc886d36aab9f1f', 'input fingerprint')
data = json.loads(raw)
a,b=data['high'],data['low']
for r in [a,b]:
    check(math.isclose(100*r['t0_Gyr'],r['100t0_Gyr']),'scaled time')
ratio=b['t0_Gyr']/a['t0_Gyr']
print('Times in Gyr at multiplier 100',a['100t0_Gyr'],b['100t0_Gyr'],'ratio',ratio)
check(math.isclose(ratio,data['ratio']) and ratio>1,'ordering')
print('PASS: selected summary calculations')
