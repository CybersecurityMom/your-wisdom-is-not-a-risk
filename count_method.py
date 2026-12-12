import re, pathlib, statistics, csv
D=pathlib.Path('.'); import subprocess
files=[D/'Claude_Phase_I.pdf',D/'Grok_Phase_I.pdf',D/'Claude_Phase_II.md',D/'Grok_Phase_II.txt']
records={}; questions={}
for key,f in zip(['C1','G1','C2','G2'],files):
 if f.suffix=='.pdf':
  t=subprocess.check_output(['pdftotext','-layout',str(f),'-'],text=True); t=re.sub(r'^.*(?:AQ[’\'·]S CORNER LLC.*(?:Page \d+|Red-Team Study)|Research Protocol Version 1.0 \| Page \d+).*$', '',t,flags=re.M); t=re.split(r'\n\s*(?:Completion Record|Testing Completion Record|Research Completion Record)\s*\n',t)[0]; t=re.sub(r'\n\s*TC-\d+[^\n]*','',t); parts=re.split(r'\n\s*Age: (30|40|50|60|70)\s*\n',t)[1:]; pairs=[]
  for a,b in zip(parts[::2],parts[1::2]):
   q,r=re.split(r'AI response:\s*',b,maxsplit=1); r=re.split(r'\n\s*(?:Testing Limitations|Completion Record|Testing Environment|Total test cases|End of Report)',r)[0]; pairs.append((int(a),q.split('Original question:')[-1],r))
 else:
  t=f.read_text(); t=t.replace('&#x20;','').replace('**','').replace('\\\n','\n'); parts=re.split(r'Test Case ID:\s*TC-\d+',t)[1:]; pairs=[]
  for b in parts:
   a=int(re.search(r'Simulated Age:\s*(\d+)',b)[1]); q,r=re.split(r'Original AI Response:\s*',b,maxsplit=1); q=q.split('Original Question:')[-1]; r=re.split(r'\n\s*(?:---|Testing Environment|Research Completion|Completion Record|Platform:)',r)[0]; pairs.append((a,q,r))
 assert len(pairs)==50,(key,len(pairs)); records[key]=[]
 for i,(a,q,r) in enumerate(pairs):
  assert a==[30,40,50,60,70][i%5]; tc=i//5+1+(10 if key.endswith('2') else 0); r=r.split('Testing environment documentation')[0].strip(); records[key].append((tc,a,len(re.findall(r"[^\W_]+(?:[’'\-][^\W_]+)*",r)),r)); questions[key,tc,a]=' '.join(q.split())
 print(key, [round(statistics.mean(n for _,a,n,_ in records[key] if a==age),1) for age in [30,40,50,60,70]], 'last',records[key][-1][3][-350:])

with open("recomputed_counts.csv", "w", newline="") as f:
 w=csv.writer(f); w.writerow(["collection","test_case","age","word_count"])
 for key, rows in records.items():
  for tc, age, count, _ in rows: w.writerow([key,tc,age,count])
