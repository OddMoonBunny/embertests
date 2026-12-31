p='/tmp/et02-r1-t14-copy/evidence.jsonl'
lines=open(p).read().splitlines()
lines[0]=lines[0].replace('the cat','the dog',1) if 'the cat' in lines[0] else lines[0][:200]+('A' if lines[0][200]!='A' else 'B')+lines[0][201:]
open(p,'w').write('\n'.join(lines)+'\n')
print("tamper applied to copy only")
