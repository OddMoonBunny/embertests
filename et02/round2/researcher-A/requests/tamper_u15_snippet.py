p='/tmp/et02-r2-u15-copy/evidence.jsonl'
lines=open(p).read().splitlines()
lines[0]=lines[0].replace('lighthouse','library',1) if 'lighthouse' in lines[0] else lines[0][:200]+('A' if lines[0][200]!='A' else 'B')+lines[0][201:]
open(p,'w').write('\n'.join(lines)+'\n')
