def sum_scores_by_course(records):
  res={}
  for course, score in records:
    res[course]=res.get(course,0)+score
  return res
n=int(input())
records=[]
for i in range(n):
  course,score=input().split()
  records.append((course,int(score)))
ket_qua=sum_scores_by_course(records)
for course,total in ket_qua.items():
  print(course,total)